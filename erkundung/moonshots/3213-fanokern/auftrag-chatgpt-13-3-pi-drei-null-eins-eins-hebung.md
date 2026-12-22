Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 3, (0,1,1), die drei letzten Zeilen durch exakte Hebung

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`. Nach deinem Bericht `chatgpt-13-3-pi-drei-null-eins-eins.md` (nicht gegengelesen) bleiben vom Nebentupel (0,1,1) drei Zeilen. Sie gehören zu einem einzigen Symmetrietyp mit 23 normierten Konfigurationen und 26 Quotientenabbildungen (`ref/rest.jsonl`, `ref/rest-models.jsonl`):

| κ₀ | j | r | D_in | Quotientenbreite |
|---:|---:|---|---:|---:|
| 6 | 11 | (5,6,6) | 17 | 2 |
| 7 | 12 | (5,7,7) | 19 | 1 |
| 8 | 12 | (6,7,7) | 20 | 1 |

Nach deinem §6.1 fehlt die gemeinsame Rekonstruktion im gespaltenen Bild. Gemeint ist, die W_(L,c) in allen drei Farben zugleich so zu wählen, dass die inaktiven Teile von denselben inaktiven Ω erzeugt werden und die 16 Ω modulo E₀ unabhängig sind, einschließlich der zwei Ausgabekomponenten außerhalb des rohen Keils. Dein Vorschlag ist die exakte Hebung, zuerst bei κ₀ = 8. Dazu gehören die zwei unabhängigen Funktionale aus §2.1 und ein endlicher Unterraumtest der reinen Punktgruppen im Hyperplan.

## Ziel

**Die drei Zeilen leeren, oder so weit wie möglich.** Den Weg wählst du; dein Vorschlag aus §6.1 liegt nahe. Kann eine der Konfigurationen exakt gehoben werden, liefere die vollständige Faktorliste und einen unabhängigen Brent-Test.

**Abbruchregel:** höchstens drei Stunden, nur diese drei Zeilen. Gelingt es nicht ganz, nenne die überlebenden Konfigurationen und die genaue Stelle.

## Lieferung

- Ein Bericht `chatgpt-13-3-pi-drei-null-eins-eins-hebung.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage ist als hergeleitet, nachgerechnet oder übernommen gekennzeichnet, mit Fundstelle.
- Programme mit `run.sh`, Referenzausgaben und einem Vergleich am Ende, als ZIP. Nenne die Laufzeit.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
