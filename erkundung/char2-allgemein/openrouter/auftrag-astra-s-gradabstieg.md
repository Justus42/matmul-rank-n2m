Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an GPT 6.2 Astra: Gradabstieg für die Zeilenfassung von Schritt S

Du bekommst drei Dateien aus dem Repository `Justus42/matmul-rank-n2m`:
- `erkundung/char2-allgemein/claude/chatgpt-s-zeilen.md` (S-1): Polynomialisierung (1), (2); L1 (Grad mindestens 2 in jeder Zeile); L2 (Quadratteilbarkeit in Charakteristik 2); Satz Q22 (Bigrad (2,2) ⇔ Quartik-Bedingung (Q-V)/(Q-P)); die Randformel (6) und der fehlende Gradabstieg (§6).
- `erkundung/char2-allgemein/claude/fable-zweiv-2.md`: Rahmen und generische Zeile (§2), kanonische Form mit (FN*), (ΩB), (EV), (N) (§4), die Familie `Tri` (§5), das Netz und K0 bis K5 (§6), der fehlende Schritt (§8).
- `erkundung/char2-allgemein/claude/chatgpt-s-hh.md` (S-2): ein rohes Brent-Modell, in dem (HH) falsch ist (dort G₀ = 0), und das FB-Kriterium (7).

Alle drei Texte sind ungeprüft. Übernimm nichts ohne Prüfung der Stelle, die du benutzt.

## Gegenstand

Charakteristik 2, generische erste linke Zeile, fester transzendenter Scherwert u. Gesucht ist T₀(x,u) ∩ T₀(y,u) = 0 für zwei generische Zeilen x, y. Das ist die Zeilenfassung (K5). Sie gäbe 2t₀ ≤ N₀, daraus die gegengelesene Zeile 2t ≤ N + 2R und im GA-LP die Steigung 1392/287 über jedem Körper. Der Weg über (HH) ist durch S-2 versperrt.

## Frage

Schließe die Lücke aus S-1 §6 und §8: Aus einer nichtnullen bihomogenen Lösung von (1) mit a, b ≥ 2 gewinne einen Widerspruch oder eine nichtnulle Lösung kleineren Bigrads. Dabei müssen beide P-Lifts und die V-Zugehörigkeit erhalten bleiben. Beginne mit (Q0), dem Bigrad (2,2): Folgt aus (Q-V), (Q-P) und den rohen Brent-Gleichungen (FB) h = 0?

Mögliche Hebel:
- die Randformel (6) mit der rechten Seite Σ C_i² h_(…);
- (EV) zusammen mit (N);
- Hasse-Ableitungen in der Zeile;
- das FB-Kriterium (7) aus S-2, um eine Restbedingung als Brent-Unverträglichkeit zu schreiben.

Wenn der Abstieg nicht gelingt: Gib den genauen fehlenden Satz an. Prüfe außerdem, ob ein Modell nach dem Muster von S-2 mit G₀ ≠ 0 und nichtnullem Schnitt im Bigrad (2,2) möglich wäre, und welche Gestalt es haben müsste.

Prüfe jede neue Aussage an AltS(1,1) (t₀ = 9, N₀ = 36, Zeilenfassung erfüllt) und an `Tri` (Gegenbeispiel nur im eigenen Rahmen).

## Form

- Deutsch, Markdown. Die Datei beginnt mit „Außerhalb der Stufen, ungeprüft, kein Status.“
- Jeder Absatz trägt eine Marke: **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**.
- Verwende die Wörter „bewiesen“ und „gelöst“ nicht.
- Rechnungen, die du nicht ausgeführt hast, kennzeichnest du als nicht ausgeführt.
- Am Anfang ein Urteil in drei Sätzen, am Ende eine Bilanztabelle: Aussage, Ergebnis, Marke, fehlender Schritt.
