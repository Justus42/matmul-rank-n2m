# Dimensionsgleichungen für Matrixmultiplikationsverfahren

Außerhalb der Stufen, ungeprüft, kein Status.

Für alle vier unter `verfahren/` gespeicherten Verfahren mit `n = 3` wurden
`m`, `r`, `x`, `s`, `v`, `g`, `d`, `e` und `h_*` exakt über ℚ berechnet. Pro Verfahren
umfasst der Lauf das Original nach (SC), 20 zufällige Basiswechsel und
20 Varianten mit je einer bis drei zufälligen Aufspaltungen und anschließendem
Basiswechsel. Alle Varianten wurden nach (SC) normalisiert. Der feste
Master-Seed ist `20261201`.

Geprüft wurden beide Dimensionsgleichungen aus Abschnitt (d), die
Nichtnegativität von `v`, `g`, `d`, `e`, `h_*` und die Brent-Identitäten vor und nach den
Transformationen. In allen 164 Fällen waren sämtliche Bedingungen erfüllt.
[Dimensionsrechnung](../astra-erweiterung-6/openrouter/hebel-sol.md#d-dimensionsrechnung-und-konstanten) ·
[Erweiterung mit bewegtem Rahmen](../astra-erweiterung-7/openrouter/antwort.md)

Der Aufruf aus dem Repo-Hauptverzeichnis benötigt nur die Python-Standardbibliothek
und die vorhandenen Repo-Dateien. `ausgabe.txt` enthält die unveränderte
gemeinsame Standard- und Fehlerausgabe dieses Aufrufs.

```sh
python3 erkundung/gleichungstest/schlupfprobe.py > erkundung/gleichungstest/ausgabe.txt 2>&1
```

Außerhalb des Umfangs lagen (SN2), (FE), weitere Körper und Verfahren sowie die
allgemeinen Beweise und Rangschranken.
