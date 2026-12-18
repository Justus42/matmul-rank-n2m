Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Gegenlesung Körperabstand über F_q

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere genau eine Datei, `erkundung/moonshots/astra-konstruktion/opus-gegenlesung-koerperabstand.md`, und öffne einen Pull Request an `main`. Der Titel nennt Gegenstand, keine Zahlen und keine Urteile. Keine Subagenten, keine Fremdmodell-Anfragen.

**Gegenstand.** Zwei Berichte von ChatGPT:
- `erkundung/n2n/chatgpt-koerperabstand-52m-f2.md`: R_{F₂}(⟨5,2,m⟩) ≥ ⌈441m/62⌉;
- `erkundung/moonshots/astra-konstruktion/chatgpt-koerperabstand-allgemein.md`: untere Steigung n + 2 + c_n(q) über F_q für n ≥ 5, eigener Schritt für n = 4, Transfer auf alle p ≥ 2.

**Eingänge, die du nicht neu prüfen musst** (als übernommen kennzeichnen): Yangs Gleichung (2) und Lemmata 10 und 11 (arXiv:2609.14393v3, §4; Nachlese in `erkundung/moonshots/gemini-app-yang-rkl.md`); die Substitution R(n,p,m) ≥ R(n,p−1,m) + m (`chatgpt-literaturwache-konstruktion.md` §4.2); die Spektralschranke `erkundung/n2n/chatgpt-produktvariante.md` (gegengelesen).

**Prüfpunkte.**
1. Schnitt mit Nullkoordinaten: Wahl von x bzw. der inneren Zeile (1, z), Injektivität der f_v, Wahl von I, die Schranke rk F_v ≥ |Z_v| und die Mittelung über F_q-Richtungen. Wird für den Stern derselbe Basispunkt v₀ und dasselbe J benutzt?
2. Yang Lemma 13 mit korrigiertem Sternraum Γ (erste Zeile und erste Spalte): dim H(Γ) = (n−2)ρ + δ, die Projektion modulo S und h − l ≥ (n−3)ρ + (n−5)(l−ρ)/2 + δ. Gilt das auch in Charakteristik 2 mit Nulldiagonale? Trifft der Hinweis auf den Druckfehler in Yangs Lemma 13 zu?
3. n = 4: κ ≤ 2δ, κ ≤ t, die zwei unabhängigen Relationen im Additionskern, Rang von F_w E_u auf D höchstens t/2, die Rückkehrrechnung über das Nullprodukt der T_u mit den beiden kostenfreien Schlussfaktoren, Endkette bis 4/(27(q² + q) − 1).
4. Transfer auf p ≥ 2 und auf c_{max(n,p)}.
5. Gibt es eine Stelle, an der stillschweigend Minimalität, starke Normalisierung oder ein unendlicher Grundkörper benutzt wird, wo nur F_q vorliegt?

Rechne, wo es billig geht, an kleinen Zufallsbeispielen nach, etwa die Rangaussagen in Prüfpunkt 2 an zufälligen Matrizen über GF(2) und GF(3). Legen Programme als Anhang in den Bericht.

**Abbruch.** Wenn die fünf Prüfpunkte beurteilt sind. Urteil je Punkt: trägt / trägt mit Reparatur / Lücke, jeweils mit einem Satz Begründung.

**Form.** Markdown auf Deutsch, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen, Kurztabelle oben. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
