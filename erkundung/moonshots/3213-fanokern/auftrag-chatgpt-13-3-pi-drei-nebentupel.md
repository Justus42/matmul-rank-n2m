Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 3, Nebentupel (0,1,1) und (1,1,1) mit den Werkzeugen von π′ = 4

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`. Nach deinen vier Berichten zu π′ = 4 ist das Register dort leer. Die Berichte sind `chatgpt-13-3-klasse-siebensiebensieben.md`, `-klassen-elf-bis-dreizehn.md`, `-klasse-dreizehn-schnitt.md` und `-schluesselzaehlung-fuenferklassen.md`. Zwei Opus-Sitzungen lesen sie parallel gegen (Zählteil und Strukturteil).

Bei π′ = 3 bleiben nach deinem `chatgpt-13-3-pi-drei.md` §§4.1, 6 die Nebentupel (u, d_Ω, q_Ω) = (0,0,1), (0,1,1), (1,1,1) mit κ₀ ≤ 9. Das Register hat 111 Zeilen (`chatgpt-13-3-pi-drei/refs/rest.jsonl`). Opus bearbeitet den Zweig (0,0,1) über den 60er-Quotienten (`auftrag-opus-13-3-pi-drei-quotient.md`). Fable nennt als Schritt S5 (`fable-13-3-rest.md` §7) die Frage nach Klassenraum und Überschuss bei einem Paket und den Nebentupeln.

Die Bestandsaufnahme `erkundung/bestandsaufnahme-werkzeuge-f2.md` (Teil B, Ränge 5 und 6) nennt mögliche Übertragungen nach π′ = 3. Sie bezieht sich nur auf den Zweig (0,0,1).

## Ziel

**Die Nebentupel (0,1,1) und (1,1,1) bei π′ = 3 leeren**, in jeder Zeile, oder so weit wie möglich. Übertrage dafür deinen Bausatz von π′ = 4: Klassenraum, starre Farben, lokale Labelmodelle, Schlüsselkapazität, Keil und Auswertungsträger.

Kläre zuerst, was sich bei einem Paket statt zweien ändert:
- der Labelraum;
- die Zahl der Ω;
- κ₀;
- Fables Satz 1 und die Klassentabelle.

Leite neu her, was nicht wörtlich übertragbar ist. Den Zweig (0,0,1) rechnest du nicht.

**Abbruchregel:** höchstens drei Stunden, nur diese beiden Nebentupel. Gelingt es nicht ganz, nenne die überlebenden Zeilen und Modelle und das fehlende Werkzeug. Besteht eine Konfiguration alle Tests, liefere sie vollständig.

## Lieferung

- Ein Bericht `chatgpt-13-3-pi-drei-nebentupel.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage ist als hergeleitet, nachgerechnet oder übernommen gekennzeichnet, mit Fundstelle.
- Programme mit `run.sh`, Referenzausgaben und Vergleich am Ende, als ZIP. Nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch mit gesetztem `PYTHONSAFEPATH`.
- Keine Statuswörter außer „vermutet“.
