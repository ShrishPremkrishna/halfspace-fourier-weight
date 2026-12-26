#!/bin/bash
# second-kernel.sh : after check.sh, two kernels written independently of Lean's read the final theorems with everything they use, mathlib included.
# leanexport, con-leche and nanoda_bin come with the Lean toolchain. The first run also compares with Challenge.lean, which states definitions and theorems with mathlib alone;
# as a control, the same comparison must fail for a challenge with 3 / π in place of 2 / π.
cd "$(dirname "$0")" || exit 1; P=$(cd "${LEAN_PACKAGE_DIR:-.lake/packages}" && pwd) || exit 1; export PATH=$HOME/.elan/toolchains/$(sed 's|/|--|;s|:|---|' lean-toolchain)/bin:$PATH
[ -f .out/Half/Audit.olean ] || { echo "FAIL: run check.sh first"; exit 1; }
F="-DrelaxedAutoImplicit=false -DmaxSynthPendingDepth=3"
LM=; for d in "$P"/*/; do LM=$LM:$d.lake/build/lib/lean; done; LM=${LM#:}; O=.out/second; mkdir -p $O/ch $O/bad
C="Halfspace.regular_halfspaces Halfspace.regular_halfspaces_threshold Halfspace.exists_regular"
sed 's|2 / π|3 / π|' Challenge.lean > $O/bad/Challenge.lean
LEAN_PATH=$LM lean $F -o $O/ch/Challenge.olean Challenge.lean > /dev/null && LEAN_PATH=$LM lean $F -o $O/bad/Challenge.olean $O/bad/Challenge.lean > /dev/null &&
  LEAN_PATH=$PWD/$O/ch:$LM leanexport Challenge -- $C > $O/challenge.ndjson && LEAN_PATH=$PWD/$O/bad:$LM leanexport Challenge -- $C > $O/bad.ndjson &&
  LEAN_PATH=$PWD/.out:$LM leanexport Half.Audit -- $C > $O/all.ndjson || { echo "FAIL: export"; exit 1; }
ls -l $O/all.ndjson | awk '{printf "export: %.1f GB\n", $5 / 1e9}'
echo "{\"export_file_path\": \"$PWD/$O/all.ndjson\", \"use_stdin\": false, \"permitted_axioms\": [\"propext\",\"Classical.choice\",\"Quot.sound\"], \"unpermitted_axiom_hard_error\": true, \"nat_extension\": true, \"string_extension\": true, \"num_threads\": ${JOBS:-2}}" > $O/nanoda.json
con-leche --jobs=${JOBS:-2} --compare $O/challenge.ndjson $O/all.ndjson 2>&1 | tee $O/first.txt; [ ${PIPESTATUS[0]} = 0 ] || { echo "FAIL: con-leche"; exit 1; }
for t in $C; do grep -qF "theorem $t justified by the solution" $O/first.txt || { echo "FAIL: con-leche did not compare $t"; exit 1; }; done   # an empty challenge would be accepted
nanoda_bin $O/nanoda.json || { echo "FAIL: nanoda"; exit 1; }; echo "nanoda accepts"
con-leche --trusted --jobs=${JOBS:-2} --compare $O/bad.ndjson $O/all.ndjson > $O/bad.txt 2>&1 && { echo "FAIL: the control was accepted"; exit 1; }
echo "control refused: $(grep -v '^ *$' $O/bad.txt | tail -1 | cut -c1-300)"
rm -rf $O; echo "OK: both kernels accept, and these are the statements of Challenge.lean: $C"
