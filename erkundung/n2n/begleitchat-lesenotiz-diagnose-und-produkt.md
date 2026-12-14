Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Träger-Rang-Diagnose (PR #1153) und Produktvariante für n ≥ 5 (Vorschlag Dot)

## Diagnose (Claude Code, PR #1153, `erkundung/diagnose/`)

**übernommen (Bericht):** An acht Verfahren (GF(2): m = 16, 17, 18; GF(3): gf3_25 und q13–q16 modulo 3) ist der kleinste Restträgerrang über Dreiermengen binärer bzw. ternärer Richtungen λ_U/m ≈ 0,44–0,50 über GF(2) und 0,62–0,86 über GF(3); über Zweiermengen fast m. Über GF(2) liegt das Minimum stets an einer ganzen projektiven Geraden. Überall l = M; der Schlupf in (9) ist nirgends negativ. Exakter Rang über K(z) und Zufallskontrolle stimmen überein.

**hergeleitet (Prosa):** Der bedingte Weg aus §4 von `chatgpt-spektralprinzip-n3.md` bräuchte bei Dreiermengen η < 3/17 ≈ 0,18. Die vorhandenen Verfahren liegen mit 0,44 und mehr weit darüber; dieser Weg wird an echten Verfahren also nicht getroffen. Ein Unterschied zwischen den Körpern ist sichtbar (über GF(2) kleinere Restträger, Minimum an Geraden), aber die GF(3)-Verfahren sind Reduktionen aus Charakteristik 0 und die Breiten verschieden; direkt vergleichbar ist nur binaryTerms16 gegen q16 mod 3 (Dreiermengen 7 gegen 10).

## Produktvariante für n ≥ 5 (Vorschlag von Dot, 14.12.2026)

**übernommen (Dot):** Statt der Spektralkette das Produktargument aus §2.2 von `chatgpt-spektralprinzip-n3.md`: In einem dreidimensionalen Unterraum ursprünglicher Richtungen über 𝔽_q verschwindet jede Produktkoordinate in mindestens einer der q²+q+1 projektiven Richtungen; das Produkt der zugehörigen T_u ist null, jeder Faktor ist auf J injektiv. Ergebnis ρ ≥ m/(q²+q) statt m/q³, also ε_{n,q} = (n−3)/((n−1)(q²+q)) für n ≥ 5 (n = 6, q = 2: 1/10).

**hergeleitet (Prosa):** Vorläufig nachgesehen: Die Bedingung T_u v ∈ J kostet höchstens rk(f_u mod J) ≤ ρ Dimensionen, zurückgezogen über die injektive Kette ebenfalls höchstens ρ. Nach q²+q solchen Schritten liegt der Vektor in J, der letzte Faktor ist dort injektiv: Widerspruch, falls m > (q²+q)ρ. Die Bilanz (5) der Reichweite-Datei mit (n−1)e ≥ (n−3)ρ bleibt unverändert. Da q²+q < q³ für q ≥ 2, ist die Variante für jedes q stärker. Kein Fehler gefunden; ungegengelesen.

**offen:** Ausarbeitung mit n = 4 (eigene Rechnung nötig) und Gegenlesung.
