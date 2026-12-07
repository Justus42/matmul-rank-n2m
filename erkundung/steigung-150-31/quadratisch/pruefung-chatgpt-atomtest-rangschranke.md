Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPTs Atomtest der projizierten Rangschranke (9)

Gegenstand: `chatgpt-atomtest-rangschranke.md` (ChatGPT, Auftrag `../auftrag-chatgpt-atomtest-rangschranke.md`, Lesestand `main` bei `a8c9f1e`, SHA-256 der Datei beginnt mit `dc4d82d56b5b9add`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — Urteil von ChatGPT: **offen**. Der Satz „d = d_Ω = 1, g = d_Y = 0 ⇒ t_λ = 0“ ist weder hergeleitet noch widerlegt, bei keiner Charakteristik. Neu und charakteristikfrei sind:
- **(AT1b)** P(b₀c_λ j) = −P(c_λ κ(j)) für jedes j ∈ J, ohne Ableitung. Benutzt wird die dritte Brent-Inklusion b_iπ(j) ∈ K′.
- **(AT2)** φ = ψ∘K, wobei K j = τ₁j₁ + τ₂j₂ aus einer Hebung von κ(j) entsteht. Damit wird Fables Formfrage zu **(AT3)** ψ(K²H_λ) = 0, einer zweiten Iterationsstufe. Ein aktives h hätte h, Kh, K²h linear unabhängig.
- **(AT4)** Die stabilisierende Richtung a_μ (μ₁τ₁ + μ₂τ₂ = 0) erhält das ganze K″.
- **Sieben-Faser-Test (AT7):** Ist t_λ > 0, dann trägt die Ausnahmegerade mindestens sieben Fasern, auf denen 1, x, x², x³, c_λ, xc_λ, b₀c_λ linear unabhängig sind. Gezählt werden Fasern des Ausnahmeblocks und Y-Fasern auf derselben Geraden.
- **Folgerung (AT9):** Im FP5-Grad 1 liegt höchstens eine Y-Faser auf der Geraden, also braucht ein Gegenverfahren dort mindestens sechs Ω-Fasern im Ausnahmeblock. Antigravitys Drei-Faser-Block aus AG §5 entfällt für Grad 1. Im Grad 0 braucht ein Gegenverfahren mit drei Ω-Fasern mindestens vier Y-Fasern auf der Geraden.
- **Kritik an AG §5:** Aus U ∩ Z = 0 folgt nicht ohne Weiteres χ_B U ∩ χ_B Z = 0. Die dortige Begründung für U_B = 0 trägt so nicht.
- Ein lokales Testobjekt über Q (§6) zeigt, dass die sieben Zeilen allein, ohne J, π und W_out, verträglich sind. Ausdrücklich kein Gegenverfahren.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- **(AT1b):** c_iπ(j) = b_iπ(j) − a_i·b₀π(j). Beide Terme liegen in K′ bzw. a_iK′ ⊆ K″; mit κ = π − b₀j folgt die Identität.
- **(AT2):** a_iκ(j) = a_i j₀ + Σ_k a_ia_k j_k. Modulo K′ ⊕ Z ergibt das τ_i ψ(Kj)·ω, mit (AT1a) also τ_iφ(j) = τ_iψ(Kj). Schlüssig.
- **(AT4):** a_i K′ ⊆ JP₂ = K″ wegen K′ = S = JP₁, a_i Z ⊆ K″, und P(a_μ ω) = 0 nach Wahl von μ. Schlüssig.
- **Sieben-Faser-Schluss (§3.2):**
  - Die Zeilen 1, x, x², c annullieren V = G(J), weil x^k j ∈ JP₂ = K″ für k ≤ 2 und cJ ⊆ K″.
  - x³ und xc sind auf V unabhängig (§3.1).
  - Der Vektor u = G(h₀) wird auch von x³ und xc annulliert, weil xh₀ ∈ J; die Zeile b₀c_λ annulliert ihn nicht.
  - Also liegt die siebte Zeile außerhalb des Spanns der ersten sechs, und |E| ≥ 7. Der Schritt ist sauber und teilt nirgends durch 2.
- **Testobjekt:** ChatGPTs Skript aus §6.1 habe ich in Claude Science neu ausgeführt (SymPy 1.14, exakt rational). Die Ausgabe stimmt mit §6.2 überein: Rang 4 / 6 / 7, det = 24 883 200, gleich der Vandermonde-Determinante von 0 bis 6.

**hergeleitet (Prosa)** — Einordnung:
- Der Bericht schließt den kleinsten Fall nicht, verengt ihn aber stark. Ein Gegenverfahren braucht eine Ausnahmegerade mit mindestens sieben passenden Fasern, im Grad 1 mindestens sechs im Ausnahmeblock selbst.
- Das ist für eine Suche ein klares Ziel. Die bisherigen Kurzverfahren-Läufe haben solche Geraden nicht gezielt erzeugt.
- Der Charakteristik-2-Prüfstein hält: Alle vier Profile von Antigravity haben t_λ = 0 und sind damit zulässig.
- Nach dem Abbruchkriterium der Wegekarte ist das ein bedingtes Kleinfallresultat, kein Steigungserfolg. ChatGPT schreibt das selbst so.

**offen** — Vom Chat nicht im Einzelnen gelesen:
- die Konstruktion der Linearform L mit Träger auf der Ausnahmegeraden (AT5), insbesondere die Fortsetzung vom Bild P(F^Ω) auf F^r/K″;
- die Grad-1-Schranke b_Y ≤ 1 (§3.3);
- die Kritik an AG §5.

Eine Gegenlesung durch ein anderes Modell steht aus. Offen bleiben (AT3) und die Realisierbarkeit von sieben unabhängigen Momentenzeilen mit den vollen Brent-Gleichungen.
