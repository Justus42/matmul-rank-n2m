Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Helium, Reasoning high): Gegenlesung von Farbzerlegung und binären Relationen

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11).

## Gegenstand

`erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung.md`, §§2–4 und §6, mit dem Programm `erkundung/a10-a12/codex-astra-a10-f2-aufzaehlung/enumerate_fano.py`. Die übernommenen Eingänge aus §2 setzt du voraus. Sie werden getrennt geprüft.

Prüfe Schritt für Schritt:
1. §2: die Rückführung der drei Pfadwerte auf binäre Argumente (BJBᵀ = det(B)J) und das Argument für L = 17 (Rang höchstens 14 gegen 17).
2. §3: die Zerlegung jedes Blocks nach den drei Farben, die Ungleichungen 11 ≤ 3w_c − d_c, den Kern der Summenabbildung höchstens eins und den Schluss auf Geradenlage für jeden Pfadwert.
3. §4: die Abbildung auf W vom Rang zehn, die Inzidenzrelationen, das Verkleben bei ausgelassenen Geraden, die 35 Rangvektoren, die lokalen Kerne der Dimension zwei und den Farbtest.
4. §6: Codiert das Programm genau die Bedingungen aus §4? Stimmt die Zählung bis null?

## Form des Berichts

**Teil 1, Urteil (zuerst und vollständig).** Eine Tabelle: Schritt, trägt / Lücke schließbar / Lücke offen / falsch, Begründung. Kennzeichne jede eigene Aussage als hergeleitet, nachgerechnet oder übernommen.

**Teil 2, Was sich ergibt (höchstens drei Punkte, je wenige Sätze, alle als vermutet markiert).** Folgerungen, übersehene Werkzeuge oder lohnende nächste Fragen. Keine ausgeführten Beweise.

Schreibe den Bericht selbst als `erkundung/a10-a12/antigravity-gegenlesung-farben.md` ins Repo. Eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer `antigravity-gegenlesung-farben`.
