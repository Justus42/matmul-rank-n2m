Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Chats zu `claudecode-m11-dinv.md` (PR 490)

Der Chat außerhalb der Stufen hat die Datei am 05.12.2026 gelesen. Das ist keine Prüfung nach Abschnitt 5, und Autor und Leser sind beide Claude. Eine Lesung durch ein anderes Modell steht aus.

## Nachgerechnet

- **§2.**
  - Stellenweise ist die Lösungsmenge von g ⊥ B, h ⊥ A, A·g = B·h dreidimensional.
  - t ↦ (−t×B, t×A) ist bijektiv auf diese Lösungsmenge, mit A·(−t×B) = t·n = B·(t×A).
  - Daraus folgen dim 𝒯 = 12, (g_i, h_i) = 𝗁(e_i×t) und D_inv = 𝗁(𝒞).
- **§3.**
  - U³ ⊆ 𝒯 und c×U³ ⊆ U³.
  - U³ ⊆ 𝒞 wegen x e_j = e_{j+1} × (x e_{j+2}).
  - U³ ∩ nF¹² = 0 folgt über 𝓛(A_k x) = (A_k(A·x), A_k(B·x)) = 0.
  - Formel dim D_inv = 3u + rk ρ mit Urbildraum der Dimension 3(12−3u) und Zielraum der Dimension 24−3u.
- **§4.** Für u = 4 gilt 𝒯 = U³ und D_inv = ℋ mit dim D_inv = 12. Die Herleitung ist sauber und braucht nur die Voraussetzungen aus §1.
- **§5.4.** e₀×t = (0, −t₂, t₁). Ferner t′ = t₀e₀ − y(e₀×n) und (e₀×n)×A = A₀n − e₀(n·A) = A₀n. Das System (S₀) stimmt.
- **Skript.** SHA-256 stimmt. Lauf mit `python3 -I -B`: Exitcode 0. Ergebnis (u, dim D_inv, rk ρ):

  | Fall | Anzahl |
  |---|---|
  | (3, 13, 4) | 7 |
  | (3, 14, 5) | 35 |
  | (3, 15, 6) | 129 |
  | (3, 16, 7) | 225 |
  | (4, 12, 0) | 316 |

  Das sind zusammen 712 Fälle. Keiner hat dim D_inv ≤ 11.

## Offen

- **u = 3.** Gebraucht wird rk ρ ≥ 3 für ρ: F⁹ → F¹⁵. Nach §5.3 genügt schon ein einziges t ∈ 𝒯 mit c ↦ c×t mod 𝒦 injektiv, oder eine Richtung c mit injektivem L_c. Gemessen ist stets rk ρ ≥ 4. Die Reserve ist also klein, aber vorhanden.
- **Eingänge der Anwendung auf (11,14).** A9, C34, C36 (36.2) und (36.4) sind ungeprüft.

## Formales

- Titel und Commit-Betreff sind identisch und ohne Ziffern.
- Die Datei beginnt mit der Statuszeile.

## Nachtrag: Lesung C40 (ChatGPT, anderes Modell als der Autor)

`chatgpt-40-m11-dinv-lesung.md` bestätigt §§2–4 und §5.1–5.4. Die Herleitung im Fall u = 4 hat damit zwei Lesungen, eine davon durch ein anderes Modell. Neu und vom Chat nachgerechnet:

- **(40.1) und (40.2).** Mindestens eine der Richtungen e₀, e₁, e₂, e₀+e₁+e₂ erfüllt U^(c) = U.
  - Wären alle vier Schnitte nichttrivial, so wäre T₀ = F³ ⊗ F z̄.
  - Dann lägen e_i z für alle i in 𝒯, und die Kreuzprodukte erzwängen z ∈ U.
  - Das gilt auch in Charakteristik 2.
  - Folgerung: Generisch gilt U^(c) = U. Der Zweig y = 0 von (S_c) ist damit generisch erledigt.
- **(40.6) und (40.7).** Es gilt n×(c×t) = c(n·t) − t(n·c), und die Summe der Diagonalkomponenten ergibt 3q − q = 2q. In Charakteristik ≠ 2, dem Fall von m = 11, gibt es deshalb kein [t] ≠ 0 im rechten Radikal, und rk ρ ≥ 1.
- **§4.5.** Rang 0 ist auch in Charakteristik 2 ausgeschlossen. Den Interpolationsschritt hat der Chat nur überflogen.
- **Hinweis des Chats.** Mit Ψ = Id − N auf dem neundimensionalen Raum F³⊗Q gilt rk ρ ≥ rk Ψ. Dabei ist der Block (j,i) von N gleich N_i T_j, und Σ_i N_i T_i = id_Q. Daraus folgt tr N = 3.
  - Hinreichend für rk ρ ≥ 3 wäre dim ker(Id − N) ≤ 6.
  - Das ist eine Eigenwertfrage an eine einzelne 9×9-Matrix und vielleicht der kürzeste Weg. Nicht verfolgt.
- **Offen.** Rang 1 und 2 bei u = 3.

Die eigene Suche in C40 §6 (GF(2), GF(3)) fand kein Gegenbeispiel. Das ist ein Stichprobenbefund.
