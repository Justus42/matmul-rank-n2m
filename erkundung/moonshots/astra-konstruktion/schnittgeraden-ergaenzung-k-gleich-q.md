Außerhalb der Stufen, ungeprüft, kein Status.

# Schnittgeraden: Ergänzung k = q und Optimalität in der Klasse

**übernommen (Quelle).** Dot (OpenAI ChatGPT, dot assistant; genaue Modellversion nicht verifiziert), von Justus am 19.12.2026 im Chat weitergegeben, als Ergänzung zu `chatgpt-zweiter-term-schnittgeraden.md` nach Geminis Gegenlesung (`gemini-gegenlesung-schnittgeraden-reye107.md`):

> Setze t_i = z_i^{-1} und erlaube t_i = 0. Die Rang-eins-Hyperfläche hat dann die Koeffizienten B_t[r,c] = t^{p(n−1−r)} t^{p−1−c}, bei t = 0 also genau den letzten Matrixeintrag. Der entscheidende Nenner ist jetzt einfach ∏_{s∈S}(t_i − t_s). Damit gilt über F_q für q ≥ h = np − 1 die Obergrenze L ≤ n + p + h/(q − h + 1). [Dot hat das] einschließlich Charakteristik zwei über F₈ und separat über F₁₁ geprüft.

> Die stärkere Nachricht ist nicht nur k = q, sondern exakte Optimalität bei den Binomialbreiten innerhalb der geradenkompatiblen Architektur. […] Satz 1.2 von Chao–Yu (arXiv:2307.15380) liefert über jedem Körper bereits die exakte Zahl: C(k,h) Knoten brauchen mindestens C(k,h−1) Geraden. Unser Bau erreicht sie. Das ist keine allgemeine Ranguntergrenze.

> Für Palomar würde ich die Schnittgeraden als bevorzugten Oberseitenbeweis gegenlesen lassen, Astra aber als zweiten Zugang behalten und den Einseiter erst nach Gegenlesung und gezieltem Prior-Art-Check umstellen. Den laufenden Einreichungsumfang würde ich dafür jetzt nicht ändern.

## Nachrechnung (Begleitchat)

**gerechnet.** Am 19.12. hat ein eigenes Python-Programm die Variante mit t-Parametern geprüft, alle q Elemente von F_q einschließlich t = 0. Grundlage war Dots Prüfer, umgestellt auf ∏(1 − tZ), umgekehrte Auswertung f ↦ Σ_k f_k t^{h−k} und u_i[r] = t_i^{p(n−1−r)}, v_j[c] = t_j^{p−1−c}. Geprüft wurden die Dualitätsbedingungen ⟨a_I, J₀⟩ = 1 und ⟨a_I, B_i⟩ = 0 für i ∈ I sowie jeder Koeffizient der Blockidentität. Ergebnis ohne Verletzung, jeweils (n, p, q, m, Produkte):

| (n,p) | q | m = C(q,h) | Produkte | Zuschlag je Spalte = h/(q−h+1) |
|---|---:|---:|---:|---:|
| (2,2) | 3, 5, 7 | 1, 10, 35 | 7, 50, 161 | 3, 1, 0,6 |
| (3,2) | 5, 7 | 1, 21 | 10, 140 | 5, 1,667 |
| (4,2) | 11 | 330 | 2442 | 1,4 |

Damit gilt die k = q-Fassung in den geprüften Primkörpern. Nicht nachgerechnet sind der F₈-Lauf (Charakteristik 2) und Chao–Yu Satz 1.2. Die Optimalitätsaussage ist nur übernommen.

**Einordnung (Begleitchat).**
- **Was die Optimalität bedeutet:** Sie betrifft nur die geradenkompatible Architektur und ist keine Ranguntergrenze.
- **Katalogvergleiche:** Geminis Vergleich mit ⟨4,4,8⟩-Kachelungen ist nicht geprüft.
- **Vor jeder Umstellung des Einseiters:** Gegenlesung von §1 mit der t-Fassung, dann eine gezielte Literaturwache auf MDS- und Lagrange-Konstruktionen (Bini, Schönhage, Bürgisser–Clausen–Shokrollahi, Alekseev).
