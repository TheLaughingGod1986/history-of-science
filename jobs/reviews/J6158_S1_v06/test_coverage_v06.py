"""J6219 regressions for every J6213 finding, run against the actual v06 active_generation.py. ActualJS cases execute
the real STATE_JS in a disposable offline headless Chrome (set_content pages, no profile, no network, no Flow). Each
J6213 DOM_PROBE counterexample must now be DOM-non-inactive AND the shipped check must still STOP unknown."""
import unittest
import test_coverage_v05 as F
from test_coverage_v05 import AG, GIF, page_html, tile, stop_state, idle_read

SCR = 'cdk-virtual-scrollable page-container no-header'


class ShippedDefaultV06(unittest.TestCase):
    def test_still_disabled_and_sourceless(self):
        self.assertEqual(AG.COVERAGE_SOURCES, ())
        self.assertIsNone(AG.coverage_proof(None, ()))
        self.assertEqual(stop_state(idle_read())[0], 'unknown')

    def test_inspection_boundary_documented_without_overclaim(self):
        b = AG.INSPECTION_BOUNDARY
        self.assertIn('cannot see', b); self.assertIn('COVERAGE_SOURCES', b)
        self.assertNotIn('arbitrary unknown activity is detected', b)

    def test_tile_unrecognised_classifies_unknown(self):
        self.assertEqual(AG.classify(idle_read(tile_unrecognised=['tile x'])), 'unknown')
        self.assertEqual(stop_state(idle_read(tile_unrecognised=['tile x']))[0], 'unknown')

    def test_missing_tile_unrecognised_field_is_malformed(self):
        r = idle_read(); del r['tile_unrecognised']
        self.assertEqual(stop_state(r)[0], 'unknown')


class ActualJSV06(F.ActualJS):
    """Inherits the v05 browser fixture; the inherited v05 ActualJS cases also run again here against v06."""
    def dom(self, html):
        r = self.read(html)
        st = self.both(r)
        self.assertNotEqual(st[0], 'inactive', r); self.assertEqual(st[1], 'unknown' if st[0] == 'unknown' else st[0])
        return r, st

    # J6213 finding 1: each required scroll ancestor missing independently
    def test_missing_scrollable_ancestor(self):
        r, st = self.dom(page_html([tile('fixture-1')]).replace(SCR, 'page-container no-header'))
        self.assertTrue(r['virtualized']); self.assertEqual(st, ('unknown', 'unknown'))

    def test_missing_viewport_ancestor(self):
        html = page_html([tile('fixture-1')]).replace('<cdk-virtual-scroll-viewport', '<div').replace(
            '</cdk-virtual-scroll-viewport>', '</div>')
        r, st = self.dom(html)
        self.assertTrue(r['virtualized']); self.assertEqual(st, ('unknown', 'unknown'))

    def test_viewport_outside_scrollable_wrong_order(self):
        html = ('<cdk-virtual-scroll-viewport style="display:block"><div class="%s">'
                '<button aria-label="All media" aria-pressed="true">x</button>'
                '<div class="virtual-scroll-container"><div class="tile-row virtual-item-container">%s</div></div>'
                '</div></cdk-virtual-scroll-viewport>') % (SCR, tile('fixture-1'))
        r, st = self.dom(html)
        self.assertTrue(r['virtualized'])

    # J6213 finding 2: activity/media outside the two inspected child levels
    def test_unknown_inside_date_header(self):
        r, st = self.dom(page_html([tile('fixture-1'),
            '!<div class="date-header virtual-item-container"><flow-pending-tile>working</flow-pending-tile></div>']))
        self.assertTrue(r['unrecognised']); self.assertEqual(st, ('unknown', 'unknown'))

    def test_neutral_element_inside_date_header(self):
        r, st = self.dom(page_html([tile('fixture-1'), '!<div class="date-header virtual-item-container"><span>x</span></div>']))
        self.assertEqual(st, ('unknown', 'unknown'))

    def test_unknown_outside_gallery(self):
        r, st = self.dom(page_html([tile('fixture-1')], extra='<flow-pending-tile>working</flow-pending-tile>'))
        self.assertTrue(r['unrecognised']); self.assertEqual(st, ('unknown', 'unknown'))

    def test_activity_class_outside_gallery(self):
        r, st = self.dom(page_html([tile('fixture-1')], extra='<div class="mat-spinner-host loading"></div>'))
        self.assertEqual(st, ('unknown', 'unknown'))

    def test_unready_video_outside_tile_without_id(self):
        r, st = self.dom(page_html([tile('fixture-1')], extra='<video></video>'))
        self.assertEqual(r['orphan_media'], 1); self.assertEqual(r['video_unready'], 1)
        self.assertEqual(st, ('unknown', 'unknown'))

    def test_ready_shaped_video_outside_tile_without_id_still_orphan(self):
        r, st = self.dom(page_html([tile('fixture-1')], extra='<div><video muted></video></div>'))
        self.assertEqual(r['orphan_media'], 1)

    def test_tile_outside_gallery(self):
        r, st = self.dom(page_html([tile('fixture-1')], extra=tile('fixture-2')))
        self.assertIn('tile-outside-gallery-row', r['unrecognised']); self.assertEqual(st, ('unknown', 'unknown'))

    def test_nested_tile_inside_tile(self):
        nested = tile('fixture-2', '<flow-image-tile><img class="image fluid-image" data-media-id="fixture-2" src="%s">'
                      '</flow-image-tile>%s' % (GIF, tile('fixture-3')))
        r, st = self.dom(page_html([tile('fixture-1') + nested]))
        self.assertEqual(st[1], 'unknown')

    # recognised row contents validated, not trusted by class
    def test_extra_pending_element_inside_valid_tile(self):
        inner = ('<flow-image-tile><img class="image fluid-image" data-media-id="fixture-2" src="%s"></flow-image-tile>'
                 '<flow-pending-overlay></flow-pending-overlay>' % GIF)
        r, st = self.dom(page_html([tile('fixture-1') + tile('fixture-2', inner)]))
        self.assertEqual(r['tile_unrecognised'], ['tile fixture-2']); self.assertEqual(st, ('unknown', 'unknown'))

    def test_row_with_both_row_classes(self):
        r, st = self.dom(page_html([tile('fixture-1'),
            '!<div class="date-header tile-row virtual-item-container"></div>']))
        self.assertEqual(st, ('unknown', 'unknown'))

    def test_two_galleries(self):
        r, st = self.dom(page_html([tile('fixture-1')], extra='<div class="virtual-scroll-container"></div>'))
        self.assertEqual(st, ('unknown', 'unknown'))

    def test_idle_control_unchanged(self):
        r = self.read(page_html([tile('fixture-id-001') + tile('fixture-id-002')]))
        self.assertEqual((r['unrecognised'], r['tile_unrecognised'], r['orphan_media']), ([], [], 0))
        self.assertEqual(self.both(r), ('inactive', 'unknown'))


del F  # keep the v05 module's ActualJS discoverable once, from its own file


if __name__ == '__main__':
    unittest.main()
