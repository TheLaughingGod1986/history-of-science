"""Run original 111 regressions with only the disclosed two-line integration kernel overlay."""
from pathlib import Path
import sys
import unittest
here = Path(__file__).resolve().parent
sys.path[:0] = [str(here), str(here.parent/'J5989')]
import sweep_unified
import paired_proposal
assert Path(sweep_unified.__file__).parent == here
assert Path(paired_proposal.__file__).parent == here
suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromName(name) for name in
                          ('test_copy_regressions','test_paired_proposal','test_revision','test_review_fixes'))
result = unittest.TextTestRunner(verbosity=2).run(suite)
raise SystemExit(not result.wasSuccessful())
