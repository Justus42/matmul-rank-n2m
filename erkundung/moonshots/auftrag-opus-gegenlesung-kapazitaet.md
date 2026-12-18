Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung von Astras Kapazitätsschranke 11r ≥ 54m für die Dreiecksbauart

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/opus-gegenlesung-kapazitaet.md`, und öffne einen Pull Request an `main`. Titel ohne Zahlen und Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Gegenstand.** `erkundung/moonshots/openrouter/astra-32m-dichte-netze.md` (Astra), §§1–5 und §8. Behauptet ist: Jeder Kern aus Dreiecksatomen mit Umleitungen und Sternbasen, der die Voraussetzungen aus §1 und §4.1 erfüllt, hat 22r ≥ 108m + 30σ + 15h + b, also 11r ≥ 54m. Für 481/98 fehlt genau ein Kernterm Kapazität (§8.3–8.4). Zum Hintergrund: `erkundung/moonshots/chatgpt-486er-produktraum.md` (Dot, Konstruktion des 486ers mit Prüfskript).

**Prüfpunkte.**
1. **§1–2, Termzählung und Gewichte:** r = n + 2j, die Spannbedingung (3), D, T, der Lösungsraum 𝒮 mit dim 𝒮 = j − n + T, die Identitäten (11)–(13).
2. **§3, der Normalenoperator Λ:** Ist (15) rk Λ ≥ 2n − 3h richtig hergeleitet? Insbesondere: Verschwindet das Funktional auf g_i ⊗ ρ_i und auf den Sternbasen wirklich, und trägt die Injektion ker Λ ↪ (K³)* ⊗ (𝒮/Z)?
3. **§4, die Kapazität:** die Klassenabgrenzung §4.1 (ist sie klar und nicht zu eng?), das Geometrie-Lemma (19), die Pivot-Ungleichung (20) und vor allem die Rangschranke (22) mit „modulo P höchstens 2 dim W_{v,L}“. Dieser Schritt ist am knappsten begründet.
4. **§5, Elimination:** (26)–(34), die Gleichheitsfamilie §5.3.
5. **Abgleich am 486er:** Erfüllt F108 (`lean/YangBounds/KernsatzEnd.lean`, über Dots `assemble`) die Voraussetzungen aus §4.1? Gilt σ = h = b = 0 und d = 27? Wird (22) bzw. (25) mit Gleichheit erreicht? Berechne, wo billig, rk Λ direkt.
6. **§8.3–8.4, kurz:** Stimmt die Zählung für 481/98 (B ≥ 1)? Ist (44) für Ausnahme-Terme plausibel begründet?

**Abbruch.** Bei der ersten Lücke in 1–4 (genau benennen, mit Reparaturvorschlag, wenn naheliegend) oder wenn alle Punkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke.

**Form.** Markdown auf Deutsch, Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Programme als Anhang. Keine Statuswörter.
