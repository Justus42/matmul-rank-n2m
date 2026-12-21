#!/bin/bash
# Reproduces the runs of opus56-moonshot-64er-suche (gcc, Python 3 standard library only).
# Each step names the outputs it writes.  Total running time of the full script: several hours;
# the time-limited steps are marked.
set -e
cd "$(dirname "$0")"
FG=../../../steigung-fuenf/pappus/f2-flipgraph/fg.c        # flip graph of the repo (own project code)
P=../../../steigung-fuenf/pappus                            # binary 79er, 84er, 89er
gcc -O2 -march=native -o hyp hyp.c
gcc -O2 -march=native -o twistc twistc.c
gcc -O2 -march=native -o twist2c twist2c.c
gcc -O2 -march=native -o ls ls.c
gcc -O2 -march=native -o fg $FG
gcc -O2 -march=native -o fgdump fgdump.c

# label permutations of the 1008 twists (GL(3,2) x GL(2,2)) on the 63 nonzero A
python3 -c "import twist; open('perm.txt','w').write('\\n'.join(' '.join(map(str,p[1:])) for p in twist.PERM)+'\\n')"

# 1. correctness of the hyperplane criterion: hyp against the direct span computation (brute.py)
sh crosscheck.sh | tee crosscheck.log
#    Brent check of the positive controls and of the extracted shorter schemes
for f in hk3 hk4 hk5 hk445 hk355 hk3334 pcsum31 pc2sum31; do
  python3 -c "import io64; m,t=io64.load_txt('$f.txt'); print('$f', m, len(t), 'brent errors', io64.brent_errors(m,t))"
done | tee brent.log
#    positive controls: pcsum (32 terms) contains a 31er, pc2sum (33 terms) contains a 31er in codim 2
./hyp 6 pcsum.txt | tail -1
python3 extract.py 6 pcsum.txt 8192 pcsum31.txt
./hyp 6 pc2sum.txt codim2 128 | tail -1
python3 extract.py 6 pc2sum.txt 128,1088 pc2sum31.txt

# 2. library of optimal spans of widths 3..8 from the flip graph (time-limited walks, lib.sh)
for k in 3 4 5 6 7 8; do python3 fgconv.py std $k lib/std$k.fg; done
bash lib.sh
python3 libinv.py                       # lib/k*_s*.txt, lib/classes.json

# 3. flip-graph arrivals at length 65 from hk445 stay in one span (fgdump, spantest)
python3 fgconv.py to_fg hk445.txt hk445.fg
FGDUMP=hk445.arrivals timeout 15 ./fgdump 13 hk445.fg /dev/null 65 1 15 100000 3 || true
python3 spantest.py hk445.arrivals spantest.tsv

# 4. twisted block sums of width 13 (codimension 1, all twists, all functionals)
python3 twistall.py                     # tw/all.tsv, tw/all.log
python3 cutblocks.py 10 | tee cb.log    # cb/*.txt, cb/classes.json
python3 twistall.py cb                  # tw/all_cb.tsv, tw/all_cb.log

# 5. coordinate cuts of the binary 79er, 84er, 89er to width 13
python3 cut.py $P/3x2x16-r79-gf2.json 66 cut79.tsv
python3 cut.py $P/3x2x17-r84-gf2.json 68 cut84.tsv | tee cut84.log
python3 cut.py $P/3x2x18-r89-gf2.json 69 cut89.tsv | tee cut89.log

# 6. colour hulls (theta)
for f in hk445.txt hk3334.txt $P/3x2x16-r79-gf2.json $P/3x2x17-r84-gf2.json $P/3x2x18-r89-gf2.json; do
  python3 hull.py $f
done | tee hull.log

# 7. theta = 2: (5k+1)-blocks, stage-1 count (stopped, see report) and the random probe
PLUSONLY=1 python3 twist2all.py         # tw2/plus.json, tw2/*_p*.txt
for b in tw2/k3_s1_p0_1_3 lib/k3_s1 lib/k4_s1; do ./hyp $(head -1 $b.txt | grep -o 'm=[0-9]*' | cut -d= -f2) $b.txt dump 64 > $b.dump; done
ZERO=1 HITS=tw2/s1.hits ./twistc perm.txt 7 tw2/k3_s1_p0_1_3.dump lib/k3_s1.dump lib/k3_s1.dump lib/k4_s1.dump | tail -1
timeout 1500 python3 theta2sample.py tw2/s1.hits 60 1 tw2/sample1.tsv tw2/k3_s1_p0_1_3.txt lib/k3_s1.txt lib/k3_s1.txt lib/k4_s1.txt || true
