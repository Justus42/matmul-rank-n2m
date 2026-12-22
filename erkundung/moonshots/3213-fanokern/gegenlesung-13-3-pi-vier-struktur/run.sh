#!/usr/bin/env bash
# Own re-check of the structure part of pi' = 4 (K14, E13, K13, F5).
# Needs Bash, Python 3 (standard library only) and a C compiler (cc or gcc).
# Compares every output with ref/ and checks the git blobs of the input data.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
cd "$here"
export PYTHONPATH="$here"

# input data (not code) of the reports, by git blob
blob() { python3 -B -c 'import hashlib,sys; d=open(sys.argv[1],"rb").read(); print(hashlib.sha1(b"blob %d\0" % len(d) + d).hexdigest())' "$1"; }
check_blob() {
  local got; got="$(blob "$1")"
  if [ "$got" != "$2" ]; then echo "Eingabe $1: Blob $got statt $2"; exit 1; fi
}
check_blob eingabe/models-stage1.jsonl 90e5394e67c007761251724c4183d05a1f20cda3
check_blob ../chatgpt-13-3-klassen-elf-bis-dreizehn/ref/models.jsonl c184eccfc031851bff8e83934edaab9a4ee8381f
check_blob ../chatgpt-13-3-klassen-elf-bis-dreizehn/ref/surviving-signatures.jsonl 7fd89efcc448885ce2aa87d87b3d85dcdf215601

cc_bin="$(command -v cc || command -v gcc)"
"$cc_bin" -O2 -o "$work/normalform" normalform.c
start=$(date +%s)
"$work/normalform" > "$work/normalform.txt"
diff -u ref/normalform.txt "$work/normalform.txt"

# second, separately written evaluation on every 101st form
"$work/normalform" sample 101 > "$work/sample-c.txt"
python3 -B normalform_check.py 101 > "$work/sample-py.txt"
cmp "$work/sample-c.txt" "$work/sample-py.txt"
diff -u ref/sample101.txt "$work/sample-py.txt"

for s in klasse14 klasse13 normalen traeger abhaengig einer lemmata; do
  python3 -B "$s.py" > "$work/$s.txt"
  diff -u "ref/$s.txt" "$work/$s.txt"
done
end=$(date +%s)
echo "Alle zehn Referenzvergleiche stimmen ($((end - start)) s)."
