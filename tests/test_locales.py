"""Регрессии при объединении переводов из нескольких модов."""
import json
import re
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
TAGS = re.compile(r'\[(/?)(color|font)(?:=[^\]]+)?\]')


def entries():
    for path in sorted((ROOT / 'mod' / 'locale' / 'ru').glob('*.cfg')):
        prefix = ''
        for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
            if not line.strip() or line.lstrip().startswith((';', '#')):
                continue
            if line.startswith('['):
                prefix = line.strip()[1:-1] + '.'
                continue
            key, value = line.split('=', 1)
            yield prefix + key, value, f'{path.name}:{number}'


class LocaleTests(unittest.TestCase):
    def test_each_key_has_one_owner(self):
        # Именованные и безымянные секции попадают в общий словарь Factorio.
        owners = {}
        for key, _, source in entries():
            self.assertNotIn(key, owners, f'{key} — {owners.get(key)} и {source}')
            owners[key] = source

    def test_formatting_is_balanced(self):
        for key, value, source in entries():
            where = f'{source} ({key})'
            stack = []
            for match in TAGS.finditer(value):
                closing, tag = match.groups()
                if closing:
                    self.assertTrue(stack, where)
                    self.assertEqual(stack.pop(), tag, where)
                else:
                    stack.append(tag)
            self.assertEqual(stack, [], where)
            self.assertEqual(value.count('__CONTROL_STYLE_BEGIN__'),
                             value.count('__CONTROL_STYLE_END__'), where)

    def test_optional_mods_leave_game_tooltips_to_their_owners(self):
        # Эти ключи описывают объекты самой игры. Условия Мулуны, Мараксиса
        # и Cargo Ships должны появляться только при загрузке самих модов.
        game_tooltips = {
            'tips-and-tricks-item-description.space-science',
            'technology-description.legendary-quality',
            'entity-description.pump',
        }
        keys = {key for key, _, _ in entries()}
        self.assertEqual(keys & game_tooltips, set())

    def test_spiderling_fuel_choices_keep_lua_values(self):
        # Регистр Yes и No задан в allowed_values мода Spidertron Patrols.
        labels = {key: value for key, value, _ in entries()}
        for option, expected in [('Yes', 'Да'), ('No', 'Нет')]:
            with self.subTest(option=option):
                key = 'string-mod-setting.sp-spiderling-requires-fuel-' + option
                self.assertEqual(labels.get(key), expected)

    def test_mod_cards_use_dependency_ids(self):
        info = json.loads((ROOT / 'mod' / 'info.json').read_text(encoding='utf-8'))
        ids = {dep.removeprefix('? ') for dep in info['dependencies']}
        keys = {key for key, _, _ in entries()}
        for key in keys:
            section, _, name = key.partition('.')
            if section not in ('mod-name', 'mod-description'):
                continue
            # Абакайба также использует старое имя с дефисами в исходной локали.
            if key == 'mod-name.Abacayba-Moon-of-Nauvis':
                self.assertIn('mod-name.Abacayba_Moon_of_Nauvis', keys)
            else:
                self.assertIn(name, ids, key)
