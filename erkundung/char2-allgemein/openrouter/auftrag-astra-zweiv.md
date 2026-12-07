Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an GPT 6.2 Astra: gemeinsame Rangkopplung für die Kappe δ_T ≤ 2v + h*

Du bekommst drei Dateien aus dem Repository `Justus42/matmul-rank-n2m`:
- `erkundung/char2-allgemein/chatgpt-zweiv.md`: Lage, LP-Kontrollpunkt (§2), YI und ZV1–ZV3 (§3), die Restbedingung (§4), CopyY (§6).
- `erkundung/char2-allgemein/chatgpt-zweiv-2.md`: Z2-1 bis Z2-8 (Hasse-Tests), CY0, AS1–AS6 (AltS), die Restlücke (§5).
- `erkundung/char2-allgemein/chatgpt-diagonalkern-2.md`: die Rückkehrzeile (RET) mit H1, KJ und der Quadrat-Rückkehr w = c_i²f.

Alle drei Texte sind ungeprüft. Übernimm nichts ohne Prüfung der Stelle, die du benutzt.

## Gegenstand

Gegenstand sind Verfahren für ⟨3,2,m⟩ in Charakteristik 2, im generischen bewegten Rahmen über F₀(z). Nach `chatgpt-zweiv.md` §2 genügt δ_T ≤ 2v + h* für die Steigung 606/125. Die Restbedingung ist dim 𝒟_K ≤ 2v, äquivalent dim ker F_K + dim im F_K ≤ 2v (Z2-2).

Bekannt aus den beiden Berichten:
- Bei festem Scherwert gibt es Brent-lösbare Daten mit δ_T > 2v (CopyY bei z = 1). Ein Beweis muss also die Bewegung in z benutzen.
- Der tiefe Kern ker F_K verschwindet generisch nicht immer (AltS(1,1), AS5/AS6). Ein bloßer Nullschluss über Hasse-Ableitungen reicht also nicht.

## Frage

Leite Z2-2 oder eine andere Zeile, die mit dem GA-LP 606/125 gibt, im generischen Rahmen her. Gesucht ist eine lineare Rangkopplung, die den tiefen Kern mit freien Dimensionen von V ⊕ V bezahlt, so wie es bei AltS geschieht (`chatgpt-zweiv-2.md` §4.3). Mögliche Hebel:
- der Vergleich zweier Scherwerte (ZV1);
- die Quadrat-Rückkehr aus RET;
- die Hasse-Tests Z2-6/Z2-8.

Wenn die Herleitung nicht gelingt, gib den genauen fehlenden Schritt an. Gib außerdem an, ob es Gründe gibt, ein generisches Gegenbeispiel zu erwarten, und welche Gestalt es haben müsste.

Prüfe jede neue Aussage an CopyY (generisch muss sie gelten, bei z = 1 darf sie verletzt sein) und an AltS(1,1).

## Form

- Deutsch, Markdown. Die Datei beginnt mit „Außerhalb der Stufen, ungeprüft, kein Status.“
- Jeder Absatz trägt eine Marke: **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**.
- Verwende die Wörter „bewiesen“ und „gelöst“ nicht.
- Rechnungen, die du nicht ausgeführt hast, kennzeichnest du als nicht ausgeführt.
- Am Anfang ein Urteil in drei Sätzen, am Ende eine Bilanztabelle: Aussage, Ergebnis, Marke, fehlender Schritt.
