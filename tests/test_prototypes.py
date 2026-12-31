"""Запуск через FACTORIO_BIN=/путь/к/factorio python3 -m unittest discover -s tests."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


MOD = Path(__file__).resolve().parents[1] / 'mod'
GAME = os.environ.get('FACTORIO_BIN')


def fixture(folder, name, version, *, after=(), **scripts):
    root = folder / f'{name}_{version}'
    root.mkdir()
    info = dict(name=name, version=version, factorio_version='2.1',
                title=name, author='test', dependencies=['base', *after])
    (root / 'info.json').write_text(json.dumps(info), encoding='utf-8')
    for stage, source in scripts.items():
        (root / (stage.replace('_', '-') + '.lua')).write_text(source, encoding='utf-8')


@unittest.skipUnless(GAME, 'Для проверки в Factorio 2.1 укажите FACTORIO_BIN')
class PrototypeTests(unittest.TestCase):
    def test_localisation_changes_only_recognised_text(self):
        # Игра разрешает LocalisedString при выгрузке. Два языка позволяют
        # обнаружить подмену оригинала подписью из соседнего раздела.
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            mods = root / 'mods'
            info = json.loads((MOD / 'info.json').read_text(encoding='utf-8'))
            shutil.copytree(MOD, mods / f"{info['name']}_{info['version']}")
            fixture(mods, 'pipe_plus', '0.3.3', settings="""
                data:extend{{type="string-setting", name="direct-placement",
                  setting_type="startup", default_value="pipe",
                  localised_name={"", "[item=pipe-to-ground]", " Use mode:"}}}
            """, data="""
                data:extend{
                  {type="custom-input", name="pipeplus-add-connection",
                   key_sequence="CONTROL + A", localised_name={"", "Add Connection"}},
                  {type="custom-input", name="pipeplus-remove-connection",
                   key_sequence="CONTROL + R", localised_name={"", "Unrelated change"}}
                }
            """)
            fixture(mods, 'secretas', '1.0.38', data="""
                local function recipe(name, description)
                  local r = table.deepcopy(data.raw.recipe["iron-plate"])
                  r.name = name
                  r.factoriopedia_description = description
                  data:extend{r}
                end
                recipe("gold-plate", "Refine gold from ore.")
                recipe("gold-plate-alt", {"", "Custom description"})
            """)
            fixture(mods, 'rpam-test', '1.0.0', after=[info['name']], settings_final_fixes="""
                local setting = data.raw["string-setting"]["direct-placement"]
                local label = setting.localised_name
                assert(setting.default_value == "pipe")
                assert(label[1] == "?" and label[2][1] == "mod-setting-name.direct-placement")
                assert(label[3][2] == "[item=pipe-to-ground]" and label[3][3] == " Use mode:")
            """, data_final_fixes="""
                local function show(name, text)
                  local item = table.deepcopy(data.raw.item["iron-plate"])
                  item.name = "test-" .. name
                  item.localised_name = text
                  data:extend{item}
                end
                local inputs = data.raw["custom-input"]
                assert(inputs["pipeplus-add-connection"].key_sequence == "CONTROL + A")
                show("add", inputs["pipeplus-add-connection"].localised_name)
                show("remove", inputs["pipeplus-remove-connection"].localised_name)
                show("gold", data.raw.recipe["gold-plate"].factoriopedia_description)
                show("alt", data.raw.recipe["gold-plate-alt"].factoriopedia_description)
            """)
            for lang, command, gold in [('ru', 'Добавить соединение', 'Извлечение золота из руды.'),
                                        ('en', 'Add Connection', 'Refine gold from ore.')]:
                with self.subTest(lang=lang):
                    work = root / lang
                    work.mkdir()
                    config = work / 'config.ini'
                    config.write_text('[path]\nread-data=__PATH__executable__/../../data\n'
                                      f'write-data={work.as_posix()}\n[general]\nlocale={lang}\n',
                                      encoding='utf-8')
                    result = subprocess.run(
                        [GAME, '-c', config, '--mod-directory', mods, '--dump-prototype-locale'],
                        cwd=work, capture_output=True, timeout=120)
                    self.assertEqual(result.returncode, 0,
                                     (result.stdout + result.stderr).decode('utf-8', 'replace')[-2000:])
                    output = work / 'script-output' / 'item-locale.json'
                    names = json.loads(output.read_text(encoding='utf-8'))['names']
                    self.assertEqual(names['test-add'], command)
                    self.assertEqual(names['test-remove'], 'Unrelated change')
                    self.assertEqual(names['test-gold'], gold)
                    self.assertEqual(names['test-alt'], 'Custom description')
