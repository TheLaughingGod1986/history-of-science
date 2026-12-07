#!/bin/bash
# J5050: fresh mirror, bundle (NAS, never pushed), old bundle hash checks, private rehearsal. Prints counts/hashes only.
set -euo pipefail
B=/Volumes/MiniWork/scratch/j5050-backup-20261207; NAS=/Volumes/data/mac-mini-archive/repo-backups
D=/Volumes/MiniWork/scratch/j5050-hos-wt/jobs/reviews/J2537/J5050_2026-12-07
mkdir -p $B; cd $B
echo "[$(date -u +%TZ)] mirror clone"
[ -e hos-original.git ] && { echo "mirror exists; refusing"; exit 3; }
git clone --mirror -q https://github.com/TheLaughingGod1986/history-of-science.git hos-original.git
git -C hos-original.git remote remove origin
git -C hos-original.git for-each-ref --format='%(objectname) %(refname)' | sort -k2 > refs.txt
echo "refs $(wc -l < refs.txt)"
echo "[$(date -u +%TZ)] old bundle hashes"
for o in J2537-20261118 J4212-20261130; do echo "$o $(shasum -a 256 $NAS/$o/hos-before-rewrite.bundle | cut -c1-64)"; done > old_bundles.txt
cat old_bundles.txt
echo "[$(date -u +%TZ)] coverage of current heads by 30 Nov bundle"
git bundle list-heads $NAS/J4212-20261130/hos-before-rewrite.bundle | sort -k2 > old30_heads.txt
missing=0; while read oid ref; do git -C hos-original.git cat-file -e $oid 2>/dev/null; grep -q "^$oid $ref\$" old30_heads.txt || missing=$((missing+1)); done < refs.txt
echo "refs not identical in 30 Nov bundle: $missing" | tee coverage.txt
if [ "$missing" -gt 0 ]; then
  echo "[$(date -u +%TZ)] fresh bundle"
  git -C hos-original.git bundle create $B/hos-before-rewrite.bundle --all 2>/dev/null
  git -C hos-original.git bundle verify $B/hos-before-rewrite.bundle > bundle-verify.log 2>&1
  L=$(shasum -a 256 hos-before-rewrite.bundle | cut -c1-64)
  mkdir -p $NAS/J5050-20261207; [ -e $NAS/J5050-20261207/hos-before-rewrite.bundle ] && { echo "NAS bundle exists; refusing"; exit 4; }
  cp hos-before-rewrite.bundle $NAS/J5050-20261207/
  N=$(shasum -a 256 $NAS/J5050-20261207/hos-before-rewrite.bundle | cut -c1-64)
  echo "local $L nas $N bytes $(stat -f %z hos-before-rewrite.bundle)" | tee bundle.txt
  [ "$L" = "$N" ] || { echo "NAS hash mismatch"; exit 6; }
fi
echo "[$(date -u +%TZ)] rehearsal"
J5050_PINDIR=/Volumes/MiniWork/scratch/j5050-hos-wt/jobs/reviews/J2537 python3 $D/rehearse.py
echo "[$(date -u +%TZ)] rehearsal exit 0"
