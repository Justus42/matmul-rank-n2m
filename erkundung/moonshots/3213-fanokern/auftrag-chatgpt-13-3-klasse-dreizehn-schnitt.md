Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): 13.3, π′ = 4, Rest von Fables Klasse 13 über den gesättigten Zweierschnitt

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main` (öffentlich lesbar). Ein Ziel. Ergebnis als eine .md-Datei, Programme mit `run.sh` und Ausgabe als ZIP.

## Lage

Alle Dateien liegen unter `erkundung/moonshots/3213-fanokern/`. Dein Bericht `chatgpt-13-3-klassen-elf-bis-dreizehn.md` ist nicht gegengelesen. Danach sind die Klassen 11 und 12 leer. Von Klasse 13 bleiben nur das Muster (2,1,0) und 20 Normalenmodelle. Das sind 74 Signaturen in 20 Zeilen. Das ganze Register hat 67 Zeilen (`chatgpt-13-3-klassen-elf-bis-dreizehn/ref/rest.jsonl`, `surviving-signatures.jsonl`, `models.jsonl`).

Dein §5 hält die Hängestelle fest:
- Jede Restkonfiguration hat einen gesättigten rechten Zweierschnitt S = ⟨u, v⟩ mit dim(V ∩ (A⊗S)³) = 3.
- Das Bild in X/S hat Breite elf und Produktrang 55.
- Die Farbkanäle sind dort vollständig getrennt, mit den Dimensionen (8,7,7). Die Verluste sind (0,2,3).
- Die Schranke 55 für ⟨3,2,11⟩ wird nicht unterschritten.

Andere Sitzungen bearbeiten die Klassen 1 bis 10 und π′ = 3.

## Ziel

**Den Rest von Klasse 13 leeren**, also alle 74 Signaturen. Alternativ liefere eine Konfiguration, die alle Tests besteht.

Mögliche Hebel (deine Wahl):
- das Heben des gesättigten Schnitts, analog zu den kleinen Schnitt-Lifts;
- eine Struktureigenschaft farbgetrennter 55er-Produktspannen über F₂ in Breite elf, die das Anfügen von u und v ausschließt;
- die Kombination mit den gemeinsamen Quotienten- und Kontraktionstests auf derselben Schlüsselmenge.

Übernimmst du eine Aussage über ⟨3,2,11⟩, gib die genaue Fundstelle an. Prüfe, ob sie die farbgetrennte Form wirklich abdeckt.

**Abbruchregel:** höchstens drei Stunden, nur diese 74 Signaturen. Gelingt es nicht ganz, nenne:
- die überlebenden Modelle und Zeilen;
- die genaue Stelle, an der das Heben scheitert;
- welche Zusatzaussage über ⟨3,2,11⟩ fehlen würde.

## Lieferung

- Ein Bericht `chatgpt-13-3-klasse-dreizehn-schnitt.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Zuordnung: „OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert)“.
- Jede Aussage ist als hergeleitet, nachgerechnet oder übernommen (mit Fundstelle) gekennzeichnet.
- Programme mit `run.sh`, Referenzausgaben und einem Vergleich am Ende, als ZIP. Nenne die Laufzeit des vollen Laufs.
- `run.sh` endet mit Fehlercode 0, auch wenn `PYTHONSAFEPATH` gesetzt ist.
- Keine Statuswörter außer „vermutet“.
