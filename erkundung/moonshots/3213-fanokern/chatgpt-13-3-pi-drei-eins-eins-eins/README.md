# Exact five-row test for 13.3, pi' = 3, (u,dOmega,qOmega)=(1,1,1)

Run `PYTHONSAFEPATH=1 ./run.sh` (Python 3 standard library, Bash, g++ C++17).
It compiles two independent stages, uses a disposable directory, runs four model
groups in parallel and compares 17 bytewise reference files. Reference wall time
43.393 seconds, exit 0 (check.log). No network or external solver.

Inputs from main, prefix erkundung/moonshots/3213-fanokern/chatgpt-13-3-pi-drei-nebentupel/:
* ref/pencilout/contract-1.jsonl = models.jsonl, Git blob e703b638e510e776ed5f633e3615a47576551f13
* ref/final/final-1.jsonl = rows.jsonl, Git blob 9e0f4a2cbde3905ae4f8ef0066daff66684203b9

prepare.py generates model.txt and shapes.txt, with model IDs zero based.
test.cpp enumerates the joint five-map image; its 64 witness lines are normalized
image forms, not factor lists. In ref/test4.txt each line specifies model,
d, upper j, upper D_in, upper D_in+9, Z basis, normalized maps, generous D rank,
combined norm rank, full norm rank.
verify_inputs.py independently verifies the binary linear carrier identities,
normal space and local mask roles, generic rank three on the remaining Z, and ranks
of the pure and normal spaces of all 64 split forms.
hyper.cpp then enumerates normalized additional annihilators; the ordinary mode
tests both point carriers at the end, the point-first mode checks them early and
drops the farb-hull filter. Both leave no form. summarize.py creates an empty final
rest.jsonl only when every normal-form group has the reported counts and zero
remaining forms. In default run.sh the references are not rewritten.
See the companion report for all assumptions and why the filters are necessary.
