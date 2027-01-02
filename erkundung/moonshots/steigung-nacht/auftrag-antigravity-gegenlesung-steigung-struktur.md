Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity: Gegenlesung der Strukturaussagen aus Dots Nacht zur binären Steigung

Auftragsnummer: `antigravity-gegenlesung-steigung-struktur`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Keine Subagenten, keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.

## Gegenstand

Dot (ChatGPT) hat in einer Nacht 15 Berichte zur Steigung von ⟨3,2,m⟩ über F₂ geschrieben, dazu einen Methodenpilot und eine Bilanz. Alles liegt unter `erkundung/moonshots/steigung-nacht/`, jeweils mit Prüferordner. Der Begleitchat hat alle Prüfer nachlaufen lassen, die Ausgaben stimmen (`begleitchat-lauf-steigung-nacht.txt`, `-zwei.txt`). Gegengelesen ist nichts davon. Die Übersicht steht in `chatgpt-steigung-nachtbilanz.md` §5.

Dieser Auftrag gilt den Strukturaussagen, die ohne die Zahlenkette bestehen:

1. **VIII** `chatgpt-steigung-hilbert-modul.md`: Satz SQ (Quadrate wirken durch null), die Hilbertfunktion (m, m + κ, n), die Injektionen (N) und der Restpreis (R).
2. **IX** `chatgpt-steigung-fano-farbalgebra.md`: Satz FA (sechs kommutierende Idempotente, 42 Moden) und Korollar D0 (kein straffes Verfahren mit k > 0 und D_R = 0); Satz T3.
3. **X** `chatgpt-steigung-gale-frobenius.md`: Hilbertformel (HG), Syzygienpreis (GP), Schranke (Pstraff) m ≥ 10k + 2e + 2l + s + g₂.
4. **XI** `chatgpt-steigung-fano-fluss.md`: Spur-null-Fluss, Direktheit (B), Farbpreis (FP) 36λ₀ ≤ 5L₀ᶜ, Zeile (NEU) 41m ≥ 414k + ….
5. **XIV** `chatgpt-steigung-projektor-zweifarben.md` §§2–4 und **XV** `chatgpt-steigung-farbnullraum.md` §§1–2: Zweifarbenpreis (S2), Lokalisierung (NL), reduziertes Pencil (PZ), Formel (PC) und Direktheit (PD).
6. **Methodenpilot** `chatgpt-methodenpilot-palettenstabilitaet.md` §§2–4: Körpertransport KT, Stabilität ST, Teilalgorithmus TA, Dualität DH.

Die Berichte I–VII und XII–XIII zieh nur heran, wo einer der Punkte 1–6 sie als Eingang braucht. Die Zahlenkette (I, III, VII) ist nicht Gegenstand.

## Ziel

Trägt jeder hergeleitete Schritt, und zählen die Prüfprogramme das, was die Prosa sagt? Achte besonders auf:
- stillschweigende Voraussetzungen (Straffheit, unabhängige Produkte, Minimalität, generische gegen spezielle F₄-Werte);
- Schritte, die in Charakteristik 2 anders laufen, als die Prosa nahelegt.

Sag am Ende, welche dieser Aussagen der straffen Seite des Sechzehner-Satzes nützen (`erkundung/moonshots/claude/opus-sechzehner-*.md`, `erkundung/weg-siebzig.md`).

## Form

Bericht `erkundung/moonshots/steigung-nacht/antigravity-gegenlesung-steigung-struktur.md`, gegebenenfalls mit eigenen Programmen in einem gleichnamigen Ordner (`run.sh`, `SHA256SUMS`). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“

- **Teil 1, Urteil zuerst und vollständig:** je Punkt 1–6 und je benanntem Satz „trägt“, „trägt mit Präzisierung“ oder „trägt nicht“, mit Begründung.
- **Teil 2, Was sich ergibt:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise.

Keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben. Schreibe deine Ergebnisdatei selbst ins Repo, eigener Zweig, eigener Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
