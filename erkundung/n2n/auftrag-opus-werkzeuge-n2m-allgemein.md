Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): die neuen Werkzeuge für allgemeines n, Vorsortierung ⟨5,2,5⟩ und A₁₀

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15).

## Ausgangslage

Für ⟨4,2,m⟩ bei m = 8 und 9 sind viele neue Werkzeuge entstanden. Sie sind gegengelesen und im Werkzeugregister `erkundung/werkzeugregister.md` gelistet, Abschnitt A, im Nachtrag vom 16.12.2026. Deine Vorsortierung `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md` §2 gibt sie in einer Form an, die für allgemeines m gilt, aber nur bei n = 4. Fast alle stammen aus dem Pencil-Rahmen für ⟨n,2,m⟩: F = k(z), B4, SN, Sterne F_x auf Y. Dort ist n meist nur ein Parameter.

Zwei offene Fälle liegen in derselben Familie ⟨n,2,m⟩:

- **⟨5,2,5⟩, Länge 38 (Strang 7):** Offen sind 10 Profile, bei 2 ≠ 0 nur 9. Material: `erkundung/n2n/begleitchat-lesenotiz-525.md`, die Berichte `chatgpt-525-*.md` und die Gegenlesungen `opus-gegenlesung-525-werkzeuge.md` und `opus-gegenlesung-525-rest-tv.md`.
- **A₁₀, ⟨3,2,10⟩, Länge 49 bei 2 ≠ 0:** Material: `erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md`, `chatgpt-restprofile-9-11.md` und `chatgpt-a10-hilfstensor.md`. Dort steht der Fall in einer anderen Normalform (bewegter Rahmen; Profil (v,g,d,e,h*,n,s)).

## Aufgabe

Das ist eine Vorsortierung. Neue Beweise sind nicht verlangt.

1. **Werkzeuge für allgemeines n.** Gib jedes Werkzeug aus dem Nachtrag des Registers für ⟨n,2,m⟩ an. Markiere jeweils, wo n = 4 wirklich eingeht. Beispiele: die drei Ergänzungsrichtungen bei der Wurzel-Starrheit, dim Sym²X = binom(n+1, 2) bei Q20, Klein-Quadrik und Pfaff-Form, die nur zu Λ²F⁴ gehören. Markiere für n = 3 und n = 5, ob das Werkzeug wörtlich gilt, nur angepasst (nenne die Anpassung) oder gar nicht.
2. **⟨5,2,5⟩.** Wende die Zahlentests, die wörtlich oder angepasst gelten, auf die 10 offenen Profile an, je Zustand. Erweitere dazu dein Vorsortierungsprogramm. Ordne jeden übrigen Zustand wie in der Vorsortierung einer Klasse zu: (a) Übertragung, (b) ein Astra-Lemma greift voraussichtlich, (c) ein Werkzeug fehlt.
3. **A₁₀.** Prüfe, ob sich der Fall A₁₀ in die Normalform (ρ, l, h, δ, s, Δ) des Pencil-Rahmens übersetzen lässt, und gib die Übersetzung an. Gelingt sie, wende die Tests an wie in Teil 2. Gelingt sie nicht, nenne genau den Punkt, an dem sie scheitert.
4. **Empfehlung.** Lohnt danach ein Angriff auf ⟨5,2,5⟩ oder auf A₁₀? Wenn ja, mit welchem Paketzuschnitt?

Ein offensichtlicher Ausschluss darf mit, gekennzeichnet als „hergeleitet“.

## Form

Bericht `erkundung/n2n/opus-werkzeuge-n2m-allgemein.md`. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang stehen die Zahlen zu ⟨5,2,5⟩ und A₁₀, danach die Werkzeugtabelle für allgemeines n. Programme kommen in den Ordner `erkundung/n2n/opus-werkzeuge-n2m-allgemein/`, mit Aufruf und Ausgabe. Rechnen ist erlaubt, je Block höchstens 30 Minuten.

Arbeite auf einem eigenen Branch von `main` und öffne einen Pull Request an `main`. Der Titel enthält kein Urteil. Ändere außer dem Bericht und dem Programmordner keine Dateien. Das Werkzeugregister führt der Begleitchat nach.
