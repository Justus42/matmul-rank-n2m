Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Dot): A₁₀ bis A₁₂ über jedem Körper über die Mindestbreite des straffen Transporterkerns

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`, nur lesen. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht.

## Lage

Über jedem Körper ist ⟨3,2,10⟩ offen bei 49 ≤ R ≤ 50 (`erkundung/lage-n2m.md` §1, Zeile 10). Offen ist nur die Länge 49 im Profil A₁₀, das einzige verbliebene Profil. Ebenso sind 54 ≤ R(⟨3,2,11⟩) ≤ 55 und 59 ≤ R(⟨3,2,12⟩) ≤ 60 offen, Strang 3.

Frühere Angriffe auf A₁₀ über jedem Körper:
- Astra, `auftrag-codex-astra-a10-a11.md`;
- Opus, Dreipunktzweig, I₁, Querstellen;
- Dots Kernbuchführung;
- der Dreiwurzelsatz.

Alle in `erkundung/char2-allgemein/` und `erkundung/stand.yml`. Über F₂ ist A₁₀ leer, in Lean (#1859).

Du hast vorgeschlagen: Die hypothetischen 49er, 54er und 59er haben im A-Profil denselben straffen Transporterkern wie ein tatsächlicher Pappus-64er bei m = 13. Eine allgemeine Mindestbreite 13 für diesen Kern würde A₁₀, A₁₁ und A₁₂ zugleich erledigen. Dazu sollen die körperunabhängigen Teile der binären Strukturbeweise genutzt werden. Die Grenze kennst du: Der 64er über F₄ zeigt, dass nicht jeder binäre Ausschluss allgemein gilt.

## Ziel

Ein Ziel: über jedem Körper die Profile A₁₀, A₁₁, A₁₂ ausschließen, über eine Mindestbreite des straffen Transporterkerns, oder das genaue Hindernis benennen.
- Trenne sauber, welche Schritte körperunabhängig sind und wo Binarität eingeht.
- Gelingt nur A₁₀, ist das schon ein Ergebnis, denn mit dem dann gegengelesenen B₁₀-Ausschluss hieße das R(⟨3,2,10⟩) = 50 über jedem Körper. Prüfe dafür auch, auf welchen Eingängen der B₁₀-Ausschluss (Astra #1418) steht.
- Andere Profile bei 11 und 12 nur benennen, nicht bearbeiten.

**Abbruchregel:** Wenn nach drei Ansätzen kein Ausschluss steht, brich ab. Liefere den kleinsten sauber benannten Rest und den Grund, warum der Weg dort hängt.

## Lieferung

- Einen Bericht `chatgpt-a-profile-allgemein.md` als Datei, mit Tafel (Ergebnis, Belegart, Geltungsbereich, Körperbedingung) am Anfang. Jede Aussage als hergeleitet, nachgerechnet, übernommen oder vermutet kennzeichnen.
- Ein ZIP mit allen Programmen und einem `run.sh`, das auch bei gesetztem PYTHONSAFEPATH mit Rückgabecode 0 endet und gegen eine Referenzdatei vergleicht.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben; nicht „bewiesen“ oder „gelöst“.
