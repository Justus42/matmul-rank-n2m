Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu Lean-Paket C (`erkundung/steigung-150-31/lean/paket-a9-c/`, PR #933)

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Rückmeldung von Claude Code und die Dateiliste des PR. Den Lean-Code habe ich nicht gelesen.

**übernommen (Quelle)** — Neue Datei `RigidNormalC.lean` (775 Zeilen) mit `bericht-a9-c.md`. Die Modulliste ist um die eigenen Zeilen ergänzt. Für den Diagonalzeugen f aus Paket B in Charakteristik 2 sind alle fünf Teile von Wegdatei Nr. 7 ohne `sorry` umgesetzt:

- **Basis:** f ist eine H-Basis.
- **R₀:** R₀ ist eine Relation und spannt den quadratischen Kern.
- **λ:** λ ≠ 0 auf Ω. Diesen Punkt hatte Paket B offengelassen.
- **Unisolvenz:** Die Kubikauswertung an den zehn Normalen ist bijektiv, die zehnte Spalte ist λn₀n₁n₂. Die Injektivität bleibt nach Körpererweiterung erhalten.
- **Viererschranke:** Durch jeden projektiven Punkt gehen höchstens vier Normalen, auch nach Erweiterung.

Laut Bericht gibt es 36 neue Sätze mit den drei Standardaxiomen.

Abweichungen vom Bauplan:

- **Keine Quadratwurzeln:** In Charakteristik 2 ist {v : Σ cᵢvᵢ² = 0} schon über F ein echter Unterraum. Das genügt für den Widerspruch zur Bijektivität von Θ und ev₁.
- **Mehr Voraussetzungen:** `normal_basis` nimmt zusätzlich `CaseA`.
- **λ:** λ ist als gewählte Funktion `lam` geführt, mit `vals_ne_zero` als Fassung ohne Wahl.
- **„Höchstens vier“:** über Teilmengen formuliert statt über eine Zählung.
- **Hilfssatz eingezogen:** Ein Hilfssatz mit nur `propext` ist in den Beweis eingezogen.

Keine Aussage ist abgeschwächt.

**hergeleitet (Prosa)** — Damit ist die kubische Unisolvenz in Lean belegt, die Grundlage von Q2 und der Quotientenbasis. Für künftige Aufträge: „höchstens die drei Standardaxiome“ statt „genau“. Ein Satz mit weniger Axiomen ist kein Mangel.

**offen** — Die beiden Actions-Läufe des PR liefen beim Schreiben dieser Notiz noch. Bitte erst mergen, wenn beide grün sind.
