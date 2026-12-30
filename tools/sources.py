#!/usr/bin/env python3
"""Сбор исходников чужих модов в ../original_mods для построчной сверки.

    python3 tools/sources.py           # собрать из того, что есть на диске
    python3 tools/sources.py --links   # открыть в браузере страницу загрузок
    python3 tools/sources.py --list    # только отчёт, ничего не менять

Берётся ТОЛЬКО папка locale/, и только языки en и ru: графика и звук чужих
модов нам не нужны, а весят они сотни мегабайт. Папка ../original_mods лежит
вне репозитория и в git не попадает — это тексты авторов соответствующих
модов, а не наши.

Архивы ищутся в двух местах: в папке модов Factorio (то, что установлено
в игре) и в «Загрузках» (то, что скачано браузером).

Для загрузки архивов нужен вход на портал. Ключ --links сверяет все
зависимости с последними выпусками для версии игры из mod/info.json.
Ссылки на недостающие версии открываются в браузере. Скачанные архивы
достаточно оставить в «Загрузках» до следующего запуска скрипта.
"""
import argparse
import glob
import html
import io
import json
import os
import re
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MOD = os.path.join(ROOT, 'mod')
DIST = os.path.join(ROOT, 'dist')
OUT = os.path.abspath(os.path.join(ROOT, os.pardir, 'original_mods'))

APPDATA = os.environ.get('APPDATA') or os.path.expanduser('~')
MODS_DIR = os.path.join(APPDATA, 'Factorio', 'mods')
DOWNLOADS = os.path.join(os.path.expanduser('~'), 'Downloads')

API = 'https://mods.factorio.com/api/mods/%s'
PORTAL = 'https://mods.factorio.com'
LANGS = ('en', 'ru')


def collected():
    """Все локальные версии с английским оригиналом, включая разные ветки игры."""
    out = {}
    if not os.path.isdir(OUT):
        return out
    for name in os.listdir(OUT):
        m = re.match(r'^(.*)_(\d+\.\d+\.\d+)$', name)
        if m and glob.glob(os.path.join(OUT, name, 'locale', 'en', '*.cfg')):
            out.setdefault(m.group(1), set()).add(m.group(2))
    return out


def extract(zip_path, stem):
    """Кладёт locale/{en,ru} из архива в original_mods/<stem>/."""
    try:
        zf = zipfile.ZipFile(zip_path)
    except Exception:
        return 0
    written = 0
    for name in zf.namelist():
        if '/locale/' not in name or not name.endswith('.cfg'):
            continue
        parts = name.split('/')
        if parts[parts.index('locale') + 1] not in LANGS:
            continue
        dest = os.path.join(OUT, stem, *parts[parts.index('locale'):])
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, 'wb') as handle:
            handle.write(zf.read(name))
        written += 1
    return written


def harvest():
    """Проходит по обеим папкам с архивами. -> (модов, файлов, откуда)."""
    mods = files = 0
    where = []
    for folder in (MODS_DIR, DOWNLOADS):
        if not os.path.isdir(folder):
            continue
        here = 0
        for archive in sorted(glob.glob(os.path.join(folder, '*.zip'))):
            stem = os.path.splitext(os.path.basename(archive))[0]
            n = extract(archive, stem)
            if n:
                mods += 1
                files += n
                here += 1
        if here:
            where.append('%s — %d' % (folder, here))
    return mods, files, where


def latest(names, game, have):
    """Ссылки на отсутствующие выпуски для нужной версии Factorio."""
    import urllib.parse
    import urllib.request
    rows = []
    for name in names:
        try:
            with urllib.request.urlopen(API % urllib.parse.quote(name), timeout=15) as response:
                meta = json.load(response)
            compatible = (r for r in meta['releases']
                          if r['info_json']['factorio_version'] == game)
            rel = max(compatible, default=None,
                      key=lambda r: tuple(map(int, r['version'].split('.'))))
            if rel is None:
                print('   %s — нет выпуска для Factorio %s' % (name, game))
                continue
            if rel['version'] in have.get(name, ()):
                continue
            rows.append((meta.get('title') or name, rel['version'],
                         PORTAL + rel['download_url'], rel['file_name']))
        except (OSError, KeyError, ValueError, TypeError) as exc:
            print('   %s — не удалось проверить версию (%s)' % (name, exc))
            rows.append((name, '?', PORTAL + '/mod/' + name, ''))
    return rows


