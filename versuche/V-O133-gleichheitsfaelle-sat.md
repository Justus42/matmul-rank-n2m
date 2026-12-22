Außerhalb der Stufen, ungeprüft, kein Status.

# V-O133: Gleichheitsfälle von π′ = 4 als SAT-Modell

- Ziel: Auftrag `opus-13-3-gleichheitsfaelle` (Schritt S2 aus `erkundung/moonshots/3213-fanokern/fable-13-3-rest.md` §7), Klassen 8 bis 10 mit ŵ = 8 in einer Achterfarbe als leer nachweisen.
- Idee: Ein exaktes SAT-Modell (pycryptosat mit XOR-Klauseln) der ganzen Basis: 42 Paarprodukte, sechs Paket-Y und 16 Ω, dazu die Bedingung τ(E) ⊆ Spann. Der Rang wird über eine Linksinverse kodiert (N · M = I). Zwei Fassungen:
  1. `opus-13-3-gleichheitsfaelle/model.py`: allgemein, nur Symmetriebrechung.
  2. `opus-13-3-gleichheitsfaelle/model2.py`: Koordinaten in der Normalform X = W₀ ⊕ Ŵ₂ festgelegt; zwei volle Rangbedingungen (15 × 15 und 24 × 24) statt einer großen.
- Woran es scheiterte:
  1. `model.py` fand das Beispiel für ⟨3,2,7⟩ in 196 s (Kontrolle der Kodierung). Eine Konfiguration des 64ers, die schon eine Dimensionszählung ausschließt, blieb dagegen nach etwa fünf Minuten offen. Rangargumente sind für den SAT-Löser teuer.
  2. `model2.py` ohne die Bedingung (N1) kam für eine einzige Konfiguration in 110 s zu keinem Ergebnis. Mit (N1) sind die Konfigurationen sofort UNSAT, deren fünf reine Punkte der Fünferfarbe auf einer Geraden liegen. Alle anderen blieben bei 100 s bis 240 s je Lauf offen; das betrifft w = 8 und viele Konfigurationen mit w = 6 und w = 7.
- Was man daraus lernt: Der SAT-Löser rechnet Rangbedingungen schlecht. Besser trägt eine Aufzählung nur der Daten der Gleichheitsfarbe (Punkte R_j, Vektoren v_j), danach lineare Algebra und ein Rado-Test (`opus-13-3-gleichheitsfaelle/filt.py`, `enumc.c`). Die Farbe b und die Ω gehen dort nur über die Zahlen m_P ein.
- Runde und Datum: außerhalb der Stufen, 2026-12-22.
