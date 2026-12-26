Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 14.3, H5 bei θ = 2, die Zweige mit κ₀ = 10

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

Dein Bericht `chatgpt-14-3-h5-saettigung.md` (nicht gegengelesen) schließt alle gesättigten Zweige (κ₀ = 11) aus, dazu die ganze Schicht u = 1. Es bleiben 280 Masken mit 1 040 Auswahlzweigen, alle mit κ₀ ≤ 10, Register in `chatgpt-14-3-h5-saettigung/ref/`:
- `final-u0-1.jsonl`: u = 0, P = Q, 240 Masken, 432 Zweige, alle k = 0 und κ₀ = 10.
- `final-u0-0.jsonl`: u = 0, P ≠ Q, 40 Masken, 608 Zweige. κ₀ = 10 bei 260 (k = 0) und 244 (k = 1) Zweigen, κ₀ = 9 bei 48 + 48, κ₀ = 8 bei 4 + 4.

Deine Hängestelle (§5): Ohne Sättigung fehlt die Inklusion J ⊂ G_in. Dann folgt b − j = 10 nicht, und der Überschuss β_c − w_c muss nicht im beobachteten Teil entstehen. Dein Vorschlag: bei κ₀ = 10 zuerst Gruppentupel-Rang 10 (J trotzdem erzeugt, kein Relationswort) von Rang 9 (eine fehlende Gruppenrichtung) trennen. Im zweiten Fall die fehlende Richtung gemeinsam mit dem Zusatzpreis der reinen Farbhüllen führen.

## Ziel

Ein Ziel: **Entscheide die Zweige mit κ₀ = 10.** Zuerst P = Q (432 Zweige, k = 0), dann P ≠ Q. Wenn es trägt, danach κ₀ = 9 und 8. Ergebnis je Register: ausgeschlossen oder ein kleineres Restregister mit genauer Stelle. Die k = 1-Zweige dürfen nicht durch einen k = 0-Lift ausgeschlossen werden. Aus einer Suchgrenze folgt kein Ausschluss. H4 und H6 sind nicht Gegenstand.

Eingänge: (IH_14), die Berichte zu 14.3, Sätze A bis H, Satz K, Satz L. R₂(14) ist kein Eingang.

**Abbruchregel:** Gibt es bei einem Register nach drei Ansätzen keinen Fortschritt, geh zum nächsten und benenne die Hängestelle.

## Lieferung

- Ein Bericht `chatgpt-14-3-h5-kappa-zehn.md` als Datei, mit einer Tafel am Anfang. Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Ein ZIP mit:
  - POSIX-`run.sh`, Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung, die erkannt werden muss.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP; Prüfsummen gelesener Repo-Dateien genügen.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
