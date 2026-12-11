Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code: Lean-Paket zur Steigung 354/73 (N0+ und zwei Zeilen)

Außerhalb der Stufen. Für dich gilt Regel 1 von `CLAUDE.md` wie die Ausnahme für Prüfer: Du liest nur `CLAUDE.md` und die Leseliste, nicht `PROTOKOLL.md`, `STATUS.md` oder `LOG.md`. Die Regeln 3 und 4 gelten hier nicht; Abgabe siehe unten. Keine Subagenten, keine Fremdmodelle.

## Anlass

Die Untergrenze 63m ≤ 13·R_K(⟨3,2,m⟩) steht über jedem Körper in Lean (`lean/YangBounds/SlopeSixtyThree.lean`, `SlopeSixtyThreeFinal.lean`, Bündel `lean/MatMulRank/SolutionBundle6313.lean`). ChatGPT hat die Paarraumzeile N0 zu N0+ verschärft und mit zwei weiteren Zeilen ein ganzzahliges Zertifikat für 354m ≤ 73r angegeben. Fable hat den neuen Schritt und die beiden Zeilen gegengelesen: Sie tragen. Das Zertifikat ist im Begleitchat exakt nachgerechnet.

## Leseliste

- `erkundung/steigung-150-31/quadratisch/chatgpt-paarraumzeile.md`: N0+ (§2.2) und das Zertifikat (§2.5, Gewichte; Zeilennamen wie im Code von Anhang A).
- `erkundung/steigung-150-31/quadratisch/claude/fable-gegenlesung-n0plus.md`: die Gegenlesung, mit der sauberen Form des Abzugs als Quotient 𝒬 / c₁U_S (Punkt 3) und den Herleitungen der beiden Zeilen (Punkt 5).
- `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md`, §5.1–5.3: die Prosa zu N0, also (8) und (13)–(19).
- `lean/YangBounds/SlopePairSpace.lean`: `N0_moving` (ab etwa Zeile 440) und seine Hilfssätze, dazu `dS_le`, `uS_add_nu_le` und `uS_le_uU`.
- `lean/YangBounds/SlopeSixteen.lean`: `eps_le_nu_add_u` (etwa Zeile 972).
- `lean/YangBounds/SlopeSixtyThree.lean` (`weighted_Z63`) und `lean/YangBounds/SlopeSixtyThreeFinal.lean` (`slope_63_13_moving`, `lower_bound_slope_63_13`): wie das Zertifikat und der Abschluss über jedem Körper zusammengesetzt sind.
- Die Brent-Direktsumme T7 (F^r = K′ ⊕ Θ(J³)) suchst du im Lean-Bestand selbst, etwa `FamBrent.decomp_gen`. Lies nur die Köpfe, die du brauchst.

## Ziel

1. **`N0plus_moving`:** 2s + B + R + 2a″_S ≤ 3D_S + 3ν, unter denselben Voraussetzungen wie `N0_moving`. Der Beweis ist der von `N0_moving` mit einem zusätzlichen Schritt: (c₁W + c₂W) ∩ U_S = 0 aus T7, c₁ ist auf F^Ω invertierbar, also (c₁²W + c₁c₂W) ∩ c₁U_S = 0. Danach Abzug als Quotient wie bei Fable, Punkt 3.
2. **`eps_le_nu_add_uS`:** ε ≤ ν + u_S, also die schärfere Form von `eps_le_nu_add_u`, über L2 (Kern der Y-Restriktion liegt in S ∩ F^Ω = U_S).
3. **`dS_le_u_add_uS_add_ell0`:** D_S ≤ u + u_S + ℓ₀, über den Kern U_S × U von (f, w) ↦ f_Y (EV (8)).
4. **`weighted_Z354`:** das Gegenstück zu `weighted_Z63` mit dem Zertifikat aus PZ §2.5. Es hat dieselben Hypothesen LPQ und RET-v mit δ und den Schluss 354m ≤ 73r, per `linear_combination`.
5. **`lower_bound_slope_354_73`:** 354m ≤ 73·tensorRank K 3 2 m über jedem Körper K, zusammengesetzt wie `lower_bound_slope_63_13` in `SlopeSixtyThreeFinal.lean` und mit denselben Wegen für 2 ≠ 0 und 2 = 0.

Stelle die Gewichte aus PZ §2.5 auf die Lean-Namen um. Fehlt eine Zeile des Zertifikats im Lean-Bestand oder weicht sie in der Form ab (etwa ℓ₀ statt `qY_le_ell` mit `ell_eq`), dann rechne das Zertifikat für die vorhandenen Formen neu. Dafür ist ein kleines exaktes Hilfsskript erlaubt, das du mit abgibst. Schwäche keine Aussage ab, ohne das im Bericht zu begründen.

## Ablage und Bau

- **Ablage:** Neue Dateien nur unter `erkundung/steigung-150-31/lean/paket-354-73/`, nämlich `.lean`-Dateien, `bericht-354-73.md` (Deutsch, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“) und gegebenenfalls das Hilfsskript. Der Hauptbaum `lean/` bleibt unverändert. Du importierst aus ihm, du änderst ihn nicht.
- **Bau:** wie in den Berichten der Pakete unter `paket-a9-*`, also mit vorübergehenden Kopien nach `lean/YangBounds/`, die du danach entfernst. `lakefile.toml` und `lake-manifest.json` bleiben unverändert.
- **Actions:** Trage deine Dateien in `erkundung/steigung-150-31/lean/paket-a9-module.txt` ein. Ergänze außerdem in `.github/workflows/erkundung-pakete.yml` unter den Auslösepfaden genau die Zeile für `erkundung/steigung-150-31/lean/paket-354-73/**`. Sonst änderst du den Workflow nicht.
- **Anforderungen:** kein `sorry`. `#print axioms` nennt für jeden neuen Satz höchstens `propext`, `Classical.choice` und `Quot.sound`. Lean-Code und Kommentare sind englisch.
- **Bericht:** Er enthält:
  - die neuen Sätze mit ihren Köpfen;
  - die Zuordnung Zertifikatszeile → Lean-Satz;
  - die Build-Tabelle;
  - die Axiomausgabe;
  - einen Satz dazu, was eine spätere Aufnahme in den Hauptbaum und ein Bündel wie `SolutionBundle6313.lean` bräuchte.

## Grenzen und Abbruch

- Jeder Rechenblock dauert höchstens 30 Minuten.
- Schließt `N0plus_moving` nicht, liefere die beiden Zeilen 2 und 3 und den Stand von N0+ ohne `sorry`. Beschreibe im Bericht genau, wo es hängt.
- Ergibt das neu gerechnete Zertifikat mit den vorhandenen Lean-Formen weniger als 354/73, gib den erreichten Wert an und die Zeile, die fehlt.
- Nach dem Öffnen des Pull Requests endet die Sitzung. Du beobachtest Actions nicht.

## Abgabe

Öffne einen Pull Request an `main` mit nur den Dateien unter `paket-354-73/`, deinen Zeilen in der Modulliste und der einen Pfadzeile im Workflow. PR-Titel und Commit-Betreff sind gleich, ohne Ziffern, Zahlwörter und Urteil, etwa „Lean-Paket zur verschärften Paarraumzeile“. Lesenotiz und LOG schreibt der Begleitchat.
