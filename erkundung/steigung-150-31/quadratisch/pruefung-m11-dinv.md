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
