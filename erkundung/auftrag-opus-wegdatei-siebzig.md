Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Wegdatei für R₂(⟨3,2,14⟩) ≥ 70

Auftragsnummer: `opus-wegdatei-siebzig`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Keine Subagenten, keine Fremdmodelle.

## Zweck

Nach `erkundung/lage-siebzig.md` und den Berichten vom 31.12. ist jeder Zweig für die 70 bedingt geschlossen. Zuletzt: H6 bei u = 1 (`chatgpt-f2-h6-u-eins.md`, gegengelesen #2235) und die Reparatur der 14.8-Lücke (`chatgpt-f2-14-8-luecke.md`, Gegenlesung `opus-gegenlesung-14-8-luecke` läuft parallel; führe sie als offen, wenn sie noch nicht zurück ist).

Für einen Palomar-Eintrag und die Lean-Planung braucht Justus einen einzigen Weg: jedes Blatt mit genau einer tragenden Fundstelle, und eine vollständige Liste dessen, worauf dieser Weg steht.

## Inhalt

1. **Baum** wie in `lage-siebzig.md` §1, aber je Blatt **genau eine** tragende Fundstelle (Datei und Abschnitt) mit Marke: gegengelesen durch X (#PR), nur gerechnet, nur Prosa, Lean-E, Lit. Doppelte Wege nur in einer Fußnote.
2. **Eingangsliste:** jede Voraussetzung, auf der ein Blatt steht, rekursiv bis zu (IH₁₄), Lemma S, B-Nummern und Literatur. Je Eingang die Marke. Besonders die von Opus in `opus-gegenlesung-h6-u-eins.md` (Gesamturteil) genannten ungelesenen Eingänge und die Beleggrenze in `chatgpt-f2-14-8-luecke.md` §5.
3. **Restliste:** alle Eingänge ohne Gegenlesung, nach Gewicht sortiert (wie viele Blätter stehen darauf), je mit Vorschlag für den Gegenleser aus einer anderen Modellfamilie als der Autor.
4. **Lean-Zuschnitt:** welche Blätter und Eingänge sich als allgemeine Sätze formalisieren lassen (z. B. N12, S14, LQΩ, Sätze A2, P), welche als endliche Zertifikate. Nur Zuordnung, keine Zeitschätzung über `lean-machbarkeit/opus-f2-lean-plan.md` hinaus.

## Form

- Datei `erkundung/weg-siebzig.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, zweite Zeile Stand und Lesestand.
- Keine neue Mathematik, keine Urteile über Richtigkeit, keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben.
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
