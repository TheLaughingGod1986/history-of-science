"""Run the real pricing CLI on disposable film copies, including corruptions."""
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
FILM = ROOT / '02_Video-Projects/137_Accidental-Inventions-That-Changed-The-World'


class ActivePricing(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.film = Path(self.temp.name) / FILM.name
        edit = self.film / '07_Edit-Project'
        self.plan = edit / 'PICTURE_PLAN_v04.json'
        self.checker = edit / 'verify_flow_pricing_v04.py'
        files = ['status.json', *[
            '07_Edit-Project/' + name for name in (
                'PICTURE_PLAN_v04.json', 'FLOW_PRICING_LIVE_2026-12-22_J6232.json',
                'COST_MANIFEST_v04.md', 'verify_flow_pricing_v04.py')],
            *[f'07_Edit-Project/parts/part-{i:02}_plates_v04.json' for i in range(1, 6)],
            '10_Shorts/S01_plates_v04.json', '10_Shorts/S02_plates_v04.json']
        for name in files:
            dest = self.film / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(FILM / name, dest)
        self.original = self.plan.read_text()

    def run_checker(self):
        return subprocess.run([sys.executable, str(self.checker)], capture_output=True, text=True)

    def mutate(self, fn):
        doc = json.loads(self.original)
        fn(doc)
        self.plan.write_text(json.dumps(doc))

    def assert_rejected(self, diagnostic):
        result = self.run_checker()
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn('FAIL', result.stdout)
        self.assertIn(diagnostic, result.stdout)
        self.assertNotIn('Traceback', result.stderr)

    def test_unchanged_plan_passes(self):
        result = self.run_checker()
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn('sum=1131', result.stdout)

    def test_each_part_and_short_corrupt_cost_fails(self):
        for group, count in [('per_part', 5), ('shorts', 2)]:
            for index in range(count):
                with self.subTest(group=group, index=index):
                    self.mutate(lambda d: d[group][index].update(video_credits_try1_planned=1))
                    self.assert_rejected('video_credits_try1_planned: got 1')

    def test_unavailable_lp_reintroduced_into_confirmed_totals_fails(self):
        self.mutate(lambda d: d['totals'].update(video_credits_try1_planned_lp=636, combined_credits_confirmed=True))
        self.assert_rejected('unavailable LP field in active confirmed totals')

    def test_old_lp_costs_even_with_consistent_sum_fail(self):
        def restore(d):
            for group in ('per_part', 'shorts'):
                for row, old in zip(d[group], d['historical_unavailable_lower_priority'][group]):
                    row['video_credits_try1_planned'] = old['video_credits_try1_planned']
            d['totals']['video_credits_try1_planned'] = 636
            d['totals']['combined_credits_try1_planned'] = 636
        self.mutate(restore)
        self.assert_rejected('expected 298')

    def test_explicit_scenario_required_for_every_segment(self):
        for group in ('per_part', 'shorts'):
            with self.subTest(group=group):
                self.mutate(lambda d: d[group][0].pop('cost_scenario'))
                self.assert_rejected('explicit cost scenario mismatch')

    def test_active_total_corruption_fails(self):
        self.mutate(lambda d: d['totals'].update(video_credits_try1_planned=1))
        self.assert_rejected('active totals.video_credits_try1_planned')

    def test_availability_and_confirmation_flags_fail_closed(self):
        for field, value in [('veo_lite_lower_priority_available', True),
                             ('selected_scenario_available', False),
                             ('combined_credits_confirmed', False),
                             ('unknown_pricing_items', ['unknown'])]:
            with self.subTest(field=field):
                self.mutate(lambda d: d['totals'].update({field: value}))
                self.assert_rejected('FAIL')

    def test_missing_duplicate_or_extra_segment_fails(self):
        for change in (lambda d: d['shorts'].pop(),
                       lambda d: d['per_part'].append(d['per_part'][0].copy())):
            self.mutate(change)
            self.assert_rejected('active segment membership/order mismatch')

    def test_historical_lp_cannot_be_marked_available(self):
        self.mutate(lambda d: d['historical_unavailable_lower_priority'].update(available=True))
        self.assert_rejected('historical Lower Priority estimates must be explicitly unavailable')

    def test_raw_row_duration_changes_are_detected(self):
        path = self.film / '07_Edit-Project/parts/part-01_plates_v04.json'
        doc = json.loads(path.read_text())
        row = next(r for r in doc['plates'] if r['source_kind'] == 'flow_omni_1_2_flash')
        row['clip_seconds'] = 9
        path.write_text(json.dumps(doc))
        self.assert_rejected('video_credits_try1_planned')

    def corrupt_markdown_cell(self, label, column, replacement):
        path = self.checker.with_name('COST_MANIFEST_v04.md')
        lines = path.read_text().splitlines()
        for index, line in enumerate(lines):
            if line.startswith('| ' + label + ' |'):
                cells = line.split('|')
                cells[column + 1] = ' ' + replacement + ' '
                lines[index] = '|'.join(cells)
                break
        else:
            self.fail('Missing fixture row ' + label)
        path.write_text('\n'.join(lines) + '\n')

    def test_markdown_part01_cum_d_corruption_fails(self):
        self.corrupt_markdown_cell('Part 01', 11, '`368`')
        self.assert_rejected('Markdown Part 01.Cum D')

    def test_markdown_total_corruption_fails(self):
        self.corrupt_markdown_cell('**Total**', 11, '**`1,306`**')
        self.assert_rejected('Markdown Total.Cum D')

    def test_every_markdown_numeric_cell_is_checked(self):
        path = self.checker.with_name('COST_MANIFEST_v04.md')
        original = path.read_text()
        for label in ['Part 01', 'Part 02', 'Part 03', 'Part 04', 'Part 05',
                      'Short S01', 'Short S02', '**Total**']:
            for column in range(1, 12):
                with self.subTest(label=label, column=column):
                    path.write_text(original)
                    self.corrupt_markdown_cell(label, column, '`9999`')
                    self.assert_rejected('Markdown ' + label.replace('*', '') + '.')

    def test_markdown_composite_values_are_checked(self):
        for column, replacement in [(1, '26 (25)'), (3, '14 (`71`)'),
                                     (4, '12 (`5/5/3` = `207`)'),
                                     (4, '12 (`5/5/2` = `208`)')]:
            with self.subTest(column=column, replacement=replacement):
                self.corrupt_markdown_cell('Part 01', column, replacement)
                self.assert_rejected('Markdown Part 01.')
                shutil.copy2(FILM / '07_Edit-Project/COST_MANIFEST_v04.md',
                             self.checker.with_name('COST_MANIFEST_v04.md'))

    def test_markdown_missing_duplicate_or_extra_row_fails(self):
        path = self.checker.with_name('COST_MANIFEST_v04.md')
        original = path.read_text()
        row = next(line for line in original.splitlines() if line.startswith('| Part 01 |'))
        for replacement in ('', row + '\n' + row, row + '\n' + row.replace('Part 01', 'Part 06')):
            with self.subTest(replacement=replacement):
                path.write_text(original.replace(row, replacement))
                self.assert_rejected('Markdown segment table: row membership/order mismatch')

    def test_generation_and_cap_remain_disabled(self):
        for field, value in [('generation_authorized', True), ('authorized_spend_cap_credits', 25)]:
            with self.subTest(field=field):
                self.mutate(lambda d: d['active_cost_scenario'].update({field: value}))
                self.assert_rejected('must not authorize generation/spend')


if __name__ == '__main__':
    unittest.main()
