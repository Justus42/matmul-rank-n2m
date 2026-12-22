Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Bestandsaufnahme der Werkzeuge für die offenen Stellen über F₂

Modell: Opus 5.5 in Claude Code, Effort high. Eine einzelne Sitzung außerhalb der Stufen, nicht der Orchestrator. Keine Subagenten, keine Fremdmodelle, keine Rechenblöcke nötig. Rückfragen an Justus.

Auftragsnummer: `opus-bestandsaufnahme-werkzeuge-f2`. Ergebnis: ein Bericht `erkundung/bestandsaufnahme-werkzeuge-f2.md` auf eigenem Zweig, Pull Request an `main`. Der Titel ist die Auftragsnummer ohne Ziffern und Zahlwörter, ohne Urteil.

## Zweck

Seit dem 19.12.2026 sind in kurzer Zeit viele Sätze, Lemmata, Normalformen, Tests und Prüfprogramme entstanden, vor allem unter `erkundung/moonshots/3213-fanokern/`. Fünf Agenten haben daran gearbeitet (Fable, Opus, Dot, Antigravity, Astra). Manches trägt denselben Namen bei verschiedenen Autoren, manches gilt unter engeren Voraussetzungen als sein Name vermuten lässt, und manches ist nie auf eine Stelle angewandt worden, an der es greifen könnte.

Vorbild ist die Bestandsaufnahme vom 14.12.2026 (`erkundung/bestandsaufnahme-werkzeuge-claudecode.md`, Lesenotiz `erkundung/pruefung-bestandsaufnahmen-werkzeuge.md`). Damals fand die Volltextsuche über das ganze Repo Werkzeuge, die schon dalagen und nicht angewandt waren.

## Zielliste (offene Stellen)

Lies `erkundung/stand.yml` (Aufträge mit Status `vergeben`) und den Schluss von `erkundung/begleitchat-uebergabe.md`. Ergänze die Liste, wenn dort eine offene Stelle über F₂ steht, die hier fehlt. Mindestens:

1. **⟨3,2,11⟩ über F₂, über R ≥ 55 hinaus.** Nach Dots `chatgpt-13-3-klasse-dreizehn-schnitt.md` (nicht gegengelesen) ist Fables Klasse 13 leer, und zwar ohne eine Aussage über optimale 55er. Werkzeuge dafür: Direktheit der Farbhüllen (§1), Normalform auf dem Elf-Spalten-Quotienten (§§3–4), Schlüsseltest im Einerquotienten (§5). Nimm sie in Teil A auf und prüfe in Teil B, wo sie sonst greifen könnten.
2. **13.3, π′ = 4, Klassen 1 und 2, Fall d = 2:** Bedingungen N1 bis N6 und die vermutete Quadratstruktur (`opus-13-3-klassen-eins-zwei.md` §§4–6).
3. **13.3, π′ = 4, Gleichheitsfälle (S2) und Fables Klassen 3 bis 10** (`fable-13-3-rest.md` §5.2 mit dem Plan S0 bis S6).
4. **13.3, π′ = 3**, auch der Zweig (0,0,1) über den 60er-Quotienten.
5. **m = 14 und m = 15 über F₂**, Fortsetzung des Quotientenlemmas für m = 15 (#1900, Lesenotiz `erkundung/char2-allgemein/begleitchat-lesenotiz-m17.md`).
6. **E₁₁ in Lean:** der Rest (11,21).

**Schon vergeben, nicht als Kandidat aufführen:** Dots Schlüsselzählung aus `chatgpt-13-3-klassen-elf-bis-dreizehn.md` §2 auf Fables Klassen 1 bis 10 (`auftrag-chatgpt-13-3-schluesselzaehlung-fuenferklassen.md`).

## Teil A: Werkzeugblatt Fanokern

Erfasse jedes Werkzeug unter `erkundung/moonshots/3213-fanokern/`, das ein späterer Schritt benutzt oder benutzen könnte: Satz, Lemma, Normalform, Zähl- oder Kapazitätsschranke, Quotiententest, Prüfprogramm. Je Eintrag:

- kurzer Wortlaut;
- Fundstelle (Datei und Abschnitt);
- **genaue Voraussetzungen** (Profil, π′, θ, Farbtyp (β, w, t), Paketlage, κ₀, Charakteristik);
- Prüfstand (gegengelesen von wem und wo, nur nachgerechnet oder nur Prosa; nach `stand.yml` und den Gegenlesungen);
- wo es benutzt wird.

Kennzeichne:
- gleiche Namen für verschiedene Aussagen (zum Beispiel „Satz N“, „Satz B“, „Lemma S“, „V1“);
- verschiedene Namen für dieselbe Aussage;
- Aussagen, deren Voraussetzungen ein späterer Bericht stillschweigend erweitert hat.

Eine Tabelle, nach Werkzeugart gruppiert.

## Teil B: Übertragungen und Kombinationen

Durchsuche das ganze Repo: `erkundung/`, `behauptungen/`, `ergebnisse/`, `lean/` nach Satznamen, `versuche/`, `archiv/` nur bei Bedarf. Gesucht sind Werkzeuge, die nach ihren Voraussetzungen auf eine Stelle der Zielliste passen, dort aber noch nicht angewandt sind, auch aus anderen Strängen (A₉ bis A₁₂, Steigung, ⟨n,2,m⟩, Lean).

Gesucht sind ausdrücklich auch **Kombinationen**: zwei oder drei Werkzeuge, die einzeln nicht reichen, zusammen aber einen Fall der Zielliste schließen könnten.

**Abbruchregel:** höchstens zwanzig Kandidaten, nach erwartetem Nutzen geordnet. Je Kandidat:
- Werkzeug (oder Kombination);
- Fundstelle;
- Voraussetzungen;
- Prüfstand;
- Ziel aus der Liste;
- warum die Voraussetzungen passen;
- erster prüfbarer Schritt in einem Satz.

Werkzeuge, die schon auf die jeweilige Stelle angewandt sind, führst du nicht auf. Kein Herleiten, keine Rechnung. Ob eine Übertragung trägt, bleibt vermutet.

## Form

- Deutsch. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Zuerst Teil B (Tabelle, darunter höchstens fünf Sätze zu den drei besten Kandidaten), dann Teil A.
- Lege offen, welche Ordner du durchsucht hast und welche nicht. Nenne den Commit von `main`, auf dem du gelesen hast.
- Keine Statuswörter außer „vermutet“.
- Ändere keine anderen Dateien.
