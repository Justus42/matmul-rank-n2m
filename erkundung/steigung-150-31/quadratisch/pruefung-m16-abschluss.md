Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-14 (Abschluss bei m = 16, Übertragung auf m = 10)

Gegenstand: `chatgpt-14-m16-abschluss-m10-kopplung.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts). Von Hand gelesen am 03.12.2026, kein Rechnerlauf, kein Lean. Als gegeben genommen und nicht neu geprüft: D2* (Übergabe, Zeile 158), L4 sowie R1 und R3 (chatgpt-3), K33, K35 und K35a, Q17 und die Ergebnisse von chatgpt-13 A1 bis A5.

**Ergebnis der Lesung:** Kein Fehler gefunden in §1 bis §3. Damit ist das Tupel (4,0,1,0,0,7,3) auch im Zweig V₁ = 0 ausgeschlossen. Mit chatgpt-12 und chatgpt-13 ist m = 16 bei 2 ≠ 0 auf Prosaebene abgeschlossen: Die Länge 78 tritt nicht auf. Das gilt nur unter der vorgegebenen, nicht neu aufgezählten Restliste und der ganzen ungeprüften Prosakette.

## Nachgerechnet

- **§1, Zeilenfehler.** Aus u_j(h) = π(a_jh) − a_jπ(h) + c_jh, c₀ = 0 und b_j − c_j = a_jb₀ folgt für eine symmetrische Relation (h_ij) die Formel A_i = Σ_j (u_j(h_ij) + a_jψ(h_ij))|Ω mit ψ(h) = (π(h) + b₀h)|Ω. Auf H_e ist das die Formel aus chatgpt-13 A0, auf C die aus §1.
- **§1, Multiplikator.** D2* in der Form b₀u_i − w_i = c_i(π + b₀) gibt auf C die Gleichung w_i(x) = −c_iψ(x), also w_μ = f·w_λ mit f = c_μ/c_λ auf Ω. Mit w_λ(C) = E wirkt A als Multiplikation mit f. Die dritte Koszul-Familie und u_λ(H) = E geben (ℓ₀ − ℓf)E ⊆ E.
- **§1, Diagonalisierung.** Ein punktweiser Multiplikator auf F^Ω ist diagonalisierbar mit Eigenwerten in F. Seine Einschränkung auf einen invarianten Unterraum bleibt diagonalisierbar, und zwei solche Multiplikatoren vertauschen. Daher gibt es eine gemeinsame Eigenbasis. Die Annullatoren ℓ₀ − f_jℓ − t_j sind nicht null, weil μ und λ unabhängig sind.
- **§1, Zählung.** Die Matrix p_j·l_jl_jᵗ hat die Zeilenkontraktion (l_j)_i·L_j(a)·p_j = 0. Der Zeuge K₂(C) → Sym₃(ψ(C)) → (F^Ω)³ ist injektiv (q_Y = 0), also dim K₂(C) ≤ 12 − 2. Andererseits dim K₂(C) ≥ 30 − 18 = 12.
- **§2.1.** Det R annulliert jedes w_i über die Adjunkte, mit K35 in Grad 3 (V₀P₂ ⊆ J). Ausschluss von Rang 1. Bei Rang 2 ist die dritte Zeile eine konstante Kombination der ersten beiden (Quotienten der Kreuzprodukte). Die Identität (r₁ × r₂)(a) × w = r₂(r₁·w) − r₁(r₂·w) = 0 gibt G(a)(p_iw_j − p_jw_i) = 0. Die Fälle D = 0 (K35, Grad 2) und D = 1 (K35a) sind nachgerechnet, ebenso die Unabhängigkeit der p_i. Basiswechsel w ↦ Bw mit Bp = X gibt w_j = a_jw₀, also w₀ ∈ V₁.
- **§2.2.** Das Büschellemma ist mit den Kronecker-Blöcken verträglich. Je Block gilt für gemeinsamen Rang plus Bildsumme: ε_k ergibt 2k + 1 ≤ 3k, η_k ergibt 2k + 1 ≤ 3k, ein regulärer Block 2r ≤ 3r. Hier 3 + 4 ≤ 3r, also r = 3, und M_ℓ ist für generisches ℓ injektiv.
- **§2.3.** Die Abbildung (H/V₀)² → HP₁/H ist surjektiv, der Kern hat Dimension 8 − 5 = 3. Die K33-Abbildung ist injektiv (V₁ = 0), also ein Isomorphismus. Die Zuordnung [x] ↦ w ist injektiv mit ℓw ∈ V₀, also D_ℓ(H)/V₀ ↪ D_ℓ(V₀) = 0.
- **§3.** Die Ränge 3m − n = 41 = 3k − dim K″ und 3n − s = 18 stimmen. Die Kette D_ℓ(H) = V₀ ⇒ D_ℓ(J) = H ⇒ D_ℓ(K′) = J braucht nur die eine Richtung ℓ = a_λ; die zweite Richtung ℓ_⊥ braucht nur a_iH ⊆ J. Dann (A-K) und K35a.

## Hinweise

- **Generische Richtung.** V₀, H, J und K′ hängen nicht von T ab. Daher wird der generische Büschelrang aus §2.2 bei der Richtung λ = (1, T) des Rahmens angenommen. Die Aussage für jede einzelne Richtung (§2.4) wird nicht gebraucht.
- **Ableitung in §1.** Dass der abgeleitete Vektor x′ in H liegt und beide Gleichungen 2w_i(x) = −u_i(x′) gleichzeitig gelten, ist aus chatgpt-3 R1 und L4 übernommen und hier nicht neu hergeleitet.
- **§4 (m = 10) nur gelesen.** Die notwendige Faktorisierung ker(u_λ|H) ⊆ ker(u_μ|H) ist plausibel. Für das Argument zu ε = 1 wird gebraucht, dass der Rang bei der generischen Richtung maximal ist über alle Richtungen.
- **Schranke R ≥ 79 bei m = 16.** Yang gibt dort ⌈386/5⌉ = 78; die Schranke aus Paket 9 (m ≥ 17) würde bei m = 16 ebenfalls 79 liefern. Hier nur Prosa, keine Prüfung, kein Lean.

## Stand der Länge ⌈(24m+2)/5⌉ bei 2 ≠ 0 nach chatgpt-14 (nur Prosa)

- m = 16: ausgeschlossen (chatgpt-12, -13, -14).
- m = 10: Fall 1 mit genau einer kubischen Relation κ₀; Fall 2 mit t_λ = 1 und notwendiger Faktorisierung von u_μ durch u_λ.
- m = 11: die vier Tupel aus chatgpt-12 §4.
