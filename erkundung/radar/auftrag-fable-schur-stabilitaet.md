Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Methodenradar „Schur-Produkte und lineare Stabilitätssätze“ für unsere Engpässe

Öffentliches Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies die unten genannten Dateien direkt dort. Ändere nichts im Repo.

## Warum diese Frage

In den letzten Tagen trug fast jeder Erfolg im Projekt dasselbe Muster. Wir schreiben eine angenommene Zerlegung in einer Normalform über k(z): Pencils, Brent-Gleichungen B4, SN. Profilfilter machen die Fälle endlich. Jeden Restfall schließen wir mit einer strukturellen Dimensionsungleichung. So entstanden:
- R(⟨4,2,m⟩) ≥ 6m + 3 für m ≥ 8;
- ⟨5,2,5⟩ bis auf drei Zustände;
- Stapleton + 1 und + 2;
- R(⟨4,4,5⟩) ≥ 44.

Die koordinatenweisen Produkte dieser Normalform, etwa 𝒜·D^∨, die Hadamard-Spanne 𝒜𝒦 oder A²b, sind **Schur-Produkte linearer Codes**. Unser stärkstes Fremdwerkzeug kommt genau von dort: der lineare Kneser-Satz von Mirandola–Zémor. Er schließt in den Konduktorketten den Schritt K7 und trägt seit heute Stapleton + 2 in weiten Bereichen.

Wo wir festhängen, fehlt dagegen meist eine Aussage vom Typ **„wenig Wachstum erzwingt Struktur“**, und zwar über das Kneser-Niveau hinaus. Mögliche Quellen: lineare Gegenstücke zu Vosper und zu Freimans 3k − 4 (Bachoc–Serra–Zémor und andere), Sätze über Quadrate von Codes (Randriambololona; Cascudo–Cramer–Mirandola–Zémor), Cauchy–Davenport für Räume, Stabilitätsversionen.

**Abgrenzung:** In einem anderen Strang (Pappus, Konstruktionen) hast du schon einmal geurteilt, dass Schur-Produkt-Literatur aus dem Secret Sharing dort nicht hilft. Dort war der generische Fall gefragt (`erkundung/steigung-fuenf/pappus/claude/fable-dichte-bloecke-codes.md` §6). Hier ist die Lage umgekehrt: Untergrenzen, kleine Produkte, Starrheit. Prüfe, ob das Urteil hier anders ausfällt.

## Unsere Engpässe

1. **⟨4,2,6⟩ und ⟨4,2,7⟩ bei großem Schlupf (Δ ≥ 3) und ohne Sättigung.** Ein Ersatz für Lemma 2 fehlt. Zustände mit konstantem R haben Modelle, an denen jede reine Zählung scheitert. Quellen: `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md` §4.4, `opus-gegenlesung-4m-m6-m7.md` §7, `antigravity-rest-4m-m6-m7.md`.
2. **⟨5,2,5⟩, die drei letzten Zustände 71, 75, 82/κ2.** Quellen: `erkundung/n2n/antigravity-gegenlesung-astra-s0.md` §3, `codex-astra-werkzeug-s0.md`. Achtung: Ein Neon-Lauf greift sie gerade an; dein Beitrag ist der Werkzeugblick, nicht die Fallarbeit.
3. **Stapleton bei p = 3, n ≤ 6** und die Restprofile mit l < ad: `erkundung/format-npm/antigravity-stapleton-potential.md`, `opus-gegenlesung-stapleton-kdg.md` §6.
4. **Steigung über 6 bei ⟨4,2,m⟩:** Die bedingte Schranke gilt nur bei s ≤ (2+α)m/3: `erkundung/opus-gegenlesung-codex-drei-schnitte.md`.

Wie die Werkzeuge zusammenhängen, steht im Werkzeugregister `erkundung/werkzeugregister.md` (Abschnitt A, mit Nachträgen vom 16.12.). Die Kneser-Anwendungen findest du in `erkundung/n2n/chatgpt-4212-rest.md` (K7, mit Gegenlesung) und in `erkundung/format-npm/antigravity-stapleton-potential.md` §2 (K-DG).

## Was ich mir wünsche

Den Weg wählst du selbst. Hilfreich wäre:

- eine knappe Sammlung der einschlägigen Sätze mit genauen Voraussetzungen. Wichtig sind dabei: über welchem Körper, ob der Körper algebraisch abgeschlossen sein muss, und ob separable Erweiterungen eine Rolle spielen. Nenne Quellen nur, wenn du sie wirklich kennst oder findest;
- je Engpass dein Urteil, ob ein solcher Satz greifen könnte, und an welcher Stelle der Argumentation;
- wenn möglich ein bis zwei **konkrete Lemma-Vorschläge** in unserer Notation, mit Beweisskizze oder wenigstens mit der genauen Ungleichung, die sie liefern müssten. Ein ehrliches „das hilft hier nicht, weil …“ ist ebenso wertvoll.

Kennzeichne Aussagen als hergeleitet, übernommen (mit Quelle), vermutet oder offen.

## Form

Liefere deinen Bericht als Markdown-Datei zum Herunterladen. Name: `fable-schur-stabilitaet.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
