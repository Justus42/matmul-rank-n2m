Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Fable zur Koszul-Kette in der Steigungsabrechnung

Gegenstand: `fable-koszul-kette.md` und `versuche/V-K1-koszul-kette-untere-schranke.md` (Fable in Claude Code, PR #643, Auftrag `../auftrag-fable-koszul-kette.md`, SHA-256 des Berichts beginnt mit `c9dafc6ca0b5e844`).

**übernommen (Quelle)** — Fable meldet:
- **Ergebnis: keine Verbesserung.** Das LP bleibt bei 606/125 (2 ≠ 0) und bei 591/122 (jeder Körper, 2 = 0).
- **Die Wegekarten-Zeile stimmt.** Bei δ_T = 0 ist sie Q23 aus R8, mit Δ_H = (s − i) + h₁ und χ = h₂ − 3h₁.
- **Grund für die Null:** Alle Kettenidentitäten bis zur kubischen Stufe geben nur obere Schranken für s − i durch v: (s − i) + h₁ ≤ 2v, 2(s − i) + h₂ − h₁ ≤ 3v, 3(s − i) + h₃ − h₂ ≤ 4v. Jede untere Schranke für die Kettentiefe ist damit auch eine für v, und beide Grenzprofile haben v = 0.
- **Neue Turm-Zeile Z2:** 2t + 3t₃ ≤ B + 3R + 5ν bei 2 ≠ 0, 2t + t₃ ≤ B + R + 3ν über jedem Körper, mit t₃ = dim(T ∩ I). Das ist eine untere Schranke für s − i ohne Voraussetzung an die Länge. Sie lässt die optimale Seitenfläche zu: Bei 2 ≠ 0 bleibt ein Nachbarpunkt der GA-Ecke mit B = 5t und R = ν = 0 zulässig.
- **Nebenbefund:** Bei 2 ≠ 0 erreicht Z2 die 606/125 auch ohne quadratischen Zeugen.
- **Charakteristik 2:** Die Kette bezahlt δ_T nicht. Fehlerfreie tiefe Vektoren erzeugen Diagonalrelationen, δ_T ≥ 2t₃ − 2R − 2ε₂′.
- **Nächste fehlende Ungleichung:** eine Schranke für ε₂, den Rang der Fehler zweiter Stufe auf T ∩ J₄, durch R und ν. Ihr Wert ist klein, etwa 4,8506.
- **Empirie:** In allen 670 Verfahren ist t = 0 und R = 0; nur 8 haben s > 0. Die Zeilen über T sind dort nur trivial erfüllt.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet:
- **LP:** Das Skript `fable_kette_lp.py` aus Anhang A.1 habe ich in Claude Science ausgeführt (SymPy und SciPy, exakt rational). Die Ausgabe stimmt Zeile für Zeile mit A.2 überein (181 Zeilen, null Abweichungen). Ausdrücklich bestätigt sind die Grundwerte 591/122 und 606/125, (9) mit 165/34 bzw. 39/8 und die Prüfung der GA-Ecke: Bei 2 ≠ 0 verletzt sie LPQ′ und Z2odd, der Punkt mit R = 0 verletzt nichts.
- **Herleitung von Z2** (§3.3), auf der Ebene der Zählung gelesen:
  - Die fünf Teilräume X₁, X₂, G₁₁, G₁₂, G₂₂ haben Kodimension höchstens ν bzw. R + ν in T bzw. T ∩ I.
  - Φ bildet modulo U nach ψ(H) + U ab und ist dort injektiv. Die Injektivität nutzt den Faktor 2 bei a₁², a₂², daher die schwächere Fassung über jedem Körper.
  - Daraus folgt 2(t − ν) + 3(t₃ − R − ν) ≤ B. Das ist schlüssig, wenn (F3), (F5), (F7) und (14) so gelten, wie in §1 angegeben.
- **Die Kettenidentitäten** in §3.1 habe ich nicht einzeln nachgerechnet.

**hergeleitet (Prosa)** — Einordnung für die Wegekarte:
- **Der Kettenweg steht dort an erster Stelle (§6.6), als Teil des Substitutionswegs.** Fables Befund schwächt ihn deutlich: Der Kettenverlust 6(s − i) + 2h₂ ist durch 9v nach oben beschränkt. Er hilft nur, wenn zugleich v nach unten beschränkt wird. Eine reine Kettentiefe-Zeile kann deshalb nie mehr bringen als eine Zeile für v.
- **Aus den bedingten Szenarien (§4.4)** fällt eines auf: Wäre die Kette höchstens zwei Stufen tief (I = 0), gäbe das LP 39/8 bei 2 ≠ 0 ohne (9) und 258/53 ≈ 4,868 über jedem Körper. Das ist ein zweiter, von (9) unabhängiger Zielsatz für 39/8. Ob I = 0 für kurze Verfahren erzwingbar ist, ist offen. Die Empirie hat dazu fast keine Daten (8 von 670 Verfahren mit s > 0).
- Zum Vergleich: t₃ = 0 allein gäbe 11766/2425 ≈ 4,852 (jeder Körper) und 17682/3643 ≈ 4,854 (2 ≠ 0); die ε₂-Schranke etwa 4,8506.
- Der zweite Weg zu 606/125 ohne quadratischen Zeugen ist für eine spätere Lean-Fassung interessant, bringt aber keine höhere Steigung.

**offen** — Nicht nachgeprüft:
- die Kettenidentitäten §3.1;
- die Zeilen LPQ′, LPL, C3′, Z3 im Einzelnen;
- die Charakteristik-2-Rechnung §5;
- das Messskript in Anhang B, das ich nicht ausgeführt habe.

Gegenlesung durch ein anderes Modell steht aus, wäre aber nur nötig, wenn jemand auf Z2 aufbaut.
