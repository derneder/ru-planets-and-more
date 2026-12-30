"""Проверка выбора архивов без сети и открытия браузера."""
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

from tools import sources


def release(version, game):
    return {'version': version, 'info_json': {'factorio_version': game},
            'download_url': '/download/planetaris-hyarion/' + version,
            'file_name': 'planetaris-hyarion_' + version + '.zip'}


class SourceTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.page = self.root / 'download-mods.html'
        dirs = patch.multiple(sources, MOD=tmp.name, DIST=tmp.name,
                              OUT=tmp.name, MODS_DIR='', DOWNLOADS='')
        dirs.start()
        self.addCleanup(dirs.stop)
        self.game('2.1')

    def game(self, version):
        info = {'factorio_version': version, 'dependencies': ['? planetaris-hyarion']}
        (self.root / 'info.json').write_text(json.dumps(info), encoding='utf-8')

    def collect(self, version):
        en = self.root / ('planetaris-hyarion_' + version) / 'locale' / 'en'
        en.mkdir(parents=True)
        (en / 'locale.cfg').write_text('[item-name]\nx=Example\n', encoding='utf-8')

    def links(self, *releases):
        response = json.dumps({'title': 'A & B', 'releases': releases}).encode()
        with patch('urllib.request.urlopen', return_value=io.BytesIO(response)), \
                patch('os.startfile', create=True), redirect_stdout(io.StringIO()):
            self.assertEqual(sources.main(['--links']), 0)
        return self.page.read_text(encoding='utf-8') if self.page.exists() else ''

    def test_selects_highest_compatible_version_numerically(self):
        page = self.links(release('1.3.24', '2.1'), release('1.3.9', '2.1'),
                          release('1.3.25', '2.0'))
        self.assertIn('planetaris-hyarion_1.3.24.zip', page)
        self.assertNotIn('1.3.25', page)

    def test_uses_game_version_from_info(self):
        self.game('2.0')
        page = self.links(release('1.3.22', '2.0'), release('1.3.24', '2.1'))
        self.assertIn('planetaris-hyarion_1.3.22.zip', page)

    def test_old_local_version_does_not_hide_update(self):
        self.collect('1.3.20')
        page = self.links(release('1.3.24', '2.1'))
        self.assertIn('planetaris-hyarion_1.3.24.zip', page)
        self.assertIn('A &amp; B', page)

    def test_existing_target_removes_stale_download(self):
        self.collect('1.3.24')
        self.collect('1.3.25')
        self.page.write_text('stale.zip', encoding='utf-8')
        page = self.links(release('1.3.24', '2.1'), release('1.3.25', '2.0'))
        self.assertNotIn('.zip', page)

    def test_no_download_from_incompatible_branch(self):
        self.assertNotIn('/download/', self.links(release('1.3.25', '2.0')))
