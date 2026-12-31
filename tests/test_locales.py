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
                    self.assertNotIn(tag, stack, f'вложенный тег [{tag}]: {where}')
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

    def test_settings_keep_case_and_spaces_from_allowed_values(self):
        labels = {key: value for key, value, _ in entries()}
        for option in ('atp-custom-colors-enable-Priority', 'Schall-CGP-order-aw',
                       'fb-spawn-planet-aquilo', 'mmk2sp-pack-cost-hard',
                       'kr-main-menu-background-Krastorio THE FACTORY MUST GROW',
                       'tmt-canon-turret-resistances-light fire resistance'):
            with self.subTest(option=option):
                self.assertRegex(labels.get('string-mod-setting.' + option, ''), '[а-яА-Я]')

    def test_equipment_descriptions_are_specific_to_the_item(self):
        labels = {key: value for key, value, _ in entries()}
        self.assertNotIn('equipment-description.energy-absorber-equipment', labels)
        self.assertIn('Теслы', labels.get('equipment-description.kr-energy-absorber-equipment', ''))
        self.assertIn('вместимость', labels['equipment-description.kr-cargo-expansion-equipment'])

    def test_pipe_plus_controls_and_startup_setting(self):
        labels = {key: value for key, value, _ in entries()}
        actions = ('rotate-right', 'rotate-left', 'rotate-underground-right',
                   'rotate-underground-left', 'add-connection', 'remove-connection')
        self.assertEqual(len({labels['controls.pipeplus-' + action] for action in actions}), 6)
        self.assertIn('[item=pipe-to-ground]', labels['mod-setting-name.direct-placement'])

    def test_factoriopedia_bindings_have_translations(self):
        source = (ROOT / 'mod' / 'data-final-fixes.lua').read_text(encoding='utf-8')
        # У вариантов для Cubium и у альтернативной выплавки общий текст
        # с основным рецептом. Третий параметр содержит его имя.
        calls = re.findall(r'^  factoriopedia\("([^"]+)", "[^"]+"(?:, "([^"]+)")?\)$',
                           source, re.MULTILINE)
        names = {recipe for recipe, _ in calls}
        self.assertIn('golden-science-pack-cubic', names)
        self.assertIn('electrochemical-science-pack-cubic', names)
        self.assertEqual(len(names), len(calls))
        translated = {key.removeprefix('rpam-factoriopedia.') for key, _, _ in entries()
                      if key.startswith('rpam-factoriopedia.')}
        self.assertEqual({alias or recipe for recipe, alias in calls}, translated)

    def test_generated_incineration_names_keep_ingredient(self):
        labels = {key: value for key, value, _ in entries()}
        for key in ('rpam-flare.flaring', 'rpam-flare.incineration'):
            self.assertEqual(labels[key].count('__1__'), 1)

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

    def test_markers_only_prefix_mod_titles(self):
        markers = '○⚙✎♪⚒'
        # Прежние эмодзи оставляли пустой отступ в меню Factorio 2.1.28.
        all_markers = markers + '🌐🎨🎵'
        for key, value, source in entries():
            if not any(mark in value for mark in all_markers):
                continue
            with self.subTest(key=key, source=source):
                self.assertTrue(key.startswith('mod-name.'))
                self.assertIn(value[0], markers)
                self.assertRegex(value[1:], r'^ \S')
                self.assertFalse(any(mark in value[1:] for mark in all_markers))

    def test_tenebris_marker_stays_in_mod_menu(self):
        # Встроенный перевод Tenebris Prime 1.3.22 добавляет ○🌐 и к имени планеты.
        labels = {key: value for key, value, _ in entries()}
        self.assertEqual(labels.get('space-location-name.tenebris'), 'Тенебрис')
        self.assertEqual(labels['mod-name.tenebris-prime'], '○ Тенебрис Прайм')

    def test_vulcanus_matches_space_age(self):
        # Space Age 2.1.28, [space-location-name] vulcanus=Вулкан.
        labels = {}
        for key, value, source in entries():
            self.assertNotRegex(value, r'(?i)вулканус\w*', source)
            labels[key] = value
        self.assertNotIn('space-location-name.vulcanus', labels)
        # Встроенные сообщения шаттла Линокса используют другое имя.
        self.assertIn('[planet=vulcanus] Вулкан', labels['system.ee-shuttle-3'])
        self.assertIn('Вулкана', labels['system.ee-shuttle-error-2'])

    def test_section_names_have_no_typos(self):
        typo = re.compile(r'(?:desciption|descrption|discription|tecnology|entitiy)')
        for path in sorted((ROOT / 'mod' / 'locale' / 'ru').glob('*.cfg')):
            for number, line in enumerate(path.read_text(encoding='utf-8').splitlines(), 1):
                stripped = line.strip()
                if stripped.startswith('[') and stripped.endswith(']'):
                    self.assertNotRegex(stripped, typo, f'{path.name}:{number}')

    def test_factoriopedia_hooks_do_not_pin_patch_versions(self):
        source = (ROOT / 'mod' / 'data-final-fixes.lua').read_text(encoding='utf-8')
        self.assertNotRegex(source, r'mods\.(?:corrundum|secretas)\s*==\s*"')

    def test_mod_title_markers_by_purpose(self):
        titles = {key.removeprefix('mod-name.'): value for key, value, _ in entries()
                  if key.startswith('mod-name.')}
        examples = {
            '○': ('planetaris-arig', 'moon-eneas', 'dea-dia-system-beomyo', 'carna',
                  'Abacayba_Moon_of_Nauvis', 'Abacayba-Moon-of-Nauvis', 'lignumis',
                  'Muria', 'Paracelsin', 'maraxsis', 'planet-crucible', 'rubia',
                  'secretas', 'corrundum', 'shchierbin'),
            '⚙': ('Crystalline-Library', 'PlanetsLib', 'flib'),
            '✎': ('Muria-Graphics', 'carna_assets', 'carna_assets_2', 'carna_assets_enemies',
                  'bellicos-and-aegis-assets', 'rubia-assets', 'visible-planets'),
            '♪': ('carna_assets_3',),
            '⚒': ('manual-inventory-sort', 'RecipeBook', 'informatron', 'planet-difficulty-tiers'),
        }
        for marker, names in examples.items():
            for name in names:
                with self.subTest(name=name):
                    self.assertTrue(titles[name].startswith(marker + ' '), titles[name])
        self.assertEqual(titles['planetaris-dyes'], 'Planetaris: Красители')
