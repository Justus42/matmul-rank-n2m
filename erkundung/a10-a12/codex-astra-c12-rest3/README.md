# Exact binary search for C₁₂, case 3

Run `./run.sh` here on Linux with Bash, GNU timeout and g++ (C++17).
It compiles in a temporary directory, overwrites search.txt and lift.txt and
stops on errors. Keep assertions enabled. No solver or external data files
are needed. See [the report](../codex-astra-c12-rest3.md) for the proof
connecting the two executables.

* search.cpp enumerates matrix spaces, projected defect coefficients and
  signature planes. Each space line gives the running index, image dimension,
  point capacity, required augmented rank and a basis in column-major bits.
  Survivor lines give h, e, the three coefficient matrices, the signature
  basis and the required rank. Assertions check that each survivor is
  covered by the normal form used in lift.cpp.
* lift.cpp enumerates the seven required terms, their path representations
  and all extensions of the resulting colored subspaces. Prefix counts
  include depth zero. The size histogram is taken before extension.
  Slot counts include every allowed frame with every allowed right pair.
  Counts are traversal counts with multiplicity. A second implementation
  using raw tensors checks the slot count at every leaf.

Both files use low bits first. A nonzero exit, timeout or incomplete log
is inconclusive. The committed logs are the full standard output of a
successful run.
