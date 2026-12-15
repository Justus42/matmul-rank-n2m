Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (explorativer Moonshot): ⟨4,2,10⟩ ganz schließen — 63 oder 64?

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich, nur lesen). Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn.

## Lage

- **Unten:** R_K(⟨4,2,10⟩) ≥ 63 über jedem Körper. Die Kette (22 Glieder) steht in `erkundung/n2n/opus-kette-4210-63.md`, das Schlussglied ist dein Bericht `erkundung/n2n/chatgpt-4210-rest6-kopplung.md`. Gegengelesen, aber ohne Prüfung nach Abschnitt 5 und ohne Lean.
- **Oben:** 64 bei 2 ≠ 0, nämlich ⟨4,2,10⟩ = ⟨4,2,5⟩ ⊕ ⟨4,2,5⟩ mit R(⟨4,2,5⟩) = 32 (AlphaEvolve). In Charakteristik 2 ist 65 bekannt (Hopcroft–Kerr; Quellen in `erkundung/n2n/chatgpt-moonshot-4210.md` §1).
- R = 64 hieße also: Für diese direkte Summe gilt Additivität des Rangs.

## Lies

- `erkundung/n2n/opus-kette-4210-63.md` §§0–1 (welche Glieder von der Länge abhängen)
- `erkundung/n2n/chatgpt-laenge-6m2-m10.md` §§1–2 und §5 (Profilfilter, Zählung)
- `erkundung/n2n/chatgpt-moonshot-4210.md` §§3 und 5
- `erkundung/n2n/chatgpt-4210-rest6-kopplung.md` §§2.3–2.9

## Ziel (eines)

Wie weit tragen die vorhandenen Werkzeuge bei Länge 63? Stelle den Profilfilter für r = 63 auf: Budgets, Yang-Schlupf, dim 𝒦 = 23. Zähle die Profile nach Schlupf und prüfe für jede Klasse, welche Werkzeuge der Kette sie noch ausschließen. Das sind (DS), die Sättigungsargumente, die Konduktorkette mit (W2) und (K7) und der Gleichheitsfall. Benenne genau die Klassen, an denen sie scheitern.

Wenn du unterwegs eine bessere Idee siehst, folge ihr, aber höchstens als zweiter Ansatz. Möglich ist etwa ein Argument über die direkte Summe, das jede 63er-Zerlegung in zwei Zerlegungen von ⟨4,2,5⟩ zerlegen würde, oder ein Grund, warum 63 möglich sein könnte.

## Abbruchregel

Höchstens zwei Ansätze. Ein vollständiger Profilfilter mit klar benanntem Rest ist ein gutes Ergebnis. Keine Rechnersuche nach Verfahren.

## Form

Markdown-Datei `chatgpt-4210-laenge63.md` zum Herunterladen. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Ergebnis zuerst, jeder Absatz markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“. Reproduzierbares Zählprogramm im Anhang. Am Ende die Stellen, die eine Gegenlesung prüfen sollte. Keine Repo-Änderung, keine Kontaktaufnahme, keine Einreichung.
