Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable (Claude-App): Critical Pairs und Schur-Code-Theorie für die Restprofile

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich). Lies `CLAUDE.md`.

## Ausgangslage

Der Blockbaustein unserer Untergrenzen ((KD)/(BLOCK) mit dem Mirandola–Zémor-Blockbudget) ist nach Gemini Deep Research im Kern lineare Kneser-Theorie für Schur-Produkte von Codes. Diese Theorie kann mehr als das, was wir benutzen:
- Mirandola–Zémor (arXiv:1501.06419) klassifizieren auch Gleichheits- und Beinahe-Gleichheitsfälle („critical pairs“), mit Projektor-Blockzerlegung (Lemma 2.7) und Product-MDS-Paaren (Prop. 5.6);
- Bachoc–Serra–Zémor (arXiv:1510.01354) geben eine charakteristikfreie Fassung mit Sättigung und H(X) = H(X*);
- Couvreur–Márquez-Corbella–Pellikaan (arXiv:1409.8220) haben Konduktoren Cond(A, B) = (A ∗ B^⊥)^⊥ und iterierte Hüllen.

Unsere Restprofile hängen genau an straffen Rändern (Δ = 0 und Δ = 1, Gleichheit im Blockbudget). Dot warnt: Die Klassifikation hilft erst, wenn ihre Voraussetzungen für unser Profil nachgewiesen sind.

## Lies

- `erkundung/literatur/gemini-dr-methodenherkunft-notiz.md` und, nach Bedarf, `gemini-dr-methodenherkunft.pdf`
- Rahmen: `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1 ((KD), (BLOCK), (K-DG)), `erkundung/format-npm/chatgpt-mehrschnitt-delta-eins.md` §§1–3
- Offene Ränder:
  - ⟨3,3,m⟩ ≥ 6m + 3 ab 16: `erkundung/format-npm/chatgpt-333-schwelle-16.md`, `chatgpt-333-unter-28.md`, `opus-gegenlesung-333-schwelle.md`; offen unter 16, mit dem Randfall m = 15, Δ = 0, t = 5, j = 21;
  - kleine m in L1 und L3 (⟨4,3,m⟩ und ⟨5,3,m⟩): `erkundung/format-npm/begleitchat-lesenotiz-stapleton-buendelung-potential.md`, Nachträge ab 17.12., 18:45.

## Aufgabe

Schau, ob die Critical-Pair-Theorie oder die Konduktoren unsere straffen Ränder schließen oder verschieben können. Du hast freie Hand beim Weg. Wichtig ist vor allem, ob unsere Paare (𝒜, D^∨) bzw. (𝒜, B) die Voraussetzungen der Klassifikation erfüllen, und wenn nicht, welche Abschwächung trägt. Ein ehrliches „passt nicht, weil …“ ist ein brauchbares Ergebnis.

## Rahmen

- Kein Lean, keine bezahlten Anfragen.
- Neue Behauptungen so genau, dass ein anderes Modell sie gezielt prüfen kann.
- Gescheiterte Ansätze in einem eigenen Abschnitt.

## Form

Liefere einen Bericht als Markdown-Datei, `erkundung/format-npm/fable-critical-pairs.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang höchstens fünf Kernaussagen mit Belegart („hergeleitet“, „übernommen (Quelle)“, „vermutet“, „gerechnet“, „offen“). Nenne den Lesestand (Commit von `main`).
