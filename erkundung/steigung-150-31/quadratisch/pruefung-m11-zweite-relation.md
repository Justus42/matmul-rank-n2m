Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-26 (zweite Relation, Tupel (4,0,1,0,0,4,0) bei m = 11)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-26-m11-zweite-relation.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat), SHA-256 `f8f14146248dea9aadb664a7c15ddb0071e022f90ec7a10993c8d909f5b61f95`. Laut Datei gelesen am main-Stand `0987bb3`. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** Kein Fehler gefunden.
- Der Text belegt die konstante Eingabebasis von C. Damit hängt der Ausschluss von (1,1,0,1,1) aus chatgpt-25 nicht mehr an einem nur gelesenen Eingang.
- Neu entfällt im Profil (1,1,1,1,1) im echten Rangabfall der Unterfall q_Y = 2 (und a_y = 0).
- Offen bleiben in (1,1,1,1,1) der reine Lift und der echte Rangabfall mit q_Y = 1, außerdem (1,1,1,1,2) und (1,1,0,1,2).

## Nachgerechnet

- **Teil 0, §1, konstanter Eingaberaum C:**
  - Totale Ableitung von R_i(z) = 0 gibt c^d ∈ H. Totale Ableitung von R_i′(z) = 0 gibt 2w_i(c) = −u_i(c^d).
  - Mit w_μ(c) ∈ L ∩ U = 0 aus SOL1 (8) folgen φ(c^d) = 0, c^d ∈ C und w_1 = w_2 = 0 auf C.
  - R_i ist in X quadratisch. Wegen 2 ≠ 0 verschwindet es deshalb identisch, und (26.1) ist ein System mit von z unabhängigen Koeffizienten.
  - Die Projektion auf ξ ist injektiv, und ihr Bild ist C. Daraus folgt dim K⁰ = 3. Das gilt in beiden bewegten Profilen.
- (26.13), erster Fehler: u(s_{A,B}(h)) = B(a)u_A(h) − A(a)u_B(h). Das folgt aus der Kommutatoridentität aus chatgpt-25 mit u(r) = −Σ u_i(r_i). u(s) = 0 folgt aus der Kopplung D(a)p = F_L(a)v₀.
- (26.14): die Ableitung der drei Komponenten von s mit (26.3) und der Normalform (25.5).
- (26.15): Ḋ = α_dD + β_dF_L + Ḋ(P_c)X₀ mit Ḋ(P_c) = −μ(P_c′), und Ḟ_L = τ₀′X₀ mit τ₀′ = −λ(P_c′). Mit (25.8) sind das a_c a_y und a_c a_x.
- **(26.16):** die vier ersten Fehler der Summanden von ∇s und ihre Summe 2a_c(a_y p − a_x v₀). Mit L4 für das Tripel (siehe unten) folgt Q(s) = a_c(a_x v₀ − a_y p). Q(s) verschwindet auf Y, weil in (26.18) jeder Term einen Faktor c_i trägt und c_i|_Y = 0 gilt. Also liegt Q(s) in U.
- (26.17): Bei a_y = 0 läge a_x v₀ ≠ 0 in L ∩ U = 0. Also ist a_y ≠ 0 und a_x v₀ − a_y p ein Nichtnullvektor in E ∩ U. Daraus folgt q_Y ≤ 1, wegen v₀|_Y ≠ 0 also q_Y = 1. Weiter B(a_x v₀ − a_y p) = −a_y bζ.

## Nur gelesen, nicht nachgerechnet

- L4 für ganze Syzygientripel, also Q(s) = −u(∇s)/2 für u(s) = 0. Das ist das Gegenstück zu 2w_i(c) = −u_i(c^d) aus Teil 0, aber auf Tripeln. Der Ausschluss von q_Y = 2 hängt daran.
- (25.8), also λ(P_c′) = −a_c a_x und μ(P_c′) = −a_c a_y. Auch daran hängt der Ausschluss. Ohne (25.8) bekäme Q(s) andere Koeffizienten.
- Die zweite Fehlerformel in (26.13) und (26.18).
- §2: (26.5)–(26.8) und (26.10)–(26.12). Darunter das Argument für a_x ≠ 0 über die projektive Klasse von f vor Adjunktion von T. Es wirkt mir heikel, wird für (26.17) aber nicht gebraucht.
- §3.2 und §3.3: (26.19)–(26.21), der Rohgeradenträgerfilter und die Nichtaffinität von b₀ auf B_*.

## Anmerkungen

- Die Tabelle in der Kurzfassung an Justus nennt den Ausschluss nur „q_Y = 2“. In der Datei steht zusätzlich a_y = 0. Beides ist derselbe Schluss.
- Der Fortschritt dieser Runde ist ein Unterfall innerhalb eines Profils. Für (1,1,1,1,1) gibt der Text zwei kleinste fehlende Aussagen an: B(a_x v₀ − a_y p) = 0 im Rangabfall und einen Widerspruch zum Rohgeradenträger im reinen Lift.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Abgelegt unverändert, wie von Justus übergeben.
