# J7425 privacy repair

Four recovery pointers now use the NAS and mount-relative archive locations. Existing local mount paths and recovery inventories are preserved. No NAS access or changes; diagnosis conclusions unchanged.

Focused privacy test: 5 tests, OK. Full Python suite initially ran 550 tests with 5 environment failures (process inspection denied and macOS temporary-path alias comparisons), 3 skips; rerun with process inspection enabled and canonical temporary directory recorded separately in the studio report.

Required check_all: failed only the email ratchet, which flags the existing J2213_FLOW_MINT.json in film 006. Other checks passed. No unrelated file or test was changed to hide this failure.

Complete proposed diff reviewed: the existing diagnosis and four pointer replacements. Removed lines contain the historical private addresses; additions contain none. Chief exact-head review and green CI remain required. No merge or production approval.
