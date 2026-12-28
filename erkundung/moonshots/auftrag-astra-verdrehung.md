Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra, Reasoning medium): Verdrehte Transporter bei kleiner Hülle – (V-h) für die sechs Profile

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `astra-verdrehung`. Lies `CLAUDE.md` und `versuche/`, vor allem `V-VH-ersparnis-eins.md` und deinen eigenen `V-ASZ-astra-sechzehner-zwei.md`. Jeder Rechenblock dauert höchstens 30 Minuten.

## Warum dieser Auftrag

Opus schätzt in `erkundung/lean-machbarkeit/opus-lean-sechzehner.md` §4: Der größte Einzelhebel für Lean bei 60 bis 75 ist **(V-h) vollständig**, also h* ≥ 2 in der Klasse k = 1, g = 0, θ ≥ 1, m ≤ 15. Netto spart das etwa 45 bis 85 Sitzungen. Damit fielen die sechs Profile E₁₁, C₁₂, 14.7, 14.8, 15.9 und 15.10 auf einmal, nach R6 in `erkundung/moonshots/claude/opus-vh-ersparnis-eins.md`. Für 75 hieße das: Das gesamte Dickicht aus R3h-, Qm- und Qp-Zeilen bei 15.9/15.10 entfiele, an dem gerade Fall für Fall gearbeitet wird.

Die andere Hälfte, die x.3-Profile mit h* ≥ 2, bearbeitet Dot mit einem einheitlichen Satz (`erkundung/char2-allgemein/chatgpt-f2-x-drei-satz.md`). Hier geht es nur um die Seite h* ≤ 1.

## Stand

- **OV** (`opus-vh-ersparnis-eins.md`): R1–R6. Bei λ = τ = 0 und e_tot ≤ 2l + σ₃ folgt h* ≥ 2. Hängestellen: H-τ (verdrehte Transporter), H-λ, H-e.
- **Dein zweiter Anlauf** (`erkundung/moonshots/astra-sechzehner-zwei.md`), gegengelesen in `erkundung/moonshots/opus-gegenlesung-sechzehner-zwei.md`, alle Punkte tragen:
  - Dein Zeuge (m = 176, k = 1, g = 0, θ = 8) widerlegt V1 und V2 allgemein. Er hat aber h* = 60.
  - §5: 6n₀ > 2m − k ⇒ u ≥ 2, a + g ≥ 3.
  - §6: Bei k = 1, g = 0, h* ≤ 1 gilt b ≤ a + h* − 1. Unverdreht folgt V1, a ≥ 3 und u ≥ 2; a ≤ 2 erzwingt Verdrehung.
- **Opus' Teil 2** dort sagt: Der eigentliche Knoten ist die **Verdrehung n − n₀ bei h* ≤ 1**. V2 kann man umgehen; §6 braucht es nicht. Dazu der Vorschlag, die Breitenprojektion aus §5 mehrfach anzuwenden. Bei h* = 0 gibt es drei unabhängige ξ, und man kann gegen R(⟨3,2,2⟩) = 11 und R(⟨3,2,3⟩) = 15 vergleichen.

## Frage

**Lassen k = 1, g = 0 und h* ≤ 1 verdrehte Transporter zu?** Ziel ist ein Satz der Form „n − n₀ ≥ 1 ⇒ h* ≥ 2“ oder eine Schranke h* ≥ c·(n − n₀). Mit §6 und der Breitenprojektion soll daraus h* ≥ 2 in der ganzen Klasse folgen, also (V-h) für die sechs Profile. Die Hängestellen H-e (e_tot) und a ≥ 2 aus Opus' Teil 2 gehören dazu.

Teilergebnisse zählen. Ebenso wertvoll ist ein **kleines Gegenbeispiel**: ein binäres Verfahren mit k = 1, g = 0, h* ≤ 1 und n > n₀, bei möglichst kleinem m. Dein Vorteil als Coding-Agent ist ausdrücklich erwünscht, etwa um Verfahren mit h* ≤ 1 durch Spaltungen, Summen und Abwandlungen des 79ers zu bauen und auf Verdrehung zu prüfen. Ein Gegenbeispiel bei m ≤ 15 wäre ein starkes Signal; eines bei größerem m zeigt, welche Bedingung kleines m tragen muss.

## Rahmen

- **Den Weg wählst du selbst.** Unwahrscheinliche Wege sind ausdrücklich erwünscht.
- **Eingänge:** wie in deinen ersten beiden Aufträgen, dazu die gegengelesenen Werkzeuge dort. R₂ bei 10 bis 15 und die Fallanalysen dahinter sind **kein** Eingang. Ein Schluss darf nur über (IH_m) an kleinem m hängen. Kennzeichne, was an nicht gegengelesenen Berichten hängt.
- **Abbruch:** Kommst du nicht weiter, benenne die genaue Hängestelle und lege die gescheiterten Ansätze unter `versuche/` ab.
- **Lean:** Nenne am Ende kurz, welche Teile in Lean einfach wären und welche schwer.

## Lieferung

- `erkundung/moonshots/astra-verdrehung.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang eine Tafel der Ergebnisse. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Falls gerechnet wird: `erkundung/moonshots/astra-verdrehung/` mit POSIX-`run.sh`. Bedingungen:
  - Rückgabecode 0, höchstens 30 Minuten auf zwei Kernen;
  - mindestens eine absichtlich verfälschte Gegenprobe;
  - der Prüfer vergleicht seine Ausgabe selbst mit der Referenz und endet sonst mit einem Fehler.
- Eigener Zweig, Pull Request an `main`. Der Titel beginnt mit `astra-verdrehung` und enthält keine Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben. Keine Fremdmodelle.
