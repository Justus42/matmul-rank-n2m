Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket A (`erkundung/steigung-150-31/lean/paket-a9-a/`, PR #926)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code, die Dateiliste des PR und die Satzköpfe in `RigidFrameA.lean`. Kein eigener Lean-Lauf.

**übernommen (Quelle)** — Claude Code (Opus) hat Paket A des Bauplans umgesetzt, also Wegdatei Nr. 1–4. Neue Datei `RigidFrameA.lean` (386 Zeilen, Namensraum `YangBounds.Rigid`) mit Bericht `bericht-a9-a.md`:

- **Nr. 1:** Die Struktur `CaseA alg M` bündelt die sechs Voraussetzungen aus dem Rumpf von `NoCaseA`. Dazu kommen `noCaseA_iff`, `exists_caseA` aus P11, zwei Fassungen der Rangschranke 45 und Zugriffe auf die sieben Profilgleichungen und auf brentU = brentQ = 0.
- **Nr. 2:** `frame_dims`.
- **Nr. 3:** `frame_split` mit `SplitData`.
- **Nr. 4:** `pi_on_parts`.

Laut Bericht ist keine Aussage abgeschwächt. Die Abweichungen vom Bauplan sind formaler Art: eine eigene Struktur statt einer Konjunktion, eine doppelte Komplementaussage, ein `∃ hs : Scaled M` bei Θ und ein Beleg aᵢh ∈ J in `PiValues`. Kein `sorry`. `#print axioms` gibt die drei Standardaxiome aus. `lean/` ist unverändert.

**hergeleitet (Prosa)** — Was der Begleitchat gesehen hat:

- In `RigidFrameA.lean` kommen `sorry`, `admit`, `axiom` und `native_decide` nicht vor.
- `ProfileA` hat genau die sieben Gleichungen (3, 0, 0, 0, 1, 3, 0).
- `CaseA` hat die sechs Felder Scaled und FiberProp für alg, Scaled, Moves, FiberProp und ProfileA für M.
- Der PR enthält nur die beiden Dateien unter `paket-a9-a/`.

**offen** — Den Bau kennen wir nur aus dem Bericht. Der Workflow `lean-project.yml` wird von Änderungen unter `erkundung/steigung-150-31/lean/**` zwar ausgelöst, baut aber nur `lean/`. Die neue Datei kompiliert dort also nicht in Actions. Eine unabhängige Bestätigung wäre ein eigener Workflow, der die Pakete unter `paket-a9-*` in einer Kopie des Hauptbaums baut. Das wäre eine Workflow-Änderung, die Entscheidung liegt bei Justus. Hinweise für Paket B aus dem Bericht: Ziel ist `CaseA alg M → False` in Charakteristik 2. `Jspace` muss qualifiziert werden, weil der Name in zwei Modulen vorkommt.