HTML_HEAD = """<!doctype html><meta charset="utf-8">
<title>Моды для сверки</title>
<style>
 body{font:15px/1.6 system-ui,sans-serif;max-width:640px;margin:40px auto;padding:0 16px}
 h1{font-size:20px} ol{padding-left:22px} li{margin:12px 0}
 a{font-weight:600} .v{color:#777;font-size:13px;margin-left:6px}
 .f{color:#999;font-size:12px} button{font:inherit;padding:8px 14px;cursor:pointer}
 p.note{color:#555;font-size:13px}
</style>
"""

HTML_SCRIPT = """<script>
function go(){
  var links = document.querySelectorAll('ol a'), i = 0;
  (function next(){
    if (i >= links.length) return;
    window.open(links[i++].href, '_blank');
    setTimeout(next, 1200);
  })();
}
</script>
"""


def make_page(rows):
    items = []
    for title, version, url, file_name in rows:
        items.append('<li><a href="%s">%s</a><span class="v">%s</span>'
                     '<div class="f">%s</div></li>'
                     % tuple(html.escape(s) for s in (url, title, version, file_name)))
    body = (HTML_HEAD
            + '<h1>Моды для сверки перевода — %d</h1>\n' % len(rows)
            + '<p class="note">Войдите на mods.factorio.com и сохраните архивы в «Загрузки». '
              'Затем запустите <code>python3 tools/sources.py</code>. Для сверки нужны '
              'только папки <code>locale/en</code> и <code>locale/ru</code> '
              'внутри папки каждого мода с номером версии.</p>\n'
            + '<p><button onclick="go()">Скачать все по очереди</button></p>\n'
            + '<ol>\n' + '\n'.join(items) + '\n</ol>\n'
            + HTML_SCRIPT)
    os.makedirs(DIST, exist_ok=True)
    path = os.path.join(DIST, 'download-mods.html')
    with io.open(path, 'w', encoding='utf-8', newline='\n') as handle:
        handle.write(body)
    return path


def main(argv):
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--links', action='store_true',
                      help='проверить обновления и открыть ссылки для загрузки')
    mode.add_argument('--list', action='store_true',
                      help='только отчёт по локальным файлам, без сети')
    args = parser.parse_args(argv)

    if not args.list:
        mods, files, where = harvest()
        print('Собрано: %d модов, %d файлов locale.' % (mods, files))
        for line in where:
            print('   %s' % line)

    have = collected()
    with io.open(os.path.join(MOD, 'info.json'), encoding='utf-8') as handle:
        info = json.load(handle)
    deps = [d.lstrip('?!~()').strip().split(' ')[0] for d in info['dependencies']]
    missing = [d for d in deps if d not in have]

    print()
    print('Зависимостей: %d | есть хотя бы одна версия: %d | не хватает: %d'
          % (len(deps), len(deps) - len(missing), len(missing)))
    for name in missing:
        print('   нет исходника: %s' % name)

    if args.links:
        game = info['factorio_version']
        print('Сверка с порталом для Factorio %s...' % game)
        rows = latest(deps, game, have)
        path = make_page(rows)
        if not rows:
            print('Нет новых архивов для загрузки.')
            return 0
        print('Страница со ссылками: %s' % path)
        try:
            os.startfile(path)
            print('Открыта в браузере.')
        except AttributeError:
            import webbrowser
            webbrowser.open('file://' + path)
    elif missing:
        print()
        print('Открыть страницу загрузок: python3 tools/sources.py --links')
        print('Либо поставить недостающие через игру: Моды -> Установить.')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
