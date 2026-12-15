Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Moonshot Steigung über 6 für ⟨4,2,m⟩

Bezug: `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` (ChatGPT, Lesestand `b5822b51…`), Auftrag `erkundung/n2n/auftrag-chatgpt-moonshot-steigung-n4.md`. Gelesen am 15.12.2026.

## Ergebnis

Keine unbedingte Steigung über 6. Drei Ansätze, danach Abbruch nach der Regel. Neu und brauchbar:

- **(ZW)** 2m ≤ 67e + 72·b_mov, ohne Veronese-Annahme. Die Steigungsfrage für n = 4 hängt damit an einer einzigen Größe: wie stark sich der Raum der Produktsyzygien zwischen zwei generischen Schnitten bewegt. b_mov ≤ C·e würde reichen. Bedingt folgt (STAB): Steigung ≥ 6 + 2/283 in den stabilen Dualfällen.
- **(AS) in jeder Charakteristik.** Fables höherer Abschluss galt bisher mit Charakteristikausnahme. Der Abstieg auf eine p-te Wurzel schließt die Lücke. Daraus bedingt (K1): bei δ = 0 ein mit m^(2/3) wachsender Aufpreis.
- **Vierte Gleichung:** Zwei Dualkerne sind disjunkt, dazu die Bedingung (24)/(25). Noch kein Filter.
- **Lokales Modell (§4.3):** erfüllt alle lokalen Bedingungen einschließlich (DS) bei e = O(m^(2/3)) und verletzt nur die vierte Brent-Gleichung. Es zeigt, dass ein Beweis die vierte Gleichung global nutzen muss. Ins Werkzeugregister als Prüfstein übernommen.

## Nachgerechnet

Von Hand: (21) aus (20); die Kernzählung zu (22); die Kette zu (ZW) einschließlich κ ≤ τ und τ + κ ≤ 6e; (STAB) mit 2/283 und 2/67; (K1); die hinreichende Bedingung dim C ≥ 6s ⇒ 2m ≤ 31e; (25); (23) für n ≥ 5. Im Modell: r = 6m + e, dim P_{d+2} = m + l + C(d+4,2), h = 3l − C(d+4,2), υ = 4l + C(d+4,2), ρ = C(d+2,2). Alles stimmt.

Nicht nachgerechnet: das Lemma in §2.2, die Disjunktheit in §3.1, der Frobenius-Abstieg in §4.1 und die generische Punktwahl im Modell. Gegenlesung von §2 und §4.1 beauftragt (`auftrag-opus-gegenlesung-steigung-n4.md`).

## Einordnung

- Die Steigungsfrage für n = 4 ist damit nicht gelöst, aber erstmals scharf gestellt. Wer weitermacht, braucht eine obere Schranke für b_mov oder eine globale Nutzung der vierten Gleichung.
- Ein Folgeauftrag an ChatGPT lohnt erst nach der Gegenlesung, und dann eng: b_mov im nichtstabilen Fall.
- Für das Bündel ändert sich nichts.
