# Exact class-quotient test: 13.3, pi' = 3, (0,1,1)

Use Python 3 (standard library), Bash, and g++ C++17.

    PYTHONSAFEPATH=1 ./run.sh

The run works in a temporary directory, builds programs and compares 18
reference outputs bytewise. No network, external solver or randomized filter.
All input paths in the report refer to the read-only public repository.
The four imported input files have their original Git blob bytes:
* rows.jsonl: 5ffd7ec6be190a05e27d2b1317ab9d821b98f4d4
* models.jsonl: 54c6ccd0637736d34c2720153d9e55d644084a64
* priorbudget.txt: 7304619a4680d920484e3bd1e9e77021dd8fc3e5
* priorshapes.txt: 422c4447a3b53d7c190b191d820b8569d0e8debe

Stages:
* prepare.py, first.cpp, verify_inputs.py enumerate joint five-map images,
  check scalar normal/role-carrier equations, output 60 split image records.
* scalar.py and visible_config.py derive the inactive hyperplane quotient,
  enumerate independent selected keys, the exact missing-colour quotient and
  the two visible-colour quotient budgets with shared key selections.
  scalarrest.json contains the intermediate 27 rows; configs.json lists the
  complete passing local configurations including unrelated rank budgets.
* canonconf.py normalizes a change of the outer binary basis and swapping
  the two visible colours; projections.txt and projectionmap.jsonl retain
  all row/signature/permutation indices.
* quotient.cpp enumerates right quotient kernels and tests the actual rank on
  their projection, with one simultaneous choice per active key for all three
  class quotients. The exact-witness lines include the full formal endpoint
  words. verify_witnesses.py independently re-evaluates these words, the
  quotient factors and class ranks.
* ref/rest.jsonl contains the remaining three numerical rows.
  ref/rest-models.jsonl gives 26 exact quotient witnesses, including formal
  slots, projection vectors, Y and active projected products, class ranks
  and all row mappings. They are **not full thirteen-column factorizations**.
* hyper_pilot.cpp and lift.py are separate necessary-condition controls;
  they do not exclude any row. hyper-pilot.txt is the original model-0
  single-functional control on all three encoded split images.
  lift-witnesses.jsonl gives generous lift-image data for one selected
  quotient witness per positive map, not a simultaneous Brent lift.

Default run.sh does not change the stored references.
