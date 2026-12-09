Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: A₉ bei ρ = 3, sieben Λ-Geraden, zwei defekte und eine Ausnahmegerade

Ergebnis als neue Datei `chatgpt-a9-zwei-defekte-eine-ausnahme.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-gegenlesung-a9-sd6.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** —
- Bei ρ = 3 sind (7,1,2), (6,2,2) (Kostenrechnung SZ5 bis SZ8, von Opus gegengelesen) und (7,3,0) (Reduktion auf SD6 in `chatgpt-a9-sieben-zwei-defekte.md`, von Opus gegengelesen; SD6 leer nach `claudecode-a9-sd6-system.md` §2.2, von dir gegengelesen) ausgeschlossen, unter den übernommenen Eingängen. Mit r = 7 bleibt (7,2,1).
- **Deine Gegenlesung `chatgpt-gegenlesung-a9-sd6.md` §2:** Der lokale Widerspruch GS1 bis GS6 braucht nur zwei Λ-Geraden mit D⁺ = ⟨k, w₁, w₂⟩, die Auswertungen SD7 und eine Defekt-Einheitsrelation; die gibt es bei (7,2,1). Es fehlt die Reduktion auf diese Form, weil SZD §1.1 benutzt, dass jeder Block auf einer defekten Geraden von einer Λ-Geraden markiert ist; das gilt mit einer Ausnahmegeraden E nicht mehr. Die Ausnahme-Einheitsrelation kann die Defekt-Einheitsrelation im letzten Schritt nicht ersetzen (GS7).
- Bekannt zu E: nichtdefekt, kostet acht Blockdimensionen, trägt höchstens zwei Markierungen (DQ §3); ein Zweierblock ist für jede Gerade durch ihn markiert, defekte Geraden laufen bei ρ = 3 nur durch unmarkierte Einerblöcke.

## Ein Ziel

**Schließe (7,2,1) bei ρ = 3 aus, oder nenne genau, woran es scheitert.** Zwei Teilfragen:

1. **Reduktion.** Baue SZD §1.1 bis §1.4 für zwei defekte Geraden H₁, H₂ und eine Ausnahmegerade E nach: die sieben übertragenen Richtungen auf jedem H_j (Blöcke auf H_j ∩ E können von E statt von einer Λ-Geraden belegt sein), der zweidimensionale Schnitt mit U_{H_j} und J, die Kerntypen p_H, der Aktivitätsfilter, die Fallreduktion. Ziel ist SD6/SD7 in algebraischer Form (J = ⟨w_{L₁}, w_{L₂}⟩, zwei Auswertungen α₁ ≠ α₂ mit K₂(α_i) ∈ F^× w_{L_i}); danach greift GS1 bis GS6 mit einer Defekt-Einheitsrelation. Die Kostenrechnung von E (acht Dimensionen, Außenbudget neun) darf und soll mitbenutzt werden.
2. **Reichweite.** Nur wenn Teilfrage 1 schließt: Welche Teile der Herleitung (Übertrag auf eine defekte Gerade, Kerntypen, GS1 bis GS6) bleiben bei r ≤ 6 verwendbar, wo V∞ = Fk ⊕ ⟨w_L⟩ nicht mehr gilt? Eine kurze Liste genügt.

**Abbruchregel:** Schließt Teilfrage 1 nicht, höre dort auf. Liefere dann den Zwischenstand, den genau fehlenden Satz und den kleinsten Teilfall (etwa nach der Lage von E zu H₁, H₂ oder nach den d_{H_j}). Keine Profil-für-Profil-Arbeit, keine Rechnung; ein endliches System nur aufschreiben.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-a9-sd6.md` (ganz)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-zwei-defekte.md` (ganz)
- `erkundung/char2-allgemein/claude/claudecode-a9-sd6-system.md` §2.2
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-sieben-zwei-defekte.md` (Übersicht, §1, §5)
- `erkundung/char2-allgemein/claude/chatgpt-a9-sieben-eins-zwei.md` §1
- `erkundung/char2-allgemein/claude/chatgpt-a9-rho3-ersatz.md` §1 bis §3
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §2 bis §5

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 6 Seiten.
