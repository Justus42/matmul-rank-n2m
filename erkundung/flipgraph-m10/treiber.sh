#!/bin/bash
# Außerhalb der Stufen, ungeprüft, kein Status. Blöcke 2 bis 6 nacheinander; Abbruch bei Treffer.
cd "$(dirname "$0")"
A13=(m13-gf2-hk4+hk4+hk5 m13-gf2-hk3+hk5+hk5 m13-gf2-hk3+hk3+hk3+hk4 m13-gf2-hk5+hk5+hk3 m13-gf2-hk4+hk4+hk5)
A14=(m14-gf2-hk5+hk5+hk4 m14-gf2-hk4+hk3+hk3+hk4 m14-gf2-hk3+hk3+hk3+hk5 m14-gf2-hk5+hk5+hk4 m14-gf2-hk4+hk3+hk3+hk4)
A15=(m15-gf2-hk3+hk3+hk3+hk3+hk3 m15-gf2-hk4+hk4+hk4+hk3 m15-gf2-hk5+hk5+hk5 m15-gf2-hk3+hk3+hk3+hk3+hk3 m15-gf2-hk4+hk4+hk4+hk3)
X=(m15-gf2-hk4+hk4+hk4+hk3:74 m14-gf2-hk4+hk3+hk3+hk4:69 m13-gf2-hk3+hk5+hk5:64 m15-gf2-hk5+hk5+hk5:74 m14-gf2-hk5+hk5+hk4:69)
for i in 0 1 2 3 4; do b=$((i+2))
  IFS=: read -r xs xt <<< "${X[$i]}"
  ./lauf_f2.sh b$b 1740 ${A13[$i]}:$((b*100+1)):64 ${A14[$i]}:$((b*100+2)):69 ${A15[$i]}:$((b*100+3)):74 $xs:$((b*100+4)):$xt
  ls treffer-roh/*-r64.txt treffer-roh/*-r69.txt treffer-roh/*-r74.txt 2>/dev/null && { echo TREFFER; break; }
done
echo FERTIG
