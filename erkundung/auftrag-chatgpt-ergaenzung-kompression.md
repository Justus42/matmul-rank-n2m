Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Kompression mit Zusammenlegen und gemeinsame biorthogonale Ergänzung

Ergebnis als neue Datei `chatgpt-ergaenzung-kompression.md` und eine JSON-Datei (siehe Teil A); Justus legt beide unter `erkundung/` ab. Am besten im selben Chat, in dem du das Repo nach ungenutztem Potential durchsucht hast. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Du hast im Chat gemeldet: Im Verfahren `verfahren/3x2x8-r40-hk71.json` löscht eine Spaltenrestriktion auf sieben Spalten vier Terme. Drei weitere Terme mit derselben Linearform im ersten Faktor lassen sich durch zwei ersetzen. Ergebnis: 40 → 35, alle 1 764 Koeffizientenidentitäten nachgerechnet. Beim 25er-Verfahren gelang es nicht.
- Der Kompressionsbericht (`erkundung/chatgpt-kompression.md`) zählt nur gelöschte Terme. Sein Kriterium (C) gibt für m = 8, k = 1 höchstens vier. Dein Zusammenlegen geht darüber hinaus.
- Die Lesenotiz zum Spaltenlemma (`erkundung/spaltenlemma/pruefung-chatgpt-spaltenlemma.md`) hatte genau diesen zweiten Schritt als ungetestet festgehalten.

**übernommen (Quelle)** — Ergänzungstest der Blockroute (`erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` §4.7, §5): Beim Kern `m=4 F_5 alle-rkB2` (Δ_A = 1) haben beide Seiten den vollen Spann, 13 von 13 Spalten und Dualzeilen, und die Spur stimmt. Trotzdem sind 82 von 156 Kreuzblöcken der gewählten Basen nicht null. Der lineare Test fordert keine paarweise Orthogonalität.

## Ziel

**Teil A, Kompression mit Zusammenlegen:**
1. Liefere den 35-Term-Zeugen als JSON im Format von `verfahren/` (Felder wie in `verfahren/README.md`), mit einem Prüfskript für alle Brent-Identitäten über ℤ. Gib die Spaltenrestriktion, die vier gelöschten Terme und die drei zusammengelegten Terme an.
2. **Gewinn verallgemeinern:** Gewinn einer Restriktion = gelöschte Terme + Σ über Gruppen (|G| − Rang des eingeschränkten Gruppenanteils). Eine Gruppe sind die Terme mit gemeinsamem Faktor in einem der drei Slots (oder mit kleinem gemeinsamen Spann). Formuliere diesen Gewinn exakt und körperunabhängig, als Erweiterung von Kriterium (C).
3. **Vollständige Suche:** Rechne für die vier HK-Dateien (m = 5 bis 8) und k = 1, 2 den besten Gesamtgewinn aus, nicht nur einen Zeugen. Tabelle: m, k, bester Gewinn, Gewinn − 5k. Gelingt Rate 5 bei m = 5, 6, 7? Warum nicht bei m = 5?
4. **Einordnung:** Was bedeutet das für den Zielsatz P(c) aus `chatgpt-kompression.md` §6? Wird P(c) mit Zusammenlegen erreichbarer, oder verschiebt sich das Hindernis nur?

**Teil B, gemeinsame biorthogonale Ergänzung:**
5. Für **denselben Kern** `m=4 F_5 alle-rkB2` (und, falls die Rechnung trägt, `m=4 F_10007 alle-rkB2`): Gibt es eine gemeinsame Wahl zulässiger Spalten und Dualzeilen, die diagonal koppeln und alle Kreuzterme verschwinden lassen? Liefere entweder einen vollständigen Zeugen oder ein exaktes Ausschlusszertifikat, etwa eine Gröbnerbasis {1}, eine vollständige Aufzählung über F₅ oder ein lineares Hindernis.
6. **Positivkontrolle:** dasselbe Verfahren an einem bekannten HK-Verfahren mit Δ_A = 0 oder 1, das ein Brent-Verfahren ist. Dort muss ein Zeuge herauskommen.
7. Eine weitere Nullmessung ohne Zertifikat ist kein Ergebnis im Sinne dieses Auftrags.

## Lies

- `CLAUDE.md`, `versuche/README.md`
- `erkundung/chatgpt-kompression.md` (ganz)
- `erkundung/spaltenlemma/chatgpt-spaltenlemma.md`
- `verfahren/README.md` und die vier Dateien `verfahren/3x2x*-hk71.json`
- `erkundung/abflachung-bloecke/allgemein/antigravity-ergaenzung.md` (ganz) und die dort genannten Skripte im selben Ordner, insbesondere `suche_delta1.py`, `zeugen.py`, `span_engine.py`
- `erkundung/abflachung-bloecke/antwort.md`

Nicht öffnen: Dateien `pruefung-*.md` außer der oben genannten Lesenotiz zum Spaltenlemma, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, `erkundung/begleitchat-uebergabe.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil je Teil.
- Code und Rohausgabe im Anhang. Die JSON-Datei einzeln zum Herunterladen.
