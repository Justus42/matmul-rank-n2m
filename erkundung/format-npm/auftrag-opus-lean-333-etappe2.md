Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): ⟨3,3,m⟩ ≥ 6m + 2 in Lean (Erkundung), Etappe 2, parallel in zwei Teilen

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

Dieser Auftrag hat **zwei Teile, A und B**. Jede Sitzung bearbeitet **genau einen** Teil; welchen, steht in der Startnachricht. Etappe 1 (`auftrag-opus-lean-333-etappe1.md`: Probe d = 2, Bilanz, Kette, (AS), Hälfte g ≤ 2) läuft gleichzeitig in einer anderen Sitzung. Hänge also nicht von ihren Dateien ab.

## Hintergrund

Quelle ist `erkundung/fable-333-plus-eins.md`, gegengelesen von Neon (`erkundung/antigravity-gegenlesung-333.md`, mit Präzisierungen zu Lemma A und B). Die Hälfte g ∈ {3,4} braucht zwei Lemmata (§5.1, §5.2), die die Zerlegung über K selbst benutzen, nicht nur den generischen Körper. Beide lassen sich **abstrakt** formulieren, getrennt vom Paket. Das spätere Zusammensetzen ist Etappe 3.

## Teil A: Lemma A (Fable §5.1, Neon Prüfpunkt 3)

Abstrakte Fassung, die du selbst festlegst. Ungefähr:
- K ist ein Körper, F eine Körpererweiterung (später k(z₁, z₂)).
- W : K^r → V ist K-linear, und seine Skalarerweiterung ist W_F.
- q : X → F^r ist F-linear mit q(x₀) = 1.
- L ⊆ im W_Fᵀ ist ein Unterraum mit q_x ⊙ L ⊆ L für alle x.

Dann gilt:
- L = ⊕_γ (im W_Fᵀ ∩ F^{I_γ}) über die Klassen gleichartiger Koordinaten;
- es gibt S₀ über K mit Wᵀ(S₀ ⊗ F) = L.

**Achtung:** Die Lagrange-Interpolation braucht ein trennendes x. Gibt es das, wenn F unendlich ist? Neon zeigt in Prüfpunkt 3, dass ein nicht konstantes x über F die K-Rationalität nicht stört.

## Teil B: Lemma B (Fable §5.2, Neon Prüfpunkte 1 und 2)

Am besten in drei abstrakten Bausteinen:
1. **Spezialisierung:** Eine Matrix über K[z₁, z₂] vom Rang ≤ t über K(z₁, z₂) hat an jeder Stelle aus K² Rang ≤ t. Das geht über das Verschwinden der Minoren. Nach Fable und Neon genügt eine Karte, mit den Punkten (1,0,0), (1,1,0), (1,0,1), (1,1,1).
2. **Spurfreie Tensoren:** Die Tensoren p′ ⊗ v mit p′v = 0 zu diesen vier Punkten spannen sl ⊂ V* ⊗ V auf, dim V = 3, in jeder Charakteristik.
3. **Spurfaktorisierung und direkte Summe** (Schritte 3 und 4): Für eine bilineare Zerlegung von ⟨3,3,m⟩ über K und einen Quotienten Q′, auf dem alle Φ_t auf sl verschwinden, gilt dim Q′ ≤ ⌊m/3⌋.

Das Ziel ist die Ungleichung (B): 3m − dim S₀ ≤ 8 t₀ + ⌊m/3⌋. Die Anbindung an R und t₀ am generischen Punkt darf als ausdrücklich formulierte Hypothese stehen bleiben; sie kommt in Etappe 3.

## Regeln

- **Ablage:** Neue Dateien unter `erkundung/format-npm/lean/paket-stapleton/`. Teil A schreibt `ThreeThreeLemmaA…lean`, Teil B `ThreeThreeLemmaB…lean`. Beide hängen ihre Zeilen am Ende von `paket-stapleton-module.txt` an, in einem eigenen Block mit Kommentar „Etappe 2A“ bzw. „Etappe 2B“.
- **Ist der andere Teil schon auf `main`,** führe vor dem Pull Request `main` in deinen Zweig ein und löse den Konflikt in der Bauliste: beide Blöcke behalten.
- Benutze nur vorhandene Dateien des Pakets und Mathlib. Ändere keine fertige Datei, außer um sie zu ergänzen.
- `module`-Kopf, höchstens 10 000 Zeilen je Datei.
- Kein `sorry`, kein `native_decide`, keine eigenen Axiome.
- Bau in Actions.
- Ändere nichts unter `lean/`.
- Keine fremden Lean-Bibliotheken.
- Höchstens zwei Sitzungsstunden. Reicht das nicht, liefere den Stand.

## Form

Bericht `erkundung/format-npm/lean/paket-stapleton/bericht-333-teil-a.md` bzw. `…-teil-b.md` mit:
- Lesestand;
- der gewählten abstrakten Aussage im Wortlaut (Lean und Prosa);
- neuen Dateien;
- `#print axioms`;
- Actions-Lauf;
- Stand;
- was Etappe 3 zum Anschluss braucht.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
