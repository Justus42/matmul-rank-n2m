Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPTs Abgleich von Lean-Paket 18 (Steigung 1647/340)

Gegenstand: `chatgpt-abgleich-paket-18.md` (ChatGPT, Auftrag `../auftrag-chatgpt-abgleich-paket-18.md`). Vom Begleitchat abgelegt.

**übernommen (Quelle)** — ChatGPTs Urteile:

| Kontrollpunkt | Urteil |
|---|---|
| Hauptaussage | stimmt überein |
| Definitionen | stimmt überein |
| Kette | stimmt überein |
| Abweichungen | stimmt mit Abweichung überein |
| Bericht | stimmt mit Abweichung überein; zwei sprachliche Präzisierungen |

Zu den Abweichungen im Einzelnen:
- Die Ersatzungleichungen mit d statt d_Ω gelten. Verloren geht nur die feinere Information über d_Ω und ℓ₀.
- Die Konstruktion mit W' kostet nicht mehr als die Prosa mit V₃.
- Das Zertifikat (23) trägt mit den Lean-Zeilen.
- Die Lean-Zeile u_S + ν ≤ d + q ist stärker als die entsprechende Zeile des alten Programms.

**Zusatzbefund:** Mit den in `weighted_N2` schon benutzten Lean-Zeilen und einer anderen Gewichtung folgt 591m ≤ 122r, also 591/122 ≈ 4,84426 statt 1647/340 ≈ 4,84412. Der Unterschied beträgt 3/20740.

**hergeleitet (Prosa)** — Nachrechnung durch den Chat: Das ganzzahlige Zertifikat für 591/122 ist symbolisch bestätigt. 100·DIM1 + 18·DIM2 abzüglich der gewichteten Zeilen ergibt genau 244x − 54m − 100v − 470e − 190h* − 50R − 40ν, daraus 610r ≥ 2955m.

**offen** — 591/122 ist nicht in Lean. Eine Umsetzung wäre ein kleiner Satz neben `weighted_N2`, ohne neue Mathematik. Der Begleitchat empfiehlt, dafür keinen eigenen Lean-Auftrag zu vergeben. Die Gewichtung sollte erst mit der nächsten inhaltlichen Verbesserung der Steigung mitgenommen werden.
