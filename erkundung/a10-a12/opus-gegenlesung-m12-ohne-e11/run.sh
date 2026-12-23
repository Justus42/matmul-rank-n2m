#!/bin/sh
# Nachlauf zu opus-gegenlesung-m12-ohne-e11.md.
# Aufruf: ./run.sh [eigen|a12|c12a|c12b|c12c|c12d|alle]   (Vorgabe: alle; zusammen
# etwa 28 Minuten, deshalb besser teilweise aufrufen)
# Braucht python3 (nur Standardbibliothek) und g++ (C++17). Jeder Teil ist ein
# Rechenblock unter 30 Minuten auf 4 Kernen (gemessene Zeiten in nachlauf.txt).
# Fremde Programme werden in ein Arbeitsverzeichnis kopiert und dort ausgefuehrt;
# im Repo wird nichts ueberschrieben. Verglichen wird mit den abgelegten Ausgaben.
set -u   # kein -e: jede Stufe laeuft, Fehler zeigen sich als ABWEICHUNG
HERE=$(cd "$(dirname "$0")" && pwd)
A=$(cd "$HERE/.." && pwd)                 # erkundung/a10-a12
ROOT=$(cd "$A/../.." && pwd)
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT INT TERM
TO="timeout 1700"
WAS=${1:-alle}

