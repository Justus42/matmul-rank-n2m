Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-23 (m = 10, Fall 1: höherdimensionale Y-Fasern)

Gegenstand: `chatgpt-23-m10-fall1-zweidimensionale-fasern.md` (ChatGPT-Chat, Auftrag vom Chat außerhalb des Projekts, Lesestand main `0a28f1a`). Von Hand gelesen am 03.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Schritten habe ich keinen Fehler gefunden. Kein Haushalt wird ausgeschlossen. Neu sind:
- ein Ausschluss beliebiger Faserverteilungen unter vollständiger Ausrichtung mit einfachen gemeinsamen Spektralräumen;
- ein lokales Gegenmodell, das zeigt: Die lokalen Gleichungen allein verbieten vier ausgerichtete Zeilen an einem 2er-Block nicht;
- eine Ganzzahl-Restliste.

## Nachgerechnet

- **(23.1) am Basispunkt.** Mit A = aP* + bR, B = cP* + dR und ℓ(P*) = 0 folgt ℓ(B)G(A) − ℓ(A)G(B) = (ad − bc)ℓ(R)G(P*) = (ad − bc)·dF_{2,u}(P*)(R). Die Zusatzspalten sind also auch an P* lineare Funktionale auf u ⊗ n.
- **(23.2), (23.3).** Die Tangentialableitung von κ_u|L = 0 liefert ein lineares Funktional auf E ⊗ P^⊥. Ist es nicht null, liegen die Θ-Bilder in einer Hyperebene, also gilt 2r − δ.
- **(23.6).** Aus m X_H(z) = f(1,z)u und T X_H = C₁ + 2zC₂ folgt bei surjektivem X_H(1,z) die Gleichung mT = t_f·m. Für S₀ gilt dasselbe.
- **Spektralpaar (§1.2).**
  - Die Matrix [[0, S₀], [I, T]] beschreibt β auf W_P ⊕ βW_P. Der 2×2-Quotient ist nicht skalar, also hat er zwei verschiedene Wurzeln.
  - Für g = D_iD_j gilt g′/g = β_i + β_j und v²-Koeffizient/g = β_iβ_j. Daraus folgt f ∼ D_iD_j.
- **Lokales Viererbeispiel (§1.5).**
  - Die Paarmatrix hat Determinante 1.
  - Der Kern der quadratischen Matrix ist X₀·(s+v)(s+2v). Daraus ergeben sich T_P und S₀,P wie angegeben.
  - n_r = (0, −r, 1). Es gilt F′_{2,u_r} = X₂² − r²X₁², was auf L_r verschwindet, und F_{2,u_r} = 0.
  - Für κ gilt κ = ℓ′F₂ − ℓF′₂ und κ(P) = (0, 0, 1). Der Θ-Minor ist eine Vandermonde-Determinante zu 1, …, 4, also 12.
  - Die Lagrangewerte von f₀, f₁, f₂ an v/s = 0, −1, −½ ergeben I₃. Es gilt P_{r,1} = A − B_r und P_{r,2} = A − ½B_r.
  - Das Beispiel liegt in Charakteristik ≠ 2 über Q. Es ist nur lokal, so sagt es der Text auch.
- **§2.1.**
  - Nullklasse: Aus ℓ′F_{2,u} = ℓF′_{2,u} und ggT(ℓ, ℓ′) = 1 folgt F_{2,u} = ℓG_u mit globalem G_u. Also gibt es höchstens drei Zeilen.
  - 3a + 5b + 6c = 2G + a + b, das Minimum ist 23 bei G = 11 und 21 bei G = 10.
- **§2.2.**
  - Drei B₀-Geraden bräuchten mindestens 27 − 6 = 21 > 19.
  - Bei zwei B₀-Geraden bleiben außerhalb höchstens 3 Dimensionen, also höchstens 6 Inzidenzen statt 9.
- **Tabelle §3.1.** Das Skript aus dem Text habe ich mit `python3 -I -B` ausgeführt. Alle Intervalle stimmen mit der Tabelle überein.

## Nicht nachgerechnet

- §1.4, darin die Determinante der 4×4-Testmatrix.
- Der Doppelverbrauch an flachen Punkten und (23.13) im Einzelnen.
- Das Sechserbeispiel bei d = 3.
- §4 (t = 8).

## Hinweise

- Was jetzt den Ausschluss in Fall 1 verhindert, ist genau benannt: mehrdimensionale gemeinsame Spektralräume an Blöcken, die einen Überschuss an Klassen liefern. Dazu kommen die nicht ausgerichteten Zeilentypen mit binärem ggT-Grad 1 oder 2 oder Restriktionsrang ≤ 1.
- Das lokale Gegenmodell zeigt: Ein reines Kapazitätsverbot je Block ist aus den lokalen Gleichungen nicht zu erwarten. Ein Ausschluss muss also global koppeln, das heißt mit der ganzen Kubik, mit (23.8) und den Rängen von V.
