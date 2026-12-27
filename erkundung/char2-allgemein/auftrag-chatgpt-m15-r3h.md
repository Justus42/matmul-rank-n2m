Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): m = 15, die sieben R3h-Zeilen von 15.10 bei k_H = 14

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Bei 14.3 ist H4 außen nach deinen Berichten leer (nicht gegengelesen). Getragen hat am Ende eine gemeinsame Kopplung: ein Transporterquotient, eine gemeinsame Defektlinie (J-Menge) und eine affine Zusatzlabel-Familie, siehe `chatgpt-14-3-h4-sym.md` §§2–3.

Bei m = 15 sind nach Antigravitys Lagebild (`antigravity-m15-lagebild.md` §1, Tafel B, nicht gegengelesen) sieben R3h-Zeilen von 15.10 bei k_H = 14 offen. Sie stammen aus deinem Bericht `chatgpt-m15-theta-drei.md` §§7 und 9:
- **mit T-Modell-Register:** Nr. 11 (1,1,2), 13 (1,2,1), 17 (2,1,2), 19 (2,2,1). Hängestelle: die gemeinsame Y-Pfad-Kopplung an T(z)|Y und die Ω-Merkmale bzw. die gemeinsame Y-Pfadhebung im gesättigten Potentialraum.
- **ohne Register:** Nr. 14 (1,2,2), 20 (2,2,2), 23 (3,2,2). Hängestelle: die polynomiale K₁-Abbildung nach Abspalten von Q_R.

Die Qm-Zeilen bearbeitet Antigravity, sie sind nicht Gegenstand.

## Ziel

Ein Ziel: **Entscheide die sieben R3h-Zeilen.** Zuerst die vier mit Register. Prüfe dabei, ob die gemeinsame Kopplung aus H4 dort trägt. Ergebnis je Zeile: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Aus einer Suchgrenze folgt kein Ausschluss.

Eingänge: (IH₁₅) und die Berichte zu m = 15 und 14.3. R₂(15) ist kein Eingang. Hängt ein Schluss an einem nicht gegengelesenen Bericht, kennzeichne das.

**Abbruchregel:** Gibt es bei einer Zeile nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und geh zur nächsten.

## Lieferung

- Ein Bericht `chatgpt-m15-r3h.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten; vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
