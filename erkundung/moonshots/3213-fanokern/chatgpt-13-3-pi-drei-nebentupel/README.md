# Prüfpaket Ein-Paket-Nebentupel

`PYTHONSAFEPATH=1 ./run.sh` (Python 3, Bash, C++17-Compiler g++). Der Prüflauf liest nur das beigefügte input.jsonl, schreibt in einen temporären Ordner und vergleicht neun Referenzausgaben. `PYTHONSAFEPATH=1 ./verify_witness.sh` ist ein zusätzlicher, schneller Direktcheck der expliziten lokalen Maskenzeugen anhand der vollständigen kleinen lokalen Tensor-Spanne.

Die Modelle in ref/pencilout/contract-u.jsonl sind die Kandidaten vor der letzten gemeinsamen Bildprüfung (40 bzw. 20 Zeilen). Die Endregister ref/final/final-u.jsonl verweisen auf **nullbasierte** Modellzeilennummern. Bei u=0 werden nur 24 Modellnummern noch verwendet, bei u=1 alle 20. 
In jedem final-u-Eintrag hat eine Breitensignatur die Form [inaktive Breiten, β, w, Liste der Farbzuordnungen und Modellnummern]. Jede Zuordnung hat Form [c₀,c₁,c₂,Modellnummer]. 
Ein Eintrag in pencilout/contract-u hat die Felder
0 β, 1 w, 2 grobes Modell [P,Q_c,e_c,(n₁,n₂,t)_c,grobe Kapazität,grobe Quer-Ränge], 3 tatsächliche/relaxierte lokale Masken, 4 Schlüsselkapazität, 5 Quer-Ränge, 6 explizite lokale Rollen-Zeugen, 7 untere Kernpreise, 8 skalarer Keilraum N, 9/10 Binär-/Nichtnullzweig vor den späteren Tests, 11/12 dieselben nach den späteren Tests, 13 Kapazität im Kontraktionsmodell, 14 die Relations-Zeugen, 15 Auswertungsträger.
Bei den überlebenden Modellen ist β=w, und jede nicht-direkte lokale Maske besitzt einen expliziten Rollen-Zeugen. Bei einer direkten Farbe ist null an dieser Stelle kein fehlender Test: die Maske ist bereits durch den vollen Labelquotient exakt bestimmt.

ref/final/jointbudget.txt: witness-Zeilen für u=0 geben Fallnummer in ref/jointinput.txt, Modellnummer, die drei oberen Inaktivbudgets und die Bildwerte der drei A-Koordinatenabbildungen (jeweils bei 1,2,4). Eine case-Zeile enthält die erreichten Budgettripel je Modell. Damit ist der überlebende großzügige gemeinsame Bildtest konkret reproduzierbar. Diese Zeugen sind keine Realisierungen aller drei lokalen B_c im selben X.

Die strukturellen Eingänge und die Grenzfälle stehen im beigefügten Bericht. Das ZIP enthält keine Repo-Änderung und keinen binären 64er.
