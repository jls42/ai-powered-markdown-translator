"""Format des nombres, style et variante de langue dans les instructions système.

Un « 120 000 » français restait tel quel en chinois, en hindi ou en arabe,
surtout dans les tableaux : deux consignes y demandaient de préserver les
« numbers ». Ces tests verrouillent la règle et son accord avec les consignes
qui l'entourent ; l'effet sur un modèle, lui, se mesure par un appel réel.
"""

import os
import re
import sys
import unittest
from types import SimpleNamespace

# Vise `src/` et non la racine : le test importe ainsi le PAQUET, pas
# l'arbre source, et une erreur d'empaquetage devient visible.
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from aipmt import prompts
from aipmt.news import _EUROPEAN_PORTUGUESE_RULE

TARGET_LANGS = (
    "ar",
    "de",
    "en",
    "es",
    "fr",
    "hi",
    "it",
    "ja",
    "ko",
    "nl",
    "pl",
    "pt",
    "ro",
    "sv",
    "zh",
)


def _instructions(target_lang="zh", news=False, is_translation_note=False):
    args = SimpleNamespace(source_lang="fr", target_lang=target_lang, news=news)
    return prompts._build_system_instructions(args, is_translation_note)


class TestNumberFormatContract(unittest.TestCase):
    def test_contract_applies_once_to_every_target_with_or_without_news(self):
        for target_lang in TARGET_LANGS:
            for news in (False, True):
                with self.subTest(target_lang=target_lang, news=news):
                    text = _instructions(target_lang, news)
                    self.assertEqual(text.count(prompts._NUMBER_FORMAT_CONTRACT), 1)

    def test_contract_names_each_convention(self):
        contract = prompts._NUMBER_FORMAT_CONTRACT
        for line in (
            "English, Chinese, Japanese, Korean, Arabic: `350,000` and `2.75`",
            "Hindi: `3,50,000` (Indian grouping) and `2.75`",
            "German, Spanish, Italian, Dutch, Portuguese, Romanian: `350.000` or `350 000`, and `2,75`",
            "French, Polish, Swedish: `350 000` and `2,75`",
        ):
            with self.subTest(line=line):
                self.assertIn(line, contract)

    def test_contract_keeps_values_and_excludes_what_only_looks_like_a_number(self):
        contract = prompts._NUMBER_FORMAT_CONTRACT
        self.assertIn("The VALUE never changes", contract)
        self.assertIn("never round", contract)
        self.assertIn("digits 0-9", contract)
        for excluded in (
            "version numbers",
            "model or product names",
            "`Llama 3 405B`",
            "identifiers",
            "dates",
            "years",
            "code",
            "URLs",
            "placeholders",
        ):
            with self.subTest(excluded=excluded):
                self.assertIn(excluded, contract)

    def test_digits_stay_digits(self):
        """« 120 000 » rendu par « 12万 » est une conversion qu'aucun contrôle ne vérifie."""
        contract = prompts._NUMBER_FORMAT_CONTRACT
        self.assertIn("A number the source writes in digits only stays in digits", contract)
        self.assertIn("`350 000` never becomes `35万` or `3.5 लाख`", contract)

    def test_magnitude_words_use_native_counting_units(self):
        """Exiger les mêmes chiffres partout donnait « 1.5 百万 » au lieu de « 150 万 »."""
        contract = prompts._NUMBER_FORMAT_CONTRACT
        self.assertIn("Only when the source itself uses a magnitude word", contract)
        self.assertIn("`275 万` in Chinese, `275万` in Japanese, `275만` in Korean", contract)
        self.assertNotIn("drop a digit", contract)

    def test_table_rules_preserve_the_value_not_the_notation(self):
        """« preserve … numbers » dans un tableau contredirait le contrat."""
        text = _instructions()
        table_rules = re.findall(r"(?:For|In) Markdown tables, preserve [^.;]*", text)
        self.assertEqual(len(table_rules), 2)
        for rule in table_rules:
            with self.subTest(rule=rule):
                self.assertIn("numeric values", rule)
                self.assertNotIn("numbers", rule)

    def test_front_matter_rules_are_unchanged(self):
        text = _instructions()
        self.assertIn(
            "In YAML/TOML/JSON front matter, preserve keys, nesting, arrays, booleans, numbers, "
            "dates, paths, file references, identifiers, and tag-like taxonomies.",
            text,
        )
        self.assertIn(
            "Keep technical or structural fields unchanged: dates, slugs, paths, file references, "
            "tag arrays, ids, booleans, numbers, and identifier-like values.",
            text,
        )

    def test_translation_note_prompt_stays_minimal(self):
        self.assertNotIn("number_format_contract", _instructions(is_translation_note=True))


class TestNewsStyleRule(unittest.TestCase):
    """Un segment ne voit pas les autres : le style doit être imposé, pas « cohérent »."""

    def test_rule_names_the_expected_style(self):
        for target_lang, expected in (
            ("ja", ("だ・である調", "です", "ます")),
            ("ko", ("해라체", "-습니다")),
            ("pt", ("European Portuguese", "`utilizador`", "`mil milhões`", "`blog` stays")),
        ):
            with self.subTest(target_lang=target_lang):
                text = _instructions(target_lang, news=True)
                self.assertEqual(text.count(f'<news_style_rule target="{target_lang}">'), 1)
                self.assertEqual(text.count("</news_style_rule>"), 1)
                for fragment in expected:
                    self.assertIn(fragment, text)

    def test_rule_is_limited_to_news_and_to_the_languages_that_need_it(self):
        for target_lang in TARGET_LANGS:
            with self.subTest(target_lang=target_lang):
                self.assertNotIn("news_style_rule", _instructions(target_lang, news=False))
                if target_lang not in ("ja", "ko", "pt"):
                    self.assertNotIn("news_style_rule", _instructions(target_lang, news=True))

    def test_final_checks_stay_last(self):
        for target_lang in ("ja", "ko", "pt"):
            with self.subTest(target_lang=target_lang):
                self.assertTrue(
                    _instructions(target_lang, news=True).endswith("</news_final_checks>")
                )


class TestPortugueseVariant(unittest.TestCase):
    """« pt » ne nomme pas de variante : la règle impose celle du Portugal, dans tous les modes."""

    def test_rule_is_sent_exactly_once_with_or_without_news(self):
        for news in (False, True):
            with self.subTest(news=news):
                text = _instructions("pt", news)
                self.assertEqual(text.count(_EUROPEAN_PORTUGUESE_RULE), 1)
                self.assertEqual(text.count("European Portuguese"), 1)

    def test_rule_has_its_own_block_outside_news(self):
        block = '<target_variant_rule target="pt">'
        self.assertEqual(_instructions("pt").count(block), 1)
        self.assertTrue(_instructions("pt").endswith("</target_variant_rule>"))
        self.assertNotIn(block, _instructions("pt", news=True))

    def test_other_targets_never_receive_it(self):
        """`pt-BR` compris : seul le code exact `pt` désigne le portugais du Portugal."""
        for target_lang in (*TARGET_LANGS, "pt-BR"):
            if target_lang == "pt":
                continue
            for news in (False, True):
                with self.subTest(target_lang=target_lang, news=news):
                    self.assertNotIn("European Portuguese", _instructions(target_lang, news))


if __name__ == "__main__":
    unittest.main()
