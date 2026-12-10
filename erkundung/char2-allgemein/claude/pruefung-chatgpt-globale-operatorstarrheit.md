Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `chatgpt-globale-operatorstarrheit.md` und zur Neon-Gegenlesung von DQ

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: beide Texte ganz. Kein Rechnerlauf.

## Neon zu DQ §2 und (C8)–(C10)

**übernommen (Quelle)** — `neon-gegenlesung-a9-dq.md`: Der Ausschluss von D = 0 trägt, unter den in DQ übernommenen Eingängen ((C7), vollständige Inzidenz, Kubik-Unabhängigkeit). Die Einteilung regulär/Ausnahme trägt ebenfalls. Damit ist Punkt (c) der Wegdatei außerhalb der Claude-Familie gegengelesen.

## Globale Operatorstarrheit II (ChatGPT, eigener Forschungsangriff)

**übernommen (Quelle)** — Für die A-Familie m = 9, 10, 11 unter dem Quotientenrahmen:
- **Schlupfraum (Q1, Q2):** ε = dim((A⊗U′) ∩ V²) = 3u − 2(m+1) ≥ 0, ohne Spektralrechnung.
- **Ω-Rangtest (Q3, Q4):** Keine Paarrelation liegt ganz in einem Büschel konkurrenter Geraden.
- **Quotientenoperator und Intertwiner (Q6, Q7):** Die Begleitmatrix wird modulo Schlupfraum zu I_A ⊗ L_U. Daraus folgt das Spektralbudget als Dimensionszerlegung (Q8).
- **Gemeinsames Schnittbudget (Q9, Q10)** und **Quantisierung des Mischrangs (Q11)**.
- **Geradenträgerformel (Q12)** als Verallgemeinerung von G5, mit lokaler Folge (Q13).
- **Anwendungen:** A₁₁ mit u = 8: Mischrang des unbenutzten Kanals genau 3 (A11-Q, ohne A₉). A₁₀ mit L = 17 und u = 8, bedingt auf den A₉-Endsatz: kein Verlust im H-Paarrang (A10-Q), |supp k| ≥ 3.
- **Reichweite:** Q14 gibt nur die Yang-artige Steigung 24/5 zurück. Für 5m müsste dim D ≥ m/3 skalieren.

**hergeleitet (Prosa)** — Für A₉ selbst ist Q2 die wichtigste Beobachtung. Ich habe sie nachgerechnet. a_ω⊗(q,p) hat das Bild (0, [b⊗q]), weil a⊗q = z in V liegt. b_ω⊗(q,p) hat das Bild ([b⊗q], 0), weil b⊗p = Nz in V liegt. Mit der Quotientenbasis aus G2 bilden diese 20 Bilder eine Basis von (E/V)², also ist 3u ≥ 20 und u_Ω ≥ 7. Das ersetzt das Spektralbudget (Wegdatei Nr. 11–14) durch zwei Zeilen und braucht nur die Quotientenbasis, also die kubische Unisolvenz. Für den Lean-Bauplan ist das eine erhebliche Vereinfachung: Punkt (b) der Wegdatei fiele vom kritischen Pfad.

**offen** — Q6–Q13 und die Anwendungen A10-Q, A11-Q habe ich nicht nachgerechnet. Sie brauchen Gegenlesung; der Bericht nennt das selbst. Die Übertragungen sind in `erkundung/ideensammlung.md` Abschnitt 4 festgehalten.
