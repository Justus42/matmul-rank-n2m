Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning hoch): Yangs Lemmata 10 und 11 und ihre Verwendung

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: aktueller `main`; nenne den Commit.

## Hintergrund

Zwei bedingte Steigungsaussagen für ⟨4,2,m⟩ stützen sich auf ein Budget, das aus Yangs Arbeit übernommen ist: (ZW) in `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` und Astras 2m ≤ 31e + 12b₂ in `erkundung/codex-astra-bruecke.md`. Die Opus-Gegenlesungen sagen, dass im Projekt niemand Yangs Lemmata 10 und 11 gelesen hat. Es geht um diese Stelle:

- `erkundung/n2n/chatgpt-produktvariante.md`, Gleichung (3): (n − 1)e ≥ h − l, „Yangs Lemma 10, Gleichung (1)“; dazu die Folgerung (11) in derselben Datei, τ + 2δ ≤ 6e bei n = 4.

## Lies nur

- Jason Yang, „New lower bounds on tensor rank of (n,2,m) matrix multiplication with GPT-6“, arXiv:2609.14393v3: Lemmata 10 und 11 mit allem, was ihre Beweise brauchen (Definitionen, Normalform)
- `erkundung/n2n/chatgpt-produktvariante.md` §§1–2 und die Herleitung von (11)
- zum Vergleich `erkundung/n2n/antigravity-gegenlesung-gleichheitsfamilie.md` §1 (dort wurde das Budget 3m + h ≤ l + 3 dim Q ohne Längenannahme neu hergeleitet)

Lies keine Datei, deren Name mit `opus-` oder `begleitchat-` beginnt.

## Fragen

1. Gelten Yangs Lemmata 10 und 11 über jedem Körper, Charakteristik 2 eingeschlossen? Gibt es eine Annahme an die Länge oder an m?
2. Folgt Gleichung (3) der Produktvariante genau aus Lemma 10 (1), in derselben Normalform und mit denselben Größen e, h, l? Ist (3) bei n = 4 dasselbe wie das Budget in `antigravity-gegenlesung-gleichheitsfamilie.md` §1?
3. Wo genau geht Lemma 11 ein, und trägt die Folgerung (11), τ + 2δ ≤ 6e?

## Abbruchregel

Ein Durchgang. Kein Lean-Build.

## Form

Schreibe `erkundung/n2n/antigravity-yang-lemmata-10-11.md` selbst ins Repo, auf einem eigenen Branch von `main`, und öffne einen Pull Request an `main` (Titel ohne Urteil). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Je Frage ein Urteil (trägt / trägt mit Reparatur / trägt nicht) und die erste Lücke. Keine anderen Dateien ändern.
