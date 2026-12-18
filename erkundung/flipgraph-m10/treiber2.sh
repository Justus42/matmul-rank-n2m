#!/bin/bash
# Außerhalb der Stufen, ungeprüft, kein Status. Zwei weitere Blöcke (b3, b4) nacheinander; Abbruch bei Treffer.
cd "$(dirname "$0")"
./lauf_f2.sh b3 1740 m13-gf2-hk3+hk5+hk5:301:64 m14-gf2-hk4+hk3+hk3+hk4:302:69 m15-gf2-hk4+hk4+hk4+hk3:303:74 m14-gf2-hk5+hk5+hk4:304:69
ls treffer-roh/*-r64.txt treffer-roh/*-r69.txt treffer-roh/*-r74.txt 2>/dev/null && { echo TREFFER; exit; }
./lauf_f2.sh b4 1740 m13-gf2-hk3+hk3+hk3+hk4:401:64 m14-gf2-hk3+hk3+hk3+hk5:402:69 m15-gf2-hk5+hk5+hk5:403:74 m15-gf2-hk3+hk3+hk3+hk3+hk3:404:74
ls treffer-roh/*-r64.txt treffer-roh/*-r69.txt treffer-roh/*-r74.txt 2>/dev/null && echo TREFFER
echo FERTIG
