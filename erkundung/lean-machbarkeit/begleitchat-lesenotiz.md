Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz (Begleitchat): Lean-Machbarkeit A₉ und Stapleton + 2

**übernommen (Quelle).** `opus-machbarkeit-a9-plus-zwei.md` (Claude Code, Opus, Pull Request 1674).

**A₉.**
- **Befund:** Der Endsatz `MatMulRank.rank_three_two_nine_eq_all` gilt ohne Körperbedingung. Er baut lokal gegen `lean/` auf main, ohne `sorry` und nur mit den Standard-Axiomen.
- **Umfang:** 31 Dateien (13.469 Zeilen) zeichengleich portieren, dazu vier neue Dateien. Aufwand 4 bis 6 Sitzungen im Ablauf der Stufen 16 und 17.
- **Stolpersteine:** Der Satzname in der Aussagen-Datei muss neu vergeben werden. Offen ist außerdem, ob für die 45er-Zerlegung schon ein zweites Prüfprogramm nach 5.2 gelaufen ist.

**Stapleton + 2.** Das wäre eine echte Formalisierung, keine Portierung: etwa 4.350 bis 9.700 neue Zeilen, insgesamt etwa 10 bis 25 Sitzungen. Opus empfiehlt als Zwischenschritt mit wenig Risiko zuerst N2 allein (Kanalzerlegung und (C)) in der Erkundung. Nach der Literaturwache der Stufe 17 ist der Satz wegen Peng–Wu nicht im ganzen Bereich neu.

**Einordnung (Begleitchat).** A₉ ist der billigste nächste Registereintrag. Stapleton + 2 kostet etwa so viel wie B-044 oder das Doppelte, bei geringem Mehrwert gegenüber B-044. Vorerst würde ich es nicht beginnen.
