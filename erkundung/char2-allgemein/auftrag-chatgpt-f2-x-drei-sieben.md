Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, siebter Teil – Summenschnitt a und der Fall h = 6

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- **Gegengelesen, alle Punkte tragen, teils mit Präzisierung:**
  - Teil IV: Antigravity, `antigravity-gegenlesung-x-drei-vier.md`;
  - Teil V und der Defektkern-Bericht: Opus, `opus-gegenlesung-x-drei-fuenf.md`;
  - Lemma K (OGL §7): Antigravity, `antigravity-gegenlesung-lemma-k.md`. Damit sind die vier Fall-I-Zeilen ohne offene Fremdlücke.
  - Beachte die Präzisierungen. Laut Opus hängt SR1 bei k = 1 allein an Stufe D.
- **Nicht gegengelesen, vom Begleitchat nachgelaufen:** Teil VI `chatgpt-f2-x-drei-sechs.md`. Er wird zusammen mit diesem Teil gegengelesen.
- Nach Teil VI §7 bleiben im Zweig H6 (m = 14, (0, 1, 1), π′ = 2, θ = 2) vier Strukturreste:
  - h = 6;
  - h = 5 mit k₂ = 0;
  - h = 5 mit k₂ = 1, 2 und kleinem a;
  - h = 5 mit k₂ = 1, 2 und großem a.
- Du nennst den Summenschnitt a = dim(B^E ∩ (A⊗K₂)) als entscheidenden Parameter und die 17 korrigierten Keilspalten als nächsten Test für h = 6.
- Parallel prüft Opus einen Inzidenztest für k = 1, r = 2 (`auftrag-opus-14-3-h6-codewort-inzidenz.md`). Das gehört nicht zu deinem Ziel.

## Ziel

Ein Ziel: **Schließe die Reste aus Teil VI §7, zuerst über eine Schranke für a, dann h = 6.**

1. Leite aus dem gemeinsamen dualen Raum T_hat und der Farbdirektheit eine Schranke für a her, die die bedingte Voraussetzung aus Teil VI §5.1 (a ≤ 1 bzw. a ≤ 3) unbedingt macht oder den Rest mit großem a direkt schließt.
2. Entscheide h = 6 über die 17 korrigierten Keilspalten in V_U (Rang 18 − l), mit der gemeinsamen Y-Wahl und VP6.
3. Nur wenn 1 und 2 stehen: h = 5 mit k₂ = 0 (548 Lagen) über dieselben Werkzeuge.

Bauweise wie bisher: lineare Algebra, kleine endliche Rechnungen ohne m-Abhängigkeit, keine Profilregister. Halte allgemeine Identitäten am 79er-Positivtest fest.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung in h, n, k₂, a, l;
- die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m) und die schon genannten Opus-Eingänge. R₂(14) ist kein Eingang. Kennzeichne Schlüsse, die an Teil VI hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-sieben.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
