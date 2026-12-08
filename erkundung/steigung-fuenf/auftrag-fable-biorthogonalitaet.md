Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Fable: Was erzwingt die Biorthogonalität jenseits der Summenräume?

Modell: `claude-fable-5-2` über die Bridge (`ask_claude`, Batch), Denkstufe high, Ausgabe bis 128.000 Tokens. Dateien aus dem Repo `Justus42/matmul-rank-n2m`, Zweig `main`. Antwort als `erkundung/steigung-fuenf/claude/fable-biorthogonalitaet.md`. Bezahlt; nur nach Freigabe der konkreten Anfrage durch Justus. Danach Gegenlesung durch ein Nicht-Claude-Modell.

## Prompt

Du arbeitest an einem Forschungsprojekt zu unteren Schranken für den Tensorrang R_K(⟨3,2,m⟩). Die Begleitdatei `begleitdatei-konik-rahmen.md` fasst Problem, Begriffe und gescheiterte Wege zusammen; lies sie zuerst. Die übrigen Dateien sind die Quellen dazu. Alles ist ungeprüfte Prosa verschiedener Modelle; nenne jede Stelle, auf der du aufbaust.

**Lage.** Bei Δ_A = 0 ist ein Verfahren ein exakter Blockkern plus ein Konik-Rahmen. Kandidat K₀: Ein Rahmen erzwingt ℓ ≤ m. Aus den Blockgleichungen allein folgt das nicht (Kern m = 24, ℓ = 25 über F₂). Lineare Tests sind leer. Zwei Wege sind festgefahren:
- Ob der Kern m = 24 über F₄ einen Rahmen trägt, ist rechnerisch ohne strukturelle Aussage nicht zu entscheiden.
- Die Lokalisierung eines Rahmens auf direkten Summen fehlt am Lemma (LR).

Beide hängen an derselben Frage: Welche Information steckt in (iii) beziehungsweise (KR), die keine Funktion der Summenräume ist, und wie wird sie zu einer Ungleichung, die mit m skaliert?

**Ein Ziel.** Finde einen Mechanismus, der aus (i) bis (iii) und (KR) eine skalierende Schranke macht. Im besten Fall K₀ (ℓ ≤ m bei Δ_A = 0); sonst ℓ ≤ (1 + δ)m mit explizitem δ < 1/24 bei Δ_A = 0, oder eine Kappe ℓ ≤ m + cΔ_A mit c < 7/6.

Zwei Teilfragen:

1. **Mechanismus.** Nenne bis zu drei Kandidaten. Jeder soll eine Größe angeben, die (KR) über alle benutzten y-Punkte zusammen kontrolliert. Mögliche Rohstoffe: die quadratische Abhängigkeit von W_y in y, die Kronecker-Form des Büschels Λ_y, die Teilbarkeit der Minoren des Ω-Netzes, die Projektoren Q_i aus der Lokalisierung, Polynomidentitäten in y statt Auswertung an einzelnen Punkten.
   - Jeder Kandidat muss am F₂-Kern m = ℓ = 6 und an Hopcroft–Kerr-Verfahren (ℓ = m) verträglich sein.
   - Er muss erklären, warum er am Kern m = 24, ℓ = 25 über hinreichend großen Körpern greift oder nicht greift.
   - Er muss sagen, wo |K| eingeht.
2. **Ausarbeitung.** Arbeite den stärksten Kandidaten so weit aus, dass entweder eine Beweisskizze für K₀ (oder die schwächere Form) entsteht, oder (LR) für die Blocksumme folgt, oder ein Hindernis mit genau fehlendem Satz.

**Abbruchregel.** Schließt Teilfrage 2 nicht in wenigen Schritten, liefere die Kandidaten aus Teilfrage 1 mit dem genauen Zwischenstand und, falls eine endliche Rechnung den besten Kandidaten prüfen könnte, deren genaue Formulierung. Keine neuen LP-Zeilen, keine Kleinfall-Listen, keine numerische Suche, keine Wiederholung der Wege aus Begleitdatei §5.

**Form.** Deutsch. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden. Am Anfang ein Urteil in drei Sätzen. Charakteristik 2 und |K| markieren, wo sie eingehen. Höchstens etwa 10 Seiten. **Beginne mit dem Schreiben der Antwort, bevor du lange nachdenkst, und schreibe einen Zwischenstand, wenn ein Weg nicht schließt.**

## Dateien

- `erkundung/steigung-fuenf/begleitdatei-konik-rahmen.md`
- `erkundung/steigung-fuenf/claude/fable-rang-zwei-kosten.md`
- `erkundung/steigung-fuenf/chatgpt-gegenlesung-fable-rang-zwei.md`
- `erkundung/steigung-fuenf/claudecode-kern-24-f4.md`
- `erkundung/steigung-fuenf/chatgpt-rahmen-lokalisierung.md`
- `versuche/V-C1-kompression-zusammenlegen.md`
