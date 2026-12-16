Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung der Lemma-Vorschläge aus Fables Methodenradar (m = 6, 7)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 14, 15).

## Gegenstand

`erkundung/radar/fable-schur-stabilitaet.md` (Fable), §6 und §7.1. Dort stehen zwei Lemma-Vorschläge gegen die Gruppe „Kette ohne K7-Ende“ bei ⟨4,2,6⟩ und ⟨4,2,7⟩:
- MAC-K (Macaulay am Kettenende);
- VOS-W (Vosper für W);
- dazu das Kettenlemma K∞.

Grundlage sind `erkundung/n2n/chatgpt-4212-rest.md` (Normalform, K7, W, Kette E_i) und die Vorsortierung `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md` mit ihrem Programm (`chain(m, P, kappa)`, `opus-vorsortierung-4m-m6-m7/ausgabe.txt`). Die Lesenotiz des Begleitchats steht in `erkundung/radar/begleitchat-lesenotiz-schur-stabilitaet.md`.

## Fragen

1. **Tragen K∞, MAC-K und VOS-W?** Jeweils mit Urteil: trägt, trägt mit Reparatur oder trägt nicht. Prüfe besonders die Stellen aus Fables §8:
   - Lemma A, Schritt 2: P ⊆ A³b + A·(Komplement) und die Kodimensionszählung in E₀;
   - Lemma B, Schritte 3 und 4: a₁ ∈ A_S und a₁ ≠ 0, 1 ∈ A;
   - in der Anwendung auf [8,5,3] der Fall N_τ ≤ 8;
   - ob die Voraussetzungen dim E₀/B = 1, R3 scharf, KL bzw. SL-Gerade und κ = 2 an den betroffenen Zuständen wirklich vorliegen.

   Die Verschärfungen über Gotzmann braucht keine der Anwendungen. Prüfe sie nur, wenn es billig ist.
2. **Welche Zustände fallen?** Gleiche Fables Tabelle in §5.1 (Profil, Kette, l, Zeilen, Zweig c′) am Programm und an `ausgabe.txt` ab. Gehe dabei der Unstimmigkeit beim Profil (4,7,11,1,1) bei m = 6 nach (Prosa Zeile 256 gegen Programmausgabe κ = 1). Gib danach die Tabelle der offenen Zustände bei m = 6 und m = 7 neu an. Ausgangsstand sind 66 bzw. 31 offene Zustände, bei m = 6 zusätzlich Astra s0 (#1366).
3. **Nebenfund, nur kurz.** Gehen W⁺ (§7.4) oder V-B4 (§7.3) über das Bekannte hinaus? Schließen sie bei m = 6, 7 sonst noch etwas?

## Regeln

- Rechne mit dem vorhandenen Programm, wo das geht. Rechenblöcke höchstens 30 Minuten.
- Keine Fremdmodelle, keine Subagenten.
- Scheitert ein Lemma, lege eine Datei unter `versuche/` an.

## Form

Bericht `erkundung/n2n/opus-gegenlesung-fable-schur.md`, erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Kennzeichne, was hergeleitet, übernommen, vermutet oder offen ist. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