vergleich() { # $1 neu, $2 abgelegt, $3 Name
  if cmp -s "$1" "$2"; then echo "gleich: $3"; else echo "ABWEICHUNG: $3"; diff "$2" "$1" | head -20; fi
}
# Schattenbaum: $W/r spiegelt das Repo ueber Verweise; nur der laufende Ordner ist eine
# echte Kopie. So finden die Programme ihre relativen Pfade (../../verfahren usw.),
# schreiben aber nie ins Repo.
mkdir -p "$W/r/erkundung/a10-a12"
for x in "$ROOT"/* "$ROOT"/.[!.]*; do [ -e "$x" ] && [ "$(basename "$x")" != erkundung ] && ln -s "$x" "$W/r/"; done
for x in "$ROOT"/erkundung/*; do [ "$(basename "$x")" != a10-a12 ] && ln -s "$x" "$W/r/erkundung/"; done
for x in "$A"/*; do ln -s "$x" "$W/r/erkundung/a10-a12/"; done
kopie() { rm -rf "$W/r/erkundung/a10-a12/$1"; cp -r "$A/$1" "$W/r/erkundung/a10-a12/$1"; cd "$W/r/erkundung/a10-a12/$1"; }
ablage() { # $1 neu, $2 Name in diesem Ordner, $3 Name: beim ersten Lauf ablegen, sonst vergleichen
  if [ -f "$HERE/$2" ]; then vergleich "$1" "$HERE/$2" "$3"; else cp "$1" "$HERE/$2"; echo "abgelegt: $2 ($3)"; fi
}
uhr() { date +%s; }

eigen() {
  echo "### eigen"
  cd "$HERE"
  python3 -I profil12.py > "$W/profil12.txt"; ablage "$W/profil12.txt" profil12.txt profil12.py
  python3 -I scan.py "$ROOT" > "$W/scan.txt"; vergleich "$W/scan.txt" scan.txt scan.py
}

a12() {
  echo "### A12"
  t=$(uhr)
  kopie codex-astra-a11-a12-f2
  $TO python3 -I test.py > neu.log; vergleich neu.log "$A/codex-astra-a11-a12-f2/run.log" "Astra test.py (A11/A12)"
  echo "  Zeit $(( $(uhr) - t )) s"
  t=$(uhr)
  kopie opus-moonshot-a13-f2
  # Kein abgelegter Lauf fuer S = 16 im Repo: die Ausgabe wird hier abgelegt
  # (beim ersten Lauf geschrieben, danach verglichen).
  for f in "" "--full"; do
    n=rahmen16${f:+-full}.txt
    $TO python3 -I rahmen.py 16 $f > "$W/$n"
    ablage "$W/$n" "$n" "OA rahmen.py 16 $f"
  done
  echo "  Zeit $(( $(uhr) - t )) s"
}

c12a() {
  echo "### C12 Rahmen, Nr. 3, Nr. 4"
  t=$(uhr)
  kopie codex-astra-e11-c12-f2
  $TO python3 -B test.py > neu.log; vergleich neu.log "$A/codex-astra-e11-c12-f2/run.log" "Astra E11/C12 test.py (Paarliste)"
  kopie chatgpt-c12-f2-e11-hebel
  $TO python3 -B c12-e11-hebel-pruefer.py > neu.txt; vergleich neu.txt begleitchat-lauf.txt "Dot E11-Hebel Pruefer"
  kopie codex-astra-c12-rest3
  for n in search lift; do g++ -std=c++17 -O3 "$n.cpp" -o "$n"; $TO "./$n" > "neu-$n.txt"; vergleich "neu-$n.txt" "$n.txt" "Astra Rest 3 $n"; done
  kopie chatgpt-c12-singulaere-projektion
  g++ -std=c++17 -O3 search.cpp -o s3; $TO ./s3 > neu3.txt; vergleich neu3.txt search.txt "Dot singulaer search (j=0)"
  g++ -std=c++17 -O3 search4orb.cpp -o s4; $TO ./s4 full > neu4.txt 2>/dev/null; vergleich neu4.txt search4.txt "Dot singulaer search4orb"
  $TO python3 -B beweglich-exakt.py > neub.txt; vergleich neub.txt beweglich-ausgabe.txt "Dot beweglich-exakt"
  kopie opus-c12-j1-lauf
  g++ -std=c++17 -O3 search4orb-j1.cpp -o j1; $TO ./j1 full > neu.txt 2>/dev/null; vergleich neu.txt ausgabe-j1-voll.txt "Opus j1 (Summe >= 18)"
  g++ -std=c++17 -O3 search4orb-j1-nur18-19.cpp -o j1z; $TO ./j1z full > neuz.txt 2>/dev/null; vergleich neuz.txt ausgabe-j1-zusatz.txt "Opus j1 nur 18/19"
  echo "  Zeit $(( $(uhr) - t )) s"
}

c12b() {
  echo "### C12 Nr. 1, 5-8, Lemma B"
  t=$(uhr)
  kopie chatgpt-c12-restfaelle
  $TO python3 -B pruefer.py > neu.txt; vergleich neu.txt ausgabe.txt "Dot Restfaelle pruefer (Nr. 7 Rang 2)"
  kopie chatgpt-c12-l0-reste
  $TO python3 -B pruefer.py > neu.txt; vergleich neu.txt ausgabe.txt "Dot l0-Reste pruefer (Nr. 1)"
  kopie chatgpt-c12-nr1-luecke
  g++ -std=c++17 -O3 pruefer.cpp -o p; { $TO ./p; $TO python3 -B check_example.py; } > neu.txt; vergleich neu.txt ausgabe.txt "Dot Nr.-1-Luecke"
  kopie chatgpt-c12-nr1-drei-rahmen
  g++ -std=c++17 -O3 pruefer.cpp -o p; $TO ./p > neu.txt; vergleich neu.txt ausgabe.txt "Dot Nr. 1 drei Rahmen"
  kopie chatgpt-c12-nr1-rest
  python3 -B local.py > local.out
  g++ -std=c++17 -O3 projection.cpp -o projection; $TO ./projection > projection.out
  python3 -B bit.py projection.out > bit.out; python3 -B example.py >> bit.out
  g++ -std=c++17 -O3 h3.cpp -o h3; $TO ./h3 > h3.out
  if sha256sum -c --quiet SHA256SUMS; then echo "gleich: Dot Nr. 1 Rest (SHA256SUMS samt vier .out)"; else echo "ABWEICHUNG: Dot Nr. 1 Rest"; fi
  kopie chatgpt-c12-nr2-grad2
  { PYTHONPATH=. $TO python3 -B local.py; PYTHONPATH=. $TO python3 -B verify.py; } > neu.txt; vergleich neu.txt ausgabe.txt "Dot Nr. 2 Grad zwei"
  kopie antigravity-c12-nr7-nr8
  $TO python3 -B verify_nr8.py > n8.txt; vergleich n8.txt verify_nr8.txt "Helium Nr. 8"
  $TO python3 -B verify_nr7_r3.py > n7.txt; vergleich n7.txt verify_nr7_r3.txt "Helium Nr. 7 Rang 3"
  kopie opus-c12-nr7-a1
  for f in a1_formal a1_kegelschnitt iia_normalformen iia_projektion iia_projektion_allg iia_rahmen iia_rahmen_h0; do
    PYTHONPATH=. $TO python3 -B "$f.py" > "neu-$f.txt"; vergleich "neu-$f.txt" "$f.txt" "Opus Nr. 7 A1 $f"
  done
  kopie chatgpt-c12-nr7-iia3
  $TO python3 -B pruefer.py > neu.txt; vergleich neu.txt ausgabe.txt "Dot Nr. 7 IIa-3"
  kopie chatgpt-c12-lemma-b
  $TO python3 -B c12lemmab.py > neu.txt; vergleich neu.txt ausgabe-begleitchat.txt "Dot Lemma B"
  kopie antigravity-c12-reste
  $TO python3 -B c12_reste_check.py > neu.log; vergleich neu.log run.log "Helium C12-Reste"
  kopie opus-moonshot-c12
  $TO python3 -I lokal.py > neu.log; vergleich neu.log lokal.log "Opus Moonshot C12 lokal.py"
  echo "  Zeit $(( $(uhr) - t )) s"
}

c12c() {
  echo "### C12 Nr. 2 Lifts"
  t=$(uhr)
  kopie chatgpt-c12-gemeinsamer-lift
  g++ -O3 -std=c++17 projection.cpp -o projection; g++ -O3 -std=c++17 lift.cpp -o lift
  { $TO ./projection; $TO ./lift; } > neu.txt; vergleich neu.txt ausgabe.txt "Dot Nr. 2 gemeinsamer Lift (projection, lift)"
  kopie chatgpt-c12-atomreste
  g++ -O3 -std=c++17 trio.cpp -o trio; g++ -O3 -std=c++17 zwei.cpp -o zwei; g++ -O3 -std=c++17 tl_fast.cpp -o tl_fast
  $TO ./trio > neu-trio.txt; vergleich neu-trio.txt trio.txt "Dot Atomreste trio"
  $TO ./zwei > neu-zwei.txt; vergleich neu-zwei.txt zwei-moment.txt "Dot Atomreste zwei"
  $TO python3 -B grad2.py > neu-grad2.txt; vergleich neu-grad2.txt grad2.txt "Dot Atomreste grad2"
  rm -rf shards finish seed-index.txt; mkdir shards finish
  for i in 0 1 2 3 4 5; do $TO ./tl_fast $i 6 > "shards/$i.txt" & done; wait
  $TO python3 -B check-coverage.py > neu-coverage.txt; vergleich neu-coverage.txt coverage.txt "Dot Atomreste tl_fast, 126 Seeds neu gelaufen"
  # Die Seed-Zeilen sind innerhalb eines Prozesses kumuliert (completed, best slots, best
  # rank). Die abgelegten shards/ sind abgebrochene Laeufe "tl i 6" der langsameren Fassung
  # tl.cpp (ohne die Vorab-Verwerfung von tl_fast), die uebrigen Seeds liefen einzeln mit
  # tl_fast in finish/. Verglichen wird deshalb:
  # (a) abgelegter Shard = Anfangsstueck eines neuen Laufs "tl i 6" (Seed-Zeilen),
  # (b) Einzellauf "tl_fast N" = abgelegtes finish/N.txt, zeichengleich.
  g++ -O3 -std=c++17 tl.cpp -o tl
  mkdir -p tl-shards
  for i in 0 1 2 3 4 5; do $TO ./tl $i 6 > "tl-shards/$i.txt" & done; wait
  ok=1
  for i in 0 1 2 3 4 5; do
    grep '^seed ' "$A/chatgpt-c12-atomreste/shards/$i.txt" > alt-s.txt
    grep '^seed ' "tl-shards/$i.txt" | head -n "$(wc -l < alt-s.txt)" > neu-s.txt
    cmp -s alt-s.txt neu-s.txt || { ok=0; echo "  Shard $i weicht ab"; }
  done
  [ $ok = 1 ] && echo "gleich: Dot Atomreste, abgelegte shards/ sind Anfangsstuecke neuer Laeufe tl.cpp i 6"
  grep -h 'FULL RANK' tl-shards/*.txt | head -1
  echo "  tl.cpp, alle 126 Seeds: hoechster best slots / Rang am Shard-Ende: $(for i in 0 1 2 3 4 5; do grep '^seed' tl-shards/$i.txt | tail -1 | awk '{print $9"/"$14}'; done | tr '\n' ' ')"
  ok=1; n=0
  for f in "$A"/chatgpt-c12-atomreste/finish/*.txt; do
    N=$(basename "$f" .txt); n=$((n+1))
    $TO ./tl_fast "$N" > "einzel-$N.txt"
    cmp -s "einzel-$N.txt" "$f" || { ok=0; echo "  finish/$N weicht ab"; }
  done
  [ $ok = 1 ] && echo "gleich: Dot Atomreste, $n Einzellaeufe = finish/"
  echo "  Zeit $(( $(uhr) - t )) s"
}

c12d() {
  echo "### C12 Nr. 2 Lifts, unabhaengiger Nachbau (opus-nachbau-c12-lifts, --full)"
  t=$(uhr)
  kopie opus-nachbau-c12-lifts
  bash run.sh --full > neu-lauf.txt 2>&1
  tail -n 4 neu-lauf.txt
  if tail -n 1 neu-lauf.txt | grep -q 'comparison OK'; then echo "gleich: Nachbau --full gegen ref/ (compare.py)"; else echo "PRUEFEN: Nachbau, letzte Zeile oben"; fi
  echo "  Zeit $(( $(uhr) - t )) s"
}

case "$WAS" in
  eigen) eigen ;;
  a12) a12 ;;
  c12a) c12a ;;
  c12b) c12b ;;
  c12c) c12c ;;
  c12d) c12d ;;
  alle) eigen; a12; c12a; c12b; c12c; c12d ;;
  *) echo "unbekannt: $WAS"; exit 2 ;;
esac
