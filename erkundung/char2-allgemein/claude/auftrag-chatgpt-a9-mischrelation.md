Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Mischrelations-Ranglemma bei A₉, ρ ≤ 2

Ergebnis als neue Datei `chatgpt-a9-mischrelation.md`; Justus legt sie unter `erkundung/char2-allgemein/claude/` ab. Am besten im Chat von `chatgpt-a9-f12-pol.md`. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit. Liegt `opus-gegenlesung-a9-f12-pol.md` noch nicht auf `main`, lies sie vom Zweig `claude/gegenlesung-a9-f12-pol-etq5la`.

## Lage

**übernommen (Quelle)** —
- Dein Bericht `chatgpt-a9-f12-pol.md` (FP): Bei ρ ≤ 2 gilt r ≤ 7, die Paare aus Λ sind unabhängig, und R → F^{Ω∖Λ} ist injektiv (FP9). Ersatzformen (FP13), (FP14) und das exakte System (FP18). Offen ist das Mischrelations-Ranglemma aus deinem §4.
- Opus-Gegenlesung `opus-gegenlesung-a9-f12-pol.md`: Alle fünf Kontrollpunkte tragen. Zu übernehmen sind:
  - (FP7) direkt durch Auswerten von (FP2) bei β₀;
  - für (FP6) der Satz, dass ein Knoten auf keiner Geraden aus S Zielpunkt ist;
  - (FP9) über den Übergang zu einer minimalen Teilrelation;
  - (FP18) direkt aus den Liftidentitäten, ohne Kürzen durch M_P;
  - (F12-pol) und die Paarrelation sind in beiden Richtungen gleichwertig.
  Ferner: ρ ≤ 2 geht nur über dim 𝒞 ≤ 2 ein.
- DQ §3 (Tabelle, (C13)) ist von Claude Code gegengelesen und trägt; (C14) mit Korrektur.

## Ein Ziel

**Beweise das Mischrelations-Ranglemma bei ρ ≤ 2,** oder liefere den genau fehlenden Satz. Gezeigt werden soll: Mit den echten Blockdaten lässt (FP18) einen Raum zulässiger äußerer Koeffiziententupel der Dimension höchstens zwei zu, im Widerspruch zu dim R = 3. Eine andere mit dim R = 3 unverträgliche notwendige Bedingung genügt ebenso.

Zwei Teilfragen:

1. **r = 7.** Dann ist R → F^{Ω∖Λ} ein Isomorphismus, und zu jeder der drei äußeren Geraden L₀ gibt es eine Einheitsrelation. Schließe für eine geeignete L₀ die Einheitsrelation aus, getrennt nach dem Typ von L₀ (reguläre defekte Gerade, defekte oder nichtdefekte Ausnahmegerade). Kern der Lücke ist die Steuerung der unmarkierten Komponenten z_{L₀,P} und ihrer Kopplung an K. Nutze (FP16) und die Faktoren aus (FP13), (FP14).
2. **r ≤ 6.** Nur wenn Teilfrage 1 schließt: Zeige mit demselben Werkzeug, dass die zulässigen äußeren Tupel einen Raum der Dimension kleiner als drei bilden.

**Abbruchregel:** Schließt Teilfrage 1 nicht, höre dort auf. Liefere dann den Zwischenstand und den genau fehlenden Satz. Nenne außerdem den kleinsten Teilfall nach Typ von L₀, t und ρ, an dem er scheitert. Keine Profil-für-Profil-Arbeit, kein Angriff auf ρ = 3, keine Rechnung. Wird ein endliches System sichtbar, das eine Rechnung entscheiden könnte, schreibe es nur auf; gerechnet wird es anderswo.

## Lies

- `CLAUDE.md`
- `erkundung/char2-allgemein/claude/chatgpt-a9-f12-pol.md` (ganz)
- `erkundung/char2-allgemein/claude/opus-gegenlesung-a9-f12-pol.md` (Übersicht, §1 bis §5)
- `erkundung/char2-allgemein/chatgpt-a9-uomega7-defektgerade.md` §3 bis §6
- bei Bedarf: `erkundung/char2-allgemein/claude/fable-a9-einheitlicher-hebel.md`, `erkundung/char2-allgemein/claude/chatgpt-gegenlesung-fable-a9-hebel.md`, `erkundung/char2-allgemein/claude/chatgpt-a9-korang-vier.md` §1

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `pruefvermerke/`, `erkundung/lage-n2m.md`, die Übergaben.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**. Die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil in drei Sätzen.
- Charakteristik-2-Stellen markieren.
- Höchstens etwa 8 Seiten.
