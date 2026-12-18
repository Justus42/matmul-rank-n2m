Außerhalb der Stufen, kein Status.

# Auftrag an Claude Code (Opus, Effort medium): Rechentest Kurvenschema für ⟨3,2,m⟩ mit fünf Blättern

**Repo:** github.com/Justus42/matmul-rank-n2m. Arbeite auf einem eigenen Zweig von `main`. Liefere einen Bericht `erkundung/moonshots/astra-konstruktion/opus-kurvenschema-32m.md` und die Programme in einem Ordner `erkundung/moonshots/astra-konstruktion/kurvenschema-32m/`. Öffne einen Pull Request an `main`. Der Titel nennt Gegenstand, keine Zahlen und keine Urteile. Keine Subagenten, keine Fremdmodell-Anfragen. Rechenblöcke höchstens 30 Minuten.

**Lies:** `erkundung/moonshots/claude/fable-zweiter-term.md` §§3–5 und §7. Zum Vergleich `erkundung/moonshots/openrouter/astra-steigung-n2m.md` §1: Astras Produktregel ist der Fall vieler Variablen.

**Das Problem.** Gesucht sind für n = 3, p = 2 und N = 5 Blätter c = 1, …, 5:
- Polynome x^c_jk(t) ∈ K[t] vom Grad ≤ g, für j ≤ 3, k ≤ 2;
- Differentialoperatoren W_ic (i ≤ 3) und V_ck (k ≤ 2) mit polynomialen Koeffizienten, Ordnung ≤ ω und Koeffizientengrad ≤ h.

Sie sollen als Operatoren auf K[t] erfüllen:

  Σ_c W_ic ∘ x^c_jk ∘ V_ck′ = δ_ij · δ_kk′  für alle i, j ≤ 3 und k, k′ ≤ 2.

Hier ist x^c_jk die Multiplikation mit dem Polynom. Das sind 36 Operatorgleichungen. Rechne in der Weyl-Algebra mit Normalordnung (∂t = t∂ + 1), über ℚ oder modulo einer großen Primzahl.

Fables Termzählung (§3): Eine Lösung gäbe R(⟨3,2,m⟩) ≤ 5m + O(1). Bei ⟨3,2⟩ widerspricht das keiner Untergrenze, die Steigung ist dort höchstens 54/11 < 5. Der Test prüft also nur, ob es solche Schemata überhaupt gibt.

**Vorgehen (Vorschlag, freie Hand).**
1. **Kontrollen:**
   - N = 6 mit konstanten Blättern x^c = E_jk und Operatoren der Ordnung 0, also die Schulmethode. Muss lösbar sein.
   - Die Produktregel ∂ ∘ t − t ∘ ∂ = 1 als Baustein.
2. **Suche bei N = 5, aufsteigend nach Kosten:** (ω, g, h) = (1,1,0), (1,1,1), (1,2,1), (2,1,1), (2,2,2), danach nach Ermessen. Die Gleichungen sind in jedem der drei Blöcke W, x, V einzeln linear. Geeignete Wege sind abwechselnde lineare Lösungen, Gröbner-Basen für die kleinsten Fälle, Newton bzw. Levenberg–Marquardt über ℝ mit anschließender Rationalisierung, oder Zufallsstarts modulo p.
3. **Fables Aussage K2 beachten (§4.2):** Bei erster Ordnung und N < np müssen die Blattpunkte x^1(t), …, x^5(t) über K(t) linear abhängig sein. Wenn das hilft, nimm es als Nebenbedingung oder Parametrisierung auf. Wenn deine Rechnungen K2 widersprechen, melde das ausdrücklich.
4. **Bei einer Lösung:**
   - Prüfe sie exakt, symbolisch oder über ℚ.
   - Baue für zwei oder drei kleine m die explizite Zerlegung nach Fables Termzählung, Auswertung an Punkten und Interpolation.
   - Prüfe sie mit der vollen Brent-Identität, nenne die Termzahl und vergleiche mit 5m + (Konstante).

**Abbruch.** Nach einer verifizierten Lösung oder wenn die genannten Ansatzgrößen ohne Lösung durchsucht sind. Dokumentiere bei einem Nichtfund je Ansatz:
- Zahl der Unbekannten und Gleichungen;
- Methode und Zahl der Starts;
- bestes Residuum bzw. Rang des linearisierten Systems;
- ob ein Nichtfund für den Ansatz bewiesen ist, etwa mit Gröbner, oder nur numerisch.

**Form.** Markdown auf Deutsch mit Kurztabelle oben, Belegarten hergeleitet / übernommen (Quelle) / gerechnet / offen. Autorzeile „Claude Code (Opus)“. Keine Statuswörter.
