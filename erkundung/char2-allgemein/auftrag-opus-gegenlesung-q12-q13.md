Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): Gegenlesung der Geradenträgerformel Q12 und der Folge Q13

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit im Bericht.

Du bist Leser, nicht Autor. Du bekommst kein erwünschtes Ergebnis.

## Gegenstand

`erkundung/char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md` (ChatGPT), §3 „Reichweite des Quotientenrahmens und Geradenträger“:
- **Q12:** die Geradenträgerformel S_η ≅ {L̄ : R̄_form L̄ = 0}, auch für η = L₀;
- **Q13:** die lokale Folge dim X_P − dim D_P ≤ #{ω : P ∈ L_ω, η(a_ω) ≠ 0} + dim S_η.

Dazu die Stelle, an der beide eingehen: `erkundung/char2-allgemein/opus-a10-g1.md`, Lemma Q und Satz 4 (§§1, 3, 5). Opus führt Q12 und Q13 dort in §10 als nicht gegengelesene Eingänge.

Die übrigen Abschnitte des Berichts und die Vorgänger liest du nur, soweit §3 darauf verweist.

## Urteile getrennt je Punkt

1. **Q12:** Stimmt die Identifikation von S_η mit dem Raum der linearen Koeffizienten, die R̄_form annullieren? Prüfe besonders den Fall η = L₀, auf dem die Ergänzungsform verschwindet.
2. **Q13:** Folgt die lokale Ungleichung aus Q12 und den genannten Eingängen?
3. **Verwendung:** Benutzt `opus-a10-g1.md` Q12 und Q13 in Lemma Q und Satz 4 so, wie §3 sie hergibt? Wird eine Voraussetzung stillschweigend angenommen, etwa zur Lage von η oder zur Charakteristik?

**Abbruchregel:** Ein Fehler in einem Punkt beendet nur diesen Punkt. Keine Reparatur. Kleine Kontrollrechnungen sind erlaubt, höchstens ein Rechenblock von 30 Minuten.

## Form

- Ergebnisdatei `erkundung/char2-allgemein/opus-gegenlesung-q12-q13.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt: trägt / trägt mit Lücke (welche) / trägt nicht (warum).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Fremdmodelle, keine Subagenten.
