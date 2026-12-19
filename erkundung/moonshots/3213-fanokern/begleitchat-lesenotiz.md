Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz (Begleitchat): Fano-Schnitte und Farbräume beim binären ⟨3,2,13⟩

**übernommen (Quelle).** `chatgpt-3213-fanokern-schnitte-farben.md` und `fanokern-check.js` (Dot), dazu `gemini-gegenlesung-fanokern-schnitte.md` (Gemini-App).

**Nachgerechnet (Begleitchat).** Ich habe `node fanokern-check.js 6` und `node fanokern-check.js 7` in einer Kopie ausgeführt; die Ausgaben liegen in `begleitchat-lauf-6.json` und `begleitchat-lauf-7.json`.
- **Lauf 6:** alle Asserts bestanden (Exit 0, etwa 11 Sekunden). Die Zählungen sind 9.891 / 161.448 / 1.394.442 und 19 / 178 / 1.461. Es gibt 66 offene Fälle (`pending`), kein Zertifikat und nichts Ungeklärtes.
- **Lauf 7:** Die Stichprobe umfasst 128 Bahnen, davon bleiben 8 offen. Das stimmt mit dem Bericht überein.

**Zu Geminis Einwand (r < 13).** Gemini befürchtet, dass zwei Prüfungen zu streng sind, sobald die Auswertung auf W Rang unter 13 hat: der Punktrang `=== 9` und die Farbdirektheit nach Projektion. Nach der Ausgabe von Lauf 6 berührt das den Befund für s ≤ 6 nicht:
- **Blätter mit Unbekannten:** Blätter mit einer freien Unbekannten und Quotientenrang 11 (`lo["1:11"] = 60`) kommen vor. Für keine ihrer Vervollständigungen hat die volle Auswertung Rang höchstens 13 (`actual-rank: 0`). Sie fallen also schon an der stets gültigen Schranke rk ≤ dim Y = 13. Die beanstandeten Prüfungen wurden nie erreicht (`actual-seven: 0`).
- **Blätter ohne Unbekannte:** Sie haben alle Quotientenrang 14 (`0:14`) und fallen ebenfalls an dieser Schranke.
- **Die 66 offenen Fälle:** Bei allen ist `passGeom` = 0 (`stats`, vierter Wert). Die Farbprüfung in `solvePlane` wurde also nie erreicht.
- **Lauf 7:** In `screen` haben alle Blätter ohne Unbekannte Quotientenrang 14. Die Punktrangprüfung kommt dort ebenfalls nicht zum Tragen.

Geminis Einwand ist für künftige Läufe berechtigt (s ≥ 7, andere Profile). Der Prüfer sollte dort die abgeschwächten Bedingungen verwenden oder `actual-rank` = 0 und `passGeom` = 0 per assert festhalten.

**Einordnung.** Das ist ein vollständiger Ausschluss für s ≤ 6 im reinen Gleichlastfall mit sieben Rang-9-Punkten, unter der Voraussetzung, dass das Programm sonst korrekt ist. Gemini hat es ohne weiteren Befund gelesen. Ein Ausschluss des 64ers ist das nicht. Offen bleiben s ≥ 7 (bei s = 7 schon 8 von 128 Stichprobenbahnen), die übrigen Rangprofile, die übrigen Lastprofile und die fünf ungesättigten Yang-Profile.

## Nachtrag 19.12.: Ausnahmegerade und Hankel-Schnitt

**übernommen (Quelle).** `chatgpt-3213-ausnahmegerade-hankel.md` und `fanokern-koszul.js` (Dot).

**Behauptungen.**
- Drei weitere Profile haben eine Paarform mit Einzel- und Dreierblöcken. Danach bleiben mindestens 22 bzw. 19 Paare.
- In den zwei Profilen ohne Modulgleichheit sitzt der Defekt auf höchstens einer Ausnahmegeraden. Das folgt aus der Kommutativität der Yang-Multiplikatoren.
- Je nach Grad 0, 1, 2 der Normalen gibt es höchstens 38, 25 bzw. 12 Ausnahmeterme. Das stützt sich auf den Koszul-Schnitt der Hankel-Räume mit Rang 2, 6, 12 und Beitrag höchstens d+1 je Produkt, also 2m, 3m, 4m.
- Im Gleichheitsfall bei Grad 2 fallen drei der vier Komponenten im Kreuzkern-Graphen. Die Komponente der vollständig zerfallenden Kubiken bleibt.

**Nachgerechnet (Begleitchat).**
- `node fanokern-koszul.js` läuft mit Exit 0, alle Asserts bestehen. Die Ausgabe steht in `begleitchat-lauf-koszul.txt`. Die Ränge sind voll: (2,2,2), (6,6,6), (12,12,12). Die Kreuzkerne verteilen sich als 168/42/15, die Komponenten sind wie im Bericht.
- Die Dimensionsbilanz habe ich von Hand nachgesehen. Die Quelle ist ∧^d(F₂^{d+2}) ⊗ F₂², das Ziel ∧^{d+1}(F₂^{d+2}) ⊗ F₂^{d+1}. Der Keil mit einem festen Vektor hat Rang binom(d+1,d) = d+1. Das ergibt 12/3 = 4 bei d = 2.
- Das ist eine Reproduktion mit Dots Programm. Die Herleitungen in §§1–2, die Normierung der Ausnahmegeraden (§3) und die Gleichheitsidentität (§4) sind nicht gegengelesen.

**Einordnung.** Für alle sieben Profile gibt es jetzt eine Normalform: Paarstruktur oder eine lokalisierte Ausnahme. Ausgeschlossen ist noch keine der drei Gradklassen. Fürs Gegenlese-Bündel vorgemerkt: §1 und §2 (Defektzerlegung, Ausnahmegerade) sowie §4 (L_t F⁻¹ R_u).
