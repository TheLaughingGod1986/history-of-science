# J4682 pinned 013 runner (J4845)

`runner_013_b1ad0a55.py` is a byte-for-byte copy of
`02_Video-Projects/013_Darwin-Wallace-Evolution/07_Edit-Project/_mint_flow_v01_pass1.py`
as reviewed for J4682/J4688 (sha256 b1ad0a558f6bffeb366e9f6a6efe75548426e27e68f78b915c0fb5a4fe1466f0).

It exists only so `guarded_apply.py` keeps its exact runner pin while the live 013 runner
takes still-control fixes (HOS PR 928, J4806). Never run it as a Flow runner: its still
guards are the old, defective ones. The guard refuses unless the live runner's accounting
code (SharedFlowAccounting, WriterLock, now_iso, require_active_spend_destination,
GENERATION_FAILED_EVIDENCE and every module-level name they reach) is identical to this
copy's, and every plan and approval also pins the live runner's whole-file hash.
