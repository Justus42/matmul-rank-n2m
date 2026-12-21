# V-A10-LEAN – A₁₀ über F₂ in Lean, Abbruch nach der Profilreduktion

- **Ziel (offen):** `50 ≤ YangBounds.tensorRank (ZMod 2) 3 2 10` in Lean ohne `sorry`, außerhalb der Stufen. Auftrag `erkundung/char2-allgemein/auftrag-opus-lean-f2-restprofile.md`, Ziel 2.
- **Erreicht (hergeleitet, in Lean):** `binary_ten_rank_zmod_two_of_no_A10` in `erkundung/char2-allgemein/lean/paket-f2-rest/BinaryRestProfiles.lean`. Der Satz gibt die Schranke unter genau einer Voraussetzung: Kein binärer Rahmen der Länge 49 hat einen bewegten Rahmen mit dem Profil A₁₀ = (v, g, d, e, h*, n, s) = (3, 0, 0, 0, 2, 3, 0). Alle anderen Profile und alle kürzeren Längen sind in Lean erledigt (`binary_rest_profile_ten`, `binary_slope`).
- **Offenes Ziel (Lean-Aussage):**
  `∀ (alg : BilinearAlgorithm (RatFunc (ZMod 2)) 3 2 10 49) (M : BilinearAlgorithm (RatFunc (RatFunc (ZMod 2))) 3 2 10 49), BinaryFrame alg → Moves alg M → Scaled M → FiberProp M → (v M, g M, d M, e M, hStar M, n M, s M) ≠ (3, 0, 0, 0, 2, 3, 0)`.
- **Gewählter Weg (vermutet machbar):** Fables straffer Weg (`erkundung/a10-a12/fable-beweisarchitektur.md` §§1–6, Kette K3–K8 in §9.1). Er braucht in dieser Reihenfolge:
  1. Rahmenbrücke K3: g = d = 0 ⇒ |Ω| = m + 1 = 11, und Ω des bewegten Rahmens ist Ω des binären Verfahrens. Im Hauptbaum liegen `Om` (`K327Defs.lean`) und `qOm_le` (`SlopePairSpace.lean`); die Rückübertragung auf das Ausgangsverfahren fehlt.
  2. Wörterbuch K4 über F₂: Farben, (W0)–(W3), Zählidentität r = 6m − |Ω| + σ/2, Gestalt straffer Verfahren (T1)–(T4).
  3. Einsetzen K5 (Lemma S, S1, S2). Der Eingang R_{F₂}(⟨3,2,k⟩) ≥ 5k für k ≤ 9 liegt jetzt für binäre Verfahren in Lean vor: `binary_length_ge_five_mul` (dasselbe Paket). B-045 wird dafür nicht gebraucht, solange die Einschränkung binär bleibt.
  4. Punktdirektheit K6 (Lemma H, Lemma P; bei m = 10 ist e_c = 0).
  5. Relationen K7: R1 (b ≥ 2), (G), (L), (S).
  6. Aufzählung K8 (Satz 2): keine Relation mit höchstens acht Stellen. Fable rechnet das in Python (12 s) über bis zu 979 776 Multimengen; in Lean wäre das eine `decide`- oder Zertifikatsrechnung.
- **Hindernis (Aufwand, nicht mathematisch):** Fable schätzt K3–K8 für m = 10 auf 6–11 Sitzungen (§10 dort). Das passt nicht in die acht Rechenblöcke des Auftrags. Ein mathematisches Hindernis habe ich nicht gefunden; ich habe K3–K8 aber auch nicht begonnen.
- **Was nicht hilft (hergeleitet):** Die Profilarithmetik allein (DIM1, DIM2, s = 0, `six_n_le_S`) schließt A₁₀ nicht aus: dort ist 6n = 18 ≤ dim S = 19. Auch `first_budget` und das Kubik-Lemma sagen bei s = w = 0 nichts Neues.
- **Runde und Datum:** Auftragsnummer `opus-lean-f2-restprofile`, 21.12.2026.
