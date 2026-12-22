#!/bin/sh
# Compare hyp's criterion with the direct span computation of brute.py on all phi
# for HK3 plus 6 random terms (several seeds).
set -e
for s in 1 2 3 4 5 6; do
python3 -c "
import io64,random
m,t=io64.load_txt('hk3.txt'); r=random.Random($s)
t=t+[(r.randrange(1,64),r.randrange(1,64),0) for _ in range(6)]
io64.write_txt('cc.txt',m,t,'cross check')"
./hyp 3 cc.txt 2>cc.err | grep HIT | sed 's/HIT phi=//;s/ act=.*//' | sort -n > cc.hyp || true
k=$(grep -o 'dimV=[0-9]*' cc.err | cut -d= -f2)
python3 brute.py 3 cc.txt $(seq 1 $(( (1<<k) - 1 ))) | grep hit | cut -d' ' -f1 | sort -n > cc.brute
echo "seed $s $(grep relations cc.err) hyp=$(wc -l < cc.hyp) brute=$(wc -l < cc.brute) $(cmp -s cc.hyp cc.brute && echo SAME || echo DIFF)"
done
rm -f cc.txt cc.err cc.hyp cc.brute
