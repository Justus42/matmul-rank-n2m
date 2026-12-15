Außerhalb der Stufen, ungeprüft, kein Status.

# Programme zu `erkundung/steigung-fuenf/claudecode-hesse-superatom.md`

Gelaufen mit Python 3.13.18 (nur Standardbibliothek; `ledger_check.py` ruft `kernel_ledger.py` auf und braucht dafür numpy) und gcc 13.3. Alle Rechnungen sind exakt über GF(4), GF(7), GF(13) oder GF(2³¹ − 1). Es sind Rechnungen an Beispielen und Aufzählungen in endlichen Suchräumen, keine Beweise.

| Datei | Zweck |
|---|---|
| `hesse_lib.py` | Körper, Hesse-Konfiguration (9 Wendepunkte, 12 Geraden, 12 Ecken), Kerne im Sinn von `pappus/claude/fable-kernsatz.md`, exakte Auswertung (lädt `pappus/begleitchat-kernsatz-gegenprobe.py`), Lage der bekannten Kerne S+S, F27, F40, F108 auf Hesse, Export der Geometrie für `hsearch` |
| `hsearch.c` | Suche über Kerne auf der Konfiguration: Zufallssuche (simulated annealing, wahlweise mit zyklischer Symmetrie) und vollständige Nachbarschaften eines gegebenen Kerns (`nbhd=1`, `2`, `3`) |
| `verify.py` | rechnet Zeilen von `hsearch` exakt nach, baut bei x = 0 das Verfahren nach Satz A, prüft alle Einheitspaare und schreibt auf Wunsch JSON |
| `stars.py` | Sternbilanz eines Kerns und die Identität x = Σ(2ρ_s − ψ_s) + dim Sol_vec − 3·dim Sol_sc |
| `local.py` | Atom-Aufzählung nach Satz W auf Hesse (`atoms`) und der Vierfachstern (`star`) |
| `symmetry.py` | Hessesche Gruppe der Ordnung 216 als Permutationen, Symmetrien der bekannten Kerne, Export einer Symmetrie für `hsearch` |
| `variants.py` | ordnet die Funde der Nachbarschaftsläufe ein und rechnet sie exakt nach |
| `ledger_check.py` | bekannte Kerne auf Hesse über GF(2³¹ − 1), Verfahren nach Satz A, Lauf von `erkundung/grundfragen-programme/kernel_ledger.py` |

## Aufrufe, wie für den Bericht gelaufen

Aus diesem Verzeichnis. `$S` ist ein beliebiges Arbeitsverzeichnis außerhalb des Repos.

```
gcc -O2 -Wall -o hsearch hsearch.c -lm
for q in 4 7 13; do python3 hesse_lib.py $q $S/hesse$q.txt; done        # bekannte Kerne auf Hesse, Geometrie-Export
for q in 4 7 13; do python3 stars.py --net $q; done                     # Sternbilanz
for q in 4 7 13; do python3 local.py $q atoms; python3 local.py $q star; done
python3 symmetry.py 7 group; for k in SS F27 F40; do python3 symmetry.py 7 kernel $k; done
python3 ledger_check.py $S/ledger
```

Startkerne für `hsearch` (eine Zeile je Term: Gerade, drei Punktnummern, Gewicht):

```
python3 -c "
import sys; from hesse_lib import *
q=int(sys.argv[1]); F=Field(q); G=hesse(F)
for li,tri,a in net_kernel(F,G,sys.argv[2]): print(li,*tri,*a)" 4 SS > $S/init-SS-4.txt      # ebenso 7 SS, 13 SS, 4 F27, 7 F27, 4 F40
```

Vollständige Nachbarschaften (Bericht §5.2):

```
for q in 4 7 13; do for nb in 1 2; do ./hsearch $S/hesse$q.txt 2 14 1 0 0 0 init=$S/init-SS-$q.txt nbhd=$nb > $S/B-SS-$q-nb$nb.txt; done; done
./hsearch $S/hesse4.txt 4 27 2 0 0 0 init=$S/init-F27-4.txt nbhd=1 > $S/B-F27-4-nb1.txt
for p in 0 1 2 3; do ./hsearch $S/hesse4.txt 4 27 2 0 0 0 init=$S/init-F27-4.txt nbhd=2 part=$p/4 > $S/B-F27-4-nb2-p$p.txt; done
for p in 0 1 2 3; do ./hsearch $S/hesse4.txt 2 14 1 0 0 0 init=$S/init-SS-4.txt nbhd=3 part=$p/4 > $S/C-SS-4-nb3-p$p.txt; done
for p in 0 1 2 3; do ./hsearch $S/hesse7.txt 4 27 2 0 0 0 init=$S/init-F27-7.txt nbhd=1 part=$p/4 > $S/D-F27-7-nb1-p$p.txt; done
python3 variants.py --build $S/B-SS-4-nb1.txt $S/B-SS-7-nb1.txt $S/B-SS-13-nb1.txt
python3 variants.py $S/B-F27-4-nb1.txt $S/C-SS-4-nb3-p?.txt $S/D-F27-7-nb1-p?.txt
```

Zufallssuche (Bericht §5.1), Beispiele:

```
./hsearch $S/hesse4.txt 2 14 1 11 40 150000 energy=1 t0=0.8 t1=0.1 quiet=1
python3 symmetry.py 4 kernel-export SS $S/sym-SS-4.txt
./hsearch $S/hesse4.txt 2 14 1 21 30 100000 energy=2 t0=0.8 t1=0.1 quiet=1 sym=$S/sym-SS-4.txt
./hsearch $S/hesse4.txt 2 14 1 201 40 50000 energy=2 t0=0.1 t1=0.05 init=$S/init-SS-4.txt kick=1 quiet=1 maxfound=1000
```

Zeilen mit `FOUND` aus der Zufallssuche gelten erst nach `python3 verify.py DATEI`. Die übersetzte Datei `hsearch` gehört nicht ins Repo.
