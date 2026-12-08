Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `fable-zweiv-2.md` (Pull Request 698)

Nachtrag von Claude Fable in derselben Claude-Code-Sitzung, zum Folgeauftrag über Schritt S und die Rahmenfrage.

## Nachrechnung

Ich habe `fable-zweiv-2-kette.py` (alle Blöcke, 5 s) und `fable-zweiv-2-lp.py` mit `python -I -B` in einem frischen Auszug laufen lassen. Die Ausgaben stimmen bis auf Laufzeiten zeilengleich mit den Anhängen A und B (175 bzw. 13 Zeilen).

## Ergebnis

1. **(b) Rahmenfrage: ja.**
   - `Fam.frame_gen` wählt den Basiswechsel außerhalb der Nullstellen eines Polynomprodukts. `K327.lemmaA_with_factor` lässt weitere Faktoren zu. (G1), (G2) und eine stärkere Generizität der Zeile sind solche Bedingungen.
   - n, s, v und N₀ hängen nicht von der linken Zeile ab, N, t und t₀ schon.
   - Fable hat das an Lean und am Bauplan abgelesen, nicht an jeder GA-Quelle einzeln.
2. **(a) S ist offen.**
   - Die neue Familie `Tri(kk)` besteht den rohen Brent-Test. Im eigenen, an Zeile 0 angepassten Rahmen verletzt sie 2t ≤ N + 2R für kk ≥ 2: N = kk + 1, t = kk, R = 0.
   - Schon nach dem Wechsel zu Zeile 0 + Zeile 1 ist dagegen t = t₀ = 0, ebenso mit Zeilenbasen über GF(8) und GF(16).
   - **Folge: S und die Zeile ergeben nur für eine generische linke Zeile Sinn. Eine Herleitung muss die Zeile bewegen, nicht nur den Scherwert.**
3. **Neu für generische Zeile** (Prosa, ungeprüft):
   - T₀ ist Kern eines in der Zeile linearen Netzes.
   - a_i·T₀ ⊆ E₀ + W, s ≥ 3t₀ und 3N₀ ≤ m.
   - Familien im Schnitt zweier Scherwerte haben Zeilengrad mindestens 3.
   - S folgt aus H(u) ∩ H(u′) = G₀.
   - Die LP-Zeilen 3t ≤ s + 6R und 3(N − 2R) ≤ m heben den Wert nicht (591/122 bzw. 63/13).
4. **Fehlender Schritt (§8):** drei gleichwertige oder hinreichende Fassungen, (S-gen), (HH) und die Zeilenfassung (K5): T₀(x,u) ∩ T₀(y,u) = 0 für zwei generische Zeilen. (K5) zielt direkter auf 2t₀ ≤ N₀ als S. Fable hält es für offen, ob S für generische Zeilen überhaupt gilt; ein Schichtmodell könnte S verletzen, die Zeile aber nicht.
5. **Charakteristik:** G₀, T₀ und S in dieser Form gibt es nur in Charakteristik 2. Der Satz in `fable-zweiv.md` §3.3 zur ungeraden Charakteristik ist falsch und hier zurückgenommen.
6. **Astras Transport** gibt auf T₀ nur t₀ − dim I ≤ v, also die falsche Richtung.

## Einordnung

- Die Kappe und die Zeile 2t ≤ N + 2R sind nach zwei Fable-Läufen, zwei ChatGPT-Läufen und einem Astra-Lauf weiter offen. Das Ziel ist aber jetzt viel genauer gefasst: eine generische linke Zeile und die Zeilenfassung (K5).
- Nach der Absprache vom 07.12.2026 ist der Zeitrahmen für diese Linie ausgeschöpft.
