Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): x.3-Satz, fünfter Teil – θ ≥ 2, Vorrang m = 14

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand ist der erste Commit auf `main`, der diese Datei enthält. Nenne ihn im Bericht.

## Lage

- Teil I bis III (`chatgpt-f2-x-drei-satz.md`, `-zwei.md`, `-drei.md`) sind gegengelesen von Antigravity:
  - `antigravity-gegenlesung-x-drei.md`;
  - `antigravity-gegenlesung-x-drei-zwei.md`;
  - `antigravity-gegenlesung-x-drei-drei.md`.
  Alle Punkte tragen, einige mit Präzisierung. Rest 1 ist damit leer.
- Teil IV `chatgpt-f2-x-drei-vier.md` ist nicht gegengelesen und vom Begleitchat nachgelaufen. Nach seiner Tafel gilt:
  - Rest 2 ist bei m = 13 leer.
  - Rest 2 ist bei m = 14 leer, relativ zu den Sätzen F, G, H aus `chatgpt-14-3-h6-sechzehn.md` (gegengelesen von Opus, #2098).
  - Rest 2 ist bei m = 15 noch offen.
- Opus hat in `opus-14-3-h6-abgleich-x-drei.md` gezeigt: **Alle 82 offenen H6-Zeilen von 14.3 liegen bei θ = 2, (u, d_Ω, q) = (0, 1, 1), π′ = 2.** Die vollständige Aufzählung dort ist mit etwa 40 600 Kernstunden nicht machbar. Für den Wert 70 (m = 14) hängt dieser Strang also an θ ≥ 2.
- Dein Bericht `chatgpt-f2-normalen-relationspreis.md` (nicht gegengelesen, vom Begleitchat nachgelaufen) schließt mit den Normalenquotienten (Sätze N, C, C0, N6, NL, N0, SLOT) die vier Fall-I-Zeilen dieses Strangs. Er gilt relativ zu den übernommenen Modellgleichungen von Opus. Offen bleiben die **78 Fall-II-Zeilen**.

## Ziel

Ein Ziel: **Entscheide θ ≥ 2 im Profil x.3, mit Vorrang für m = 14.** m = 13 und m = 15 nimm mit, soweit derselbe Beweis trägt.

Bauweise wie in Teil I bis IV:
- lineare Algebra;
- kleine endliche Rechnungen ohne m-Abhängigkeit;
- keine Profilregister.

Prüfe zuerst, welche Werkzeuge aus I bis IV und aus dem Normalenquotienten-Bericht bei θ ≥ 2 unverändert gelten. Das sind etwa SKl, QK, Kt mit f(T) + θ, NP, N(11,7,8), Paletten, N2R, O, O_f, N, C, N6 und N0. Benenne, wo eine Voraussetzung bricht. Nach I §8 Punkt 3 fehlt die Darstellung mit **einem** gemeinsamen Keil; der Preis eines zweiten unabhängigen Keils ist die vermutete Hängestelle.

Prüfstein für m = 14 sind die 78 Fall-II-Zeilen (θ = 2, (0, 1, 1), π′ = 2). Ein Satz, der sie als Klasse schließt, ist das Ziel; eine Abarbeitung Zeile für Zeile ist es nicht. Dein vermuteter Punkt §9.3 dort (gemeinsame Präsentation des Keilquotienten C und des Kopplungskerns T) ist ein möglicher Weg.

Die Theta-Karte (θ ≤ u + d_Ω + q) und der Rahmen in `opus-14-3-h6-nichtbinaer.md` (ONB, Labeltypen bei θ = 2) sind erlaubte Eingänge. Alte Profilregister sind keine.

Gelingt es nicht ganz, liefere eines von beiden:
- den Rest als Strukturbedingung, möglichst nach (u, d_Ω, q) und π′ getrennt;
- die genaue Bruchstelle mit einem kleinen Gegenmodell.

Eingänge: (IH_m). R₂(14) und R₂(15) sind keine Eingänge. Kennzeichne Schlüsse, die an Teil IV oder am Normalenquotienten-Bericht hängen.

**Abbruchregel:** Gibt es nach drei Ansätzen keinen Fortschritt, benenne die Hängestelle und hör auf.

## Lieferung

- Ein Bericht `chatgpt-f2-x-drei-fuenf.md` als Datei.
  - Am Anfang eine Tafel: Satz, Voraussetzungen, Geltungsbereich, offene Teile.
  - Kennzeichne jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet.
- Wenn es Rechnungen gibt, ein ZIP mit:
  - POSIX-`run.sh`: Rückgabecode 0, auch mit gesetztem PYTHONSAFEPATH, auf zwei Kernen in höchstens 30 Minuten, vor der Abgabe einmal am Stück ausgeführt;
  - Referenzen;
  - mindestens zwei Gegenproben, darunter eine absichtlich verfälschte Bedingung.
- Keine Kopie von `CLAUDE.md` oder fremden Berichten im ZIP.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
