Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung von Satz K und Satz D in allgemeiner Form

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-gegenlesung-satz-k-d`. Lies `CLAUDE.md`, vor allem die Regeln 3, 5, 6, 9, 11 und 15. Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Opus hat in `erkundung/moonshots/claude/opus-satz-k-d-allgemein.md` zwei Sätze für ⟨3,2,m⟩ über F₂ ohne die Zahlen eines bestimmten m neu hergeleitet:
- **Satz K (Ebenensatz)**, Teile A, B und C sowie die Folgerung K.4 zur Binarität bei θ = 1;
- **Satz D (Relationscode)**, mit Dimensionsschranke, Griesmer-Folgerung und dem allgemeinen reinen Relationspreis.

Beide sollen künftig mehrere Profile und mehrere m zugleich tragen, auch in Lean. Die Programme unter `opus-satz-k-d-allgemein/` hat der Begleitchat nachlaufen lassen, mit gleichen Ergebnissen. Gegengelesen ist nichts davon. Die Vorgängerfassungen stammen von Dot: `erkundung/char2-allgemein/chatgpt-14-3-h4.md` §§4–6 und `chatgpt-14-3-h5.md` §§2–3. Ihre Gegenlesung bei θ = 1 läuft getrennt bei Opus und ist nicht dein Gegenstand.

## Teil 1: Urteil (zuerst und vollständig)

Prüfe:
- **(a) Satz K, Teil A** (§2.3): Ist die Fallunterscheidung über alle Rang-eins-Formen vollständig? Trägt der Schluss tatsächlich ohne die Basiszusammensetzung aus GL-H4 Q2?
- **(b) Teile B, C und Folgerung K.4** (§§2.2, 2.5): Folgt die Teilbarkeit durch drei? Gilt die Grenze bei m = 15 (h = 5 genau bei K₂ = 0) so, wie §2.5 und §4.3 sie beschreiben?
- **(c) Satz D** (§3.3): Reicht (K4) allein für nichtnullige Rechte (Schritt 0)? Ist der Formaltest über die 117 GL₃(F₂)-Klassen bis Gewicht acht vollständig?
- **(d) Dimensionsschranke und reiner Relationspreis** (§§3.4–3.7): Stimmt Δ = β + ρ − dim(W₀ + W₁ + W₂)? Trägt das Gegenbeispiel bei dim K₂ = 3 (sechs Stellen)?
- **(e) Kodierung:** Stimmen `fano_tafel.py` und `satz_k_proben.py` mit den hergeleiteten Bedingungen überein? Eine Stichprobe genügt; nenne, welche du geprüft hast.

Urteil je Satz und je Teil: trägt, trägt mit Präzisierung, oder Lücke (genaue Stelle, wenn möglich ein Gegenbeispiel).

## Teil 2: Was sich ergibt

Höchstens drei vermutete Punkte: neue Ideen, übersehene Werkzeuge, nächste Fragen. Zum Beispiel: Welcher Zusatz würde Folgerung K.4 bei m = 15 tragen lassen? Keine ausgeführten Beweise.

## Lieferung

- Ein Bericht `erkundung/moonshots/claude/antigravity-gegenlesung-satz-k-d.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen.
- Schreibe die Datei selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Ziffern, Zahlwörter oder Urteile.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
