"""Проверки инструментов разбора и валидации локализаций."""
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tools'))

import cfglib  # noqa: E402


class CfgLibTests(unittest.TestCase):
    def test_parse_reads_unnamed_section_and_ignores_hash_comments(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / 'sample.cfg'
            cfg.write_text(
                '; БЕЗЫМЯННАЯ СЕКЦИЯ\n'
                '# комментарий с решёткой\n'
                'top-key=Верхнее значение\n'
                '[entity-name]\n'
                'foo=Бар\n',
                encoding='utf-8',
            )
            parsed = cfglib.parse(cfg)
            self.assertEqual(parsed.get('', {}).get('top-key'), 'Верхнее значение')
            self.assertEqual(parsed['[entity-name]']['foo'], 'Бар')

    def test_find_duplicate_keys_catches_duplicates_in_unnamed_section(self):
        with tempfile.TemporaryDirectory() as tmp:
            cfg = Path(tmp) / 'dup.cfg'
            cfg.write_text(
                '; БЕЗЫМЯННАЯ СЕКЦИЯ\n'
                'ds-no-sun=Первый\n'
                'ds-no-sun=Второй\n',
                encoding='utf-8',
            )
            dups = cfglib.find_duplicate_keys(cfg)
            self.assertEqual(dups, {('', 'ds-no-sun'): 2})

    def test_engine_tag_recognises_shortcut_and_other_rich_tags(self):
        sample = (
            'Нажмите [shortcut=linox-shortcut_enter-elevator], '
            'наденьте [armor=power-armor], '
            'откройте [tip=electric-network] и [special-item=blueprint].'
        )
        self.assertEqual(
            cfglib.ENGINE_TAG.findall(sample),
            [
                '[shortcut=linox-shortcut_enter-elevator]',
                '[armor=power-armor]',
                '[tip=electric-network]',
                '[special-item=blueprint]',
            ],
        )


if __name__ == '__main__':
    unittest.main()
