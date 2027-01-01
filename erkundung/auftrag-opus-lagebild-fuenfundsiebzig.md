Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Lagebild für m = 15 über F₂ (75 oder 74)

Auftragsnummer: `opus-lagebild-fuenfundsiebzig`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Keine Subagenten, keine Fremdmodelle, keine Rechenblöcke nötig.

## Zweck

Bekannt ist 74 ≤ R₂(⟨3,2,15⟩) ≤ 75 über F₂ (`stand.yml`, `r-3215`). Über Körpern mit mindestens drei Elementen ist der Wert 74 (`r-3215-k3`). Offen ist also, ob es einen binären 74er gibt.

Justus hat am 01.01.2027 entschieden: Die 70 wird zuerst formalisiert, die Forschung an m = 15 läuft parallel. Für m = 15 gibt es seit dem 20.12. viele Einzelberichte (Lage, Quotientenlemma, Qp/Qm/R3h-Zeilen, u = 3, u = 4, B23-Rand, s_k = 1, Kernkosets) und ein Lagebild von Antigravity. Inzwischen ist aber der Weg zur 70 fertig, mit neuen Werkzeugen. Justus und der Begleitchat brauchen eine Liste, die in fünf Minuten zu lesen ist: **Was steht für m = 15 noch aus, in beide Richtungen?**

## Inhalt

1. **Untere Seite (kein binärer 74er), Baum der Fälle:** jeder Zweig bis zu seinem letzten Ausschluss, mit Fundstelle und Marke. Marken: gegengelesen durch X (#PR), nur gerechnet (vom Begleitchat nachgelaufen), nur Prosa, Lean in der Erkundung. Gleiche `antigravity-m15-lagebild.md` mit den später abgelegten Berichten ab und nenne, was seitdem gefallen ist.
2. **Offene Zweige:** jeder Zweig ohne Ausschluss, mit der letzten Hängestelle und dem zuletzt dazu abgelegten Bericht. Dazu gehören mindestens 15.3 bei θ = 1 Rest 2 (273 Paletten nach `chatgpt-m15-kernkosets.md`), 15.3 bei θ ≥ 2 und die offenen Zeilen von 15.9 und 15.10.
3. **Eingänge:** Wo steht ein Ausschluss auf der 70 oder auf R₂(k) = 5k für kleinere k? Wo auf einem Eingang, der weder gegengelesen noch gerechnet ist?
4. **Übertrag vom Weg zur 70:** Welche Werkzeuge aus `erkundung/weg-siebzig.md` und den Astra-Hebeln (`f2-astra-lean-kuerzung`, gegengelesen in #2260) greifen bei m = 15 wörtlich, welche brauchen eine neue Zahl, welche fallen weg? Dazu gehören J9 binär, die starke Induktion mit `lemmaS`, die einfachen Träger für H6, die φ-Räume und der Teilsatz mit seiner Grenze κ₀ = m − 3. Nenne Zweige, die damit neu angreifbar sind.
5. **Obere Seite (ein binärer 74er):** Stand der Suche (`erkundung/moonshots/3215-binaer/`: Schnitte der 79er, die 13 offenen Fenster der Dimension 5, Rangsättigung, MergeShared). Welche Bedingungen muss ein binärer 74er nach den bisherigen Ausschlüssen erfüllen (Profil, θ, k_H, Zeilen)? Reichen sie für eine gezielte Suche?
6. **Höchstens fünf nächste Aufträge**, die m = 15 am meisten voranbringen, je mit Modellvorschlag. Sag dazu, ob einer davon der oberen Seite gelten sollte.

Lies, was du brauchst: `erkundung/begleitchat-uebergabe.md`, `erkundung/stand.yml`, `erkundung/lage-siebzig.md` (Vorbild für die Form), `erkundung/weg-siebzig.md`, die Berichte unter `erkundung/char2-allgemein/` (Namen mit `m15`) und `erkundung/moonshots/`. Wo zwei Quellen sich widersprechen, nenne beide.

## Form

- Datei `erkundung/lage-fuenfundsiebzig.md`, höchstens etwa vier Seiten. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, zweite Zeile Stand und Lesestand (Commit).
- Keine neue Mathematik, keine Urteile über Richtigkeit, keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
