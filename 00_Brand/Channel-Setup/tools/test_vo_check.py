#!/usr/bin/env python3
"""Tests for vo_check.norm(): what counts as the same word (no audio, no faster-whisper)."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import vo_check  # noqa: E402


class Norm(unittest.TestCase):
    def same(self, script: str, heard: str):
        self.assertEqual(vo_check.norm(script), vo_check.norm(heard))

    def test_decade_heard_as_digits(self):
        # 008 Part 02, 7 Oct 2026: the full-file pass FAILED "in the forties" vs "in the"
        self.same("In the seventeen-forties, electricity was a party trick.",
                  "In the 1740s, electricity was a party trick.")

    def test_year_heard_as_digits(self):
        self.same("In seventeen forty-nine, Franklin wrote", "In 1749, Franklin wrote")
        self.same("In May seventeen fifty-two, in a garden", "In May 1752, in a garden")

    def test_us_spellings_match_uk_script(self):
        self.same("Travelling lecturers rubbed glass", "Traveling lecturers rubbed glass")
        self.same("of the same colour they both moved", "of the same color they both moved")
        self.same("an invention called a Leyden jar", "an invention called a Leiden jar")

    def test_real_word_change_still_differs(self):
        self.assertNotEqual(vo_check.norm("a garden at Marly near Paris"), vo_check.norm("a garden at Mali near Paris"))
        self.assertNotEqual(vo_check.norm("in the forties"), vo_check.norm("in the fortress"))
        self.assertNotEqual(vo_check.norm("what was doing the shaping"), vo_check.norm("what was doing was shaping"))
        self.assertNotEqual(vo_check.norm("one second later"), vo_check.norm("one sec later"))
        self.assertNotEqual(vo_check.norm("one second later"), vo_check.norm("one later"))
        self.assertNotEqual(vo_check.norm("the first of July"), vo_check.norm("the of July"))
        self.assertNotEqual(vo_check.norm("the third of July"), vo_check.norm("the fourth of July"))

    def test_decimal_percent_currency_heard_as_digits(self):
        # J6032 / J6027: HOS 137 v01 takes FAILED on 'point', 'percent' and 'dollars'
        self.same("pulsed for one point eight milliseconds", "pulsed for 1.8 milliseconds")
        self.same("Ninety percent of testers", "90% of testers")
        self.same("Ninety percent of testers", "90 per cent of testers")
        self.same("nearly two hundred thousand dollars in debt", "nearly $200,000 in debt")
        self.same("nearly two hundred thousand dollars in debt", "nearly 200,000 dollars in debt")
        self.same("one point five million dollars", "$1.5 million")
        # faster-whisper word tokens joined with spaces (HOS 137 Part 01/02 transcripts)
        self.same("pulsed for one point eight milliseconds,", "pulsed for 1 .8 milliseconds,")
        self.same("nearly two hundred thousand dollars in debt", "nearly $200 ,000 in debt")
        self.same("two hundred and seventy degrees Fahrenheit", "270°F")
        # both sides: a written script line matches a spelled-out transcript too
        self.same("pulsed for 1.8 milliseconds", "pulsed for one point eight milliseconds")
        self.same("90% of testers", "ninety percent of testers")
        self.same("$200,000 in debt", "two hundred thousand dollars in debt")

    def test_spoken_dates_match_written_dates(self):
        spoken = "On the third of September, nineteen twenty-eight, Fleming returned"
        for heard in ("On 3 September 1928, Fleming returned", "On September 3, 1928, Fleming returned",
                      "On September 3rd, 1928, Fleming returned", "On the 3rd of September, 1928, Fleming returned",
                      "On Sept. 3, 1928, Fleming returned",
                      "On 3rd September 1928, Fleming returned"):
            with self.subTest(heard=heard):
                self.same(spoken, heard)
                self.same(heard, spoken)
        spoken = "On Saturday the twenty-fifth of May, nineteen forty, Florey injected"
        for heard in ("On Saturday 25 May 1940, Florey injected", "On Saturday, May 25th, 1940, Florey injected",
                      "On Saturday, May 25, 1940, Florey injected", "On Saturday the 25th of May, 1940, Florey injected",
                      "On Saturday, May the 25th, 1940, Florey injected"):
            with self.subTest(heard=heard):
                self.same(spoken, heard)
                self.same(heard, spoken)
        self.same("In May seventeen fifty-two, in a garden", "In May 1752, in a garden")

    def test_number_and_date_words_still_fail_when_missing_or_wrong(self):
        differ = (
            ("pulsed for one point eight milliseconds", "pulsed for one eight milliseconds"),  # 'point' missing
            ("pulsed for one point eight milliseconds", "pulsed for 1.8 seconds"),
            ("Ninety percent of testers", "Ninety of testers"),  # 'percent' missing
            ("Ninety percent of testers", "90% testers"),
            ("two hundred thousand dollars in debt", "$200,000 debt"),
            ("two hundred thousand dollars in debt", "two hundred thousand pounds in debt"),
            ("two hundred thousand dollars in debt", "two hundred thousand in debt"),  # 'dollars' missing
            ("the third of September, nineteen twenty-eight", "September 4, 1928"),  # wrong day
            ("the third of September, nineteen twenty-eight", "the fourth of September, 1928"),
            ("the third of September, nineteen twenty-eight", "the of September, nineteen twenty-eight"),
            ("the third of September, nineteen twenty-eight", "3 October 1928"),  # wrong month
            ("the third of September, nineteen twenty-eight", "the third, nineteen twenty-eight"),  # month missing
            ("Saturday the twenty-fifth of May, nineteen forty", "the twenty-fifth of May, nineteen forty"),
            ("Saturday the twenty-fifth of May, nineteen forty", "Saturday May 24th 1940"),
            ("the third of September, nineteen twenty-eight", "4th September 1928"),
            ("one second later", "one sec later"),
        )
        for script, heard in differ:
            with self.subTest(script=script, heard=heard):
                self.assertNotEqual(vo_check.norm(script), vo_check.norm(heard))

    def test_missing_number_and_colliding_dates_fail(self):
        # J6244 FIX (HOS 7f70764f probe.py): these six pairs compared equal at PR 1136 fe40a47f
        differ = (
            ("pulsed for one point eight milliseconds", "pulsed for one point milliseconds"),  # 'eight' missing
            ("Ninety percent of testers", "percent of testers"),  # 'ninety' missing
            ("two hundred thousand dollars in debt", "dollars in debt"),  # amount missing
            ("On the third of September, Fleming returned", "On 23 September, Fleming returned"),
            ("On Saturday the twenty-fifth of May, Florey injected", "On Saturday 5 May, Florey injected"),
            ("We may first inspect the flask", "We first of May inspect the flask"),  # modal 'may'
            ("the twenty-fifth of May", "the fifth of May"),
            ("the 25th of May", "the 5th of May"),
            ("On 3 September 1928", "On 23 September 1928"),
            ("On September 3, 1928", "On September 23, 1928"),
            ("nineteen twenty-eight", "twenty-eight"),  # century word missing
            ("nineteen twenty-eight", "1929"),
            ("two hundred thousand dollars", "two thousand dollars"),
            ("one second later", "second later"),  # cardinal 'one' missing
            ("Ninety percent of testers", "Nineteen percent of testers"),
        )
        for script, heard in differ:
            with self.subTest(script=script, heard=heard):
                self.assertNotEqual(vo_check.norm(script), vo_check.norm(heard))
                self.assertNotEqual(vo_check.norm(heard), vo_check.norm(script))

    def test_modal_may_is_not_a_date(self):
        self.assertEqual(vo_check.norm("We may first inspect the flask"), ["we", "may", "1st", "inspect", "the", "flask"])
        self.same("May the twenty-fifth", "May 25th")
        self.same("May the twenty-fifth", "the 25th of May")

    def test_spoken_numbers_keep_their_value(self):
        self.same("in nineteen oh five", "in 1905")
        self.same("two thousand and eight", "2008")
        self.same("a hundred and sixty-nine", "169")
        self.same("in the sixteen-hundreds", "in the 1600s")
        self.same("ten thousand people", "10,000 people")
        # HOS 137 Part 01: 'a ten-thousand-ohm resistor' heard as 'a 10 ,000 ohm resistor'
        self.same("instead of a ten-thousand-ohm resistor", "instead of a 10 ,000 ohm resistor")

    def test_lyell_and_better_aliases(self):
        self.same("his friend Charles Lyell", "his friend Charles Lyle")
        self.same("Lyell's book", "Lyle's book")
        self.same("a half better beak", "a half bedder beak")

    def test_bethe_alias(self):
        # Hans Bethe (/ˈbeɪtə/) is pronounced identically to "beta"; faster-whisper small.en spells it "beta" (J3679)
        self.same("Bethe and Konopinski proved", "beta and Konopinski proved")
        self.same("Bethe's calculation", "beta's calculation")
        self.assertNotEqual(vo_check.norm("beta decay"), vo_check.norm("alpha decay"))

    def test_ordinal_dates(self):
        self.same("On the first of July", "On the 1st of July")
        self.same("the second of May", "the 2nd of May")
        self.same("the twenty-third of June", "the 23rd of June")
        ordinals = ("first second third fourth fifth sixth seventh eighth ninth tenth eleventh twelfth "
                    "thirteenth fourteenth fifteenth sixteenth seventeenth eighteenth nineteenth twentieth "
                    "twenty-first twenty-second twenty-third twenty-fourth twenty-fifth twenty-sixth "
                    "twenty-seventh twenty-eighth twenty-ninth thirtieth thirty-first").split()
        for n, word in enumerate(ordinals, 1):
            suffix = "th" if 10 <= n % 100 <= 20 else {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th")
            with self.subTest(n=n):
                self.same(f"the {word} of June", f"the {n}{suffix} of June")

    def test_large_ordinals(self):
        for digits, words in (
            ("40th", "fortieth"), ("50th", "fiftieth"), ("60th", "sixtieth"),
            ("70th", "seventieth"), ("80th", "eightieth"), ("90th", "ninetieth"),
            ("100th", "hundredth"), ("101st", "one hundred and first"),
            ("123rd", "one hundred and twenty-third"), ("200th", "two hundredth"),
            ("1000th", "thousandth"), ("1100th", "one thousand one hundredth"),
            ("1234th", "one thousand two hundred and thirty-fourth"),
            ("1000000th", "millionth"), ("1000000000th", "billionth"),
        ):
            with self.subTest(digits=digits):
                self.same(f"the {words} attempt", f"the {digits} attempt")

    def test_ordinal_words_are_retained(self):
        # J6244 FIX: numbers are kept as full values, so 'one' and the 'twenty' of 23rd are retained too
        self.assertEqual(vo_check.norm("first and second"), ["1st", "and", "2nd"])
        self.assertEqual(vo_check.norm("one second later"), ["1", "2nd", "later"])
        self.assertEqual(vo_check.norm("the 23rd of June"), ["the", "23rd", "of", "june"])


class ScriptLines(unittest.TestCase):
    def test_notes_after_rule_are_not_spoken(self):
        # 008 Part 05, 7 Oct 2026: the FACT_NOTES table after the last part's "---" was read as script (421 wpm)
        import tempfile
        md = ("# Title\n\n## PART 01: One\n\nFirst line.\n\n## PART 02: Two\n\n[CHAPTER CARD: Two]\n\nLast line.\n"
              "| stray | table |\n\n---\n\n## New claims for FACT_NOTES\n\n| Claim | Source |\n|---|---|\n| x | y |\n\nA note.\n")
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False) as f:
            f.write(md)
        self.assertEqual(vo_check.script_lines(Path(f.name), 2), ["Last line."])
        self.assertEqual(vo_check.script_lines(Path(f.name), 1), ["First line."])


class Verdict(unittest.TestCase):
    """J6246: the real main() verdict and exit code, with ASR and media measurements mocked (no audio)."""

    def verdict(self, script: str, heard: str):
        import contextlib, io, json
        from unittest.mock import patch
        words = [(i * .2, i * .2 + .15, w) for i, w in enumerate(heard.split())]
        out = io.StringIO()
        with patch.object(sys, "argv", ["vo_check", "fixture.wav", "--script", "fixture.md", "--part", "2", "--json"]), \
                patch.object(vo_check, "probe_duration", return_value=3), \
                patch.object(vo_check, "loudness", return_value=(-23, -3)), \
                patch.object(vo_check, "silences", return_value=[]), \
                patch.object(vo_check, "script_lines", return_value=[script]), \
                patch.object(vo_check, "transcribe", return_value=words), \
                patch.object(vo_check, "recheck_window", return_value=None), \
                patch.object(vo_check.vo_endpoint, "measure_audio_endpoint", return_value={}), \
                patch.object(vo_check.vo_endpoint, "evaluate_endpoint_gate", return_value={"fails": [], "warns": []}), \
                contextlib.redirect_stdout(out):
            code = vo_check.main()
        res = json.loads(out.getvalue())
        return code, res

    def fails(self, script: str, heard: str):
        code, res = self.verdict(script, heard)
        self.assertEqual((code, res["verdict"]), (1, "FAIL"), res)
        self.assertFalse(any("sounds alike" in w and "replace" in w for w in res["warns"]), res)
        return res

    def passes(self, script: str, heard: str):
        code, res = self.verdict(script, heard)
        self.assertEqual((code, res["verdict"]), (0, "PASS"), res)
        self.assertEqual(res["fails"], [], res)
        return res

    def test_short_hundreds_pass(self):
        for spoken, value in (("two-forty", 240), ("two thirty-nine", 239),
                              ("six-oh-two", 602), ("five twenty-nine", 529)):
            with self.subTest(spoken=spoken):
                self.passes(f"measured {value} units", f"measured {spoken} units")
                self.passes(f"measured {spoken} units", f"measured {value} units")

    def test_short_hundreds_preserve_compound_boundaries(self):
        for spoken, written in (
            ("in twenty-one twenty-five", "in 2125"),
            ("in twenty-two thirty-six", "in 2236"),
            ("one forty-second of the sample", "one 42nd of the sample"),
            ("two thirty-first of the sample", "two 31st of the sample"),
            ("one forty-second", "one forty second"),
        ):
            with self.subTest(spoken=spoken):
                self.passes(spoken, written)
                self.passes(written, spoken)

    def test_short_hundreds_do_not_waive_changes(self):
        self.fails("measured 240 units", "measured two forty-one units")
        self.fails("measured two hundred units", "measured two units")
        self.fails("measured two hundred and four units", "measured two four units")
        self.fails("measured 240 units", "measured two, forty units")
        self.fails("measured 240 units", "measured 2 40 units")
        self.fails("measured two-forty units", "measured forty units")

    def test_wrong_year_fails(self):
        res = self.fails("In nineteen twenty-eight he returned", "In 1929 he returned")
        self.assertTrue(any("number/date value differs" in f for f in res["fails"]), res)

    def test_wrong_day_fails(self):
        self.fails("On the twenty-fifth of May he returned", "On the twenty-fourth of May he returned")
        self.fails("On May 25 he returned", "On May 24 he returned")

    def test_wrong_amount_fails(self):
        self.fails("two hundred thousand dollars in debt", "two hundred dollars in debt")
        self.fails("it cost three hundred pounds then", "it cost two hundred pounds then")
        self.fails("one point eight milliseconds elapsed", "one point nine milliseconds elapsed")

    def test_missing_number_word_fails(self):
        self.fails("one point eight milliseconds elapsed", "one point milliseconds elapsed")
        self.fails("In nineteen twenty-eight he returned", "In he returned")

    def test_correct_equivalent_forms_pass(self):
        self.passes("In nineteen twenty-eight he returned", "In 1928 he returned")
        self.passes("On the twenty-fifth of May he returned", "On May 25 he returned")
        self.passes("two hundred thousand dollars in debt", "$200,000 in debt")
        self.passes("one point eight milliseconds elapsed", "1.8 milliseconds elapsed")

    def test_spelling_alias_still_sounds_alike(self):
        # thresholds unchanged: a non-number near-miss stays a warning, not a fail
        code, res = self.verdict("a garden at Marly near Paris", "a garden at Marley near Paris")
        self.assertEqual(code, 0, res)
        self.assertTrue(any("sounds alike" in w for w in res["warns"]), res)
        self.passes("of the same colour they both moved", "of the same color they both moved")


if __name__ == "__main__":
    unittest.main()
