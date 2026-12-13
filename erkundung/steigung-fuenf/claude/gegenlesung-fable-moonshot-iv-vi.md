> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 13.12.2026, 22:04
> - Batch: Auftrag claude:msgbatch_01XBpirGHMiNU2vFhn46QuhM, abgegeben 13.12.2026, 21:07, fertig 13.12.2026, 21:14
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 72.282 · Ausgabe 69.649 (davon Denken 65.408)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,68 US-$ (Eingabe 72.282 × 4 $/M, Ausgabe inkl. Denken 69.649 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

# Gegenlesung Moonshot IV, V, VI

**Gesamtbild.** Die neuen geometrischen Schritte in IV und V tragen nach meiner Nachrechnung, und V-cert stimmt. In VI steckt ein Fehler (Identität für |Ω| und untere Hälfte von Y2), der die späteren Folgerungen nicht berührt. Zwei Eingänge konnte ich aus den beigelegten Dateien nicht schließen: die RP-Kappe c ≤ y+g für den vollen Paarraum und die Wachstumslemmata. Alles ist Handrechnung, kein Lean-Lauf, keine Zahlentests an Verfahren.

## 1. Eingänge

| Punkt | Befund |
|---|---|
| (F), (K0), Vorzeichen | trägt. Df = −P′ξ und Dw = −P₂ξ passen zu `unscaledFirst`/`second_normalized`; der Paarkern ist K₀⊗F, ohne Division durch 2. |
| dim 𝒟 = Δ_A, q_Y ≤ ℓ₀ | trägt, selbst nachgerechnet. F^r = K′ ⊕ b₀J ⊕ b₁J ⊕ b₂J, und auf Y gilt b_i = b₀a_i, also F^Y = K′_Y + b₀K′_Y. Damit ℓ₀ = Δ_A − 2u und 2u + q_Y ≤ Δ_A. |
| c ≤ y+g, d.h. Δ_A ≤ u + 2g + 2d | Lücke gegenüber den beigelegten Dateien. `first_budget` liefert nur die DS-Fassung uS + q_Y ≤ y. Reparatur: 𝒟/DS bettet über die erste Komponente in K′/S ein, also Δ_A ≤ dim DS + g. Der Rest hängt an den Aussagen von `dS_le` und `qOm_le`, die nicht beiliegen; der omega-Schluss in `first_budget` legt dS ≤ u + d + qOm und qOm ≤ g + d nahe. |
| N11, N15, DIM | Gelten laut Lean in jedem Rahmen mit `Moves` und `Scaled`. Invarianzbehauptungen (IV §2.2) sind entbehrlich, wenn der Rahmen zuerst gewählt wird. |

## 2. Moonshot IV

| Schritt | Befund |
|---|---|
| (L), (P), (I) | trägt. Die beiden Hilfssyzygien sind echte Syzygien; ε = p_all − p_λ nutzt, dass π₂ konstant ist; dim I = 2 dim L − n − κ. |
| (Q) | trägt. ∂_L ist F-linear und verschwindet auf L₀⊗F; Pξ′ = Df hängt modulo I nur von (∂_Lξ₀, ∂_Lξ₁) ab. Rang ≤ 2ε. |
| (HΩ) | trägt. Schnitt mit U×0 in 𝒟 hat Dimension ≥ u − δ_H, davon liegen ≥ u − δ_H − 2ε in I∩DU, dann Schnitt mit DH ⊂ I. |
| (D) | trägt. a₁′ = c₁ nachgerechnet; c₁h ≡ −a₁∇h mod U; Injektivität über Γ₀(DΘ(j)) = ξ. Also 2h_Ω ≤ u. |
| N-IV, §6 | trägt unter der RP-Kappe. Koeffizienten von Hand: B und q_Y fallen weg, 73s + 24a_* + 33T + F ≤ 155y + 11g + 34v + 4h_*, dann 8115r − 39390m, gekürzt 541r ≥ 2626m. |

Die gute konstante Richtung existiert über unendlichem k: für t ∈ Ω ist (c₁(t), c₂(t)) ≠ 0, sonst hätte die Linksform Rang eins.

## 3. Moonshot V

| Schritt | Befund |
|---|---|
| G1 | trägt, wenn „maximaler Rang“ über alle λ im vollen Körper gemeint ist. Über unendlichem k gibt es dafür ein konstantes λ ∈ k³ (ein nichtverschwindender Minor ist ein Polynom in λ über k(X)). Das sollte ausdrücklich dastehen. |
| G2 | trägt. ker P(τ) ist ker P(X) mit umbenanntem Parameter; die Aussage ist linear und überlebt die Erweiterung nach k(τ)(z). |
| G3 | trägt, ist aber entbehrlich (siehe unten). |
| G4 | trägt. |
| G5 | trägt. P̃(z) = −z²P(τ+1/z) und P̃₂ = −P(τ) nachgerechnet. P̃₀ = −P₂, P̃₁ = −P₁ − 2τP₂, also derselbe Koeffizientenkern in jeder Charakteristik. c̃₁ ist bis aufs Vorzeichen der alte (0,1)-Minor durch D̃². |
| (C), Q-V | trägt. w = 0 heißt P(τ)ξ = 0, mit ξ₂ = 0 folgt aus G2 ξ₀, ξ₁ ∈ L∩L∞. Benutzt wird nur der Schnitt mit U×0. |
| H-V, U-V, N-V+ | trägt, gleiche Abrechnung wie IV mit j_Ω statt 2ε; hängt an derselben RP-Kappe. |
| Rücktransport | trägt. Alle Schritte (Erweiterung, Nullformen streichen, innere und linke Basiswechsel, Skalierung mit 1/B₀, Scherung) erhalten die Länge oder verkleinern sie; Charakteristik ≠ 2 bleibt. |

**Vereinfachung zu G3/G4.** Für x ∈ L∩L∞ liegt x′ wieder in L∞⊗F, weil L∞ konstant ist. Also liegt ∂_L(L∩L∞) in (L∞+L)/L, Dimension a. Zusammen mit dem Abzug von L₀ gilt Rang ≤ min(a, ε−a) ≤ ε/2. Der dividierte Differenzenquotient wird nicht gebraucht. Nötig bleibt nur dim L∞ ≤ dim L; das folgt daraus, dass τ + 1/z über k transzendent ist.

N-V braucht damit genau vier Rahmeneigenschaften:
- `Moves` und `Scaled`;
- c₁ ≠ 0 auf Ω;
- π₂ maximalrangig auf ker P̃₂;
- dim L∞ ≤ dim L.

## 4. V-cert nachgerechnet

L_V + 8·L₁₁ + 2·L₁₅:
- B: −4 − 8 + 12 = 0
- q_Y: −3 + 2 = −1
- y: 7 + 48 = 55
- v: 4 + 12 = 16
- s: −16 − 10 = −26
- T: −16 + 6 = −10
- g: 7, h_*: 4, a_*: −8

Mal 10, mit DIM′ eingesetzt:
- x: 550 + 26 = 576
- v: −550 + 160 + 390 = 0
- g: 70 − 130 = −60
- h_*: −550 + 40 + 130 = −380
- e: −1100
- m: −156

Mit x = 5r − 24m: 576·5 = 2880 und 576·24 + 156 = 13980. Division durch 60 gibt 48r ≥ 233m.

Die Brüche stimmen: 233/48 − 2626/541 = 5/25968 und 233/48 − 1626/335 = 7/16080. Die schwächere Kombination (4765, 23130) stimmt ebenfalls. Das Profil m = 432 macht alle drei Zeilen und DIM′ scharf; die drei Zeilen sind mit dieser Kombination also ausgeschöpft.

## 5. Moonshot VI

**Fehler in §1 und Y2.** Es gilt dim K′ = r − 3m, dim S = r − 3m − g, also ρ = 6m − r + g und Δ_A = |Ω| − ρ + g. Daraus folgt |Ω| = ρ + u + c − g und dim E_A = ρ + c − g, nicht ρ + c.

Beleg aus der eigenen Tabelle von VI, 66er-Verfahren: ρ = 39 − 26 = 13, g = 1, u = 16 − 15 = 1, c = 4 − 1 = 3. Dann ist ρ + c = 16, aber dim E_A = 15. Die behauptete untere Schranke c − u + q_Y ≤ δ_Y lautet dort 2 ≤ 1.

Korrigiert:

c − u − g + q_Y ≤ δ_Y ≤ α + 2q_Y − g, insbesondere g ≤ α + 2q_Y.

Am 66er: 1 ≤ 1 ≤ 2. Die obere Schranke von VI bleibt als schwächere Aussage richtig, und nur sie wird später benutzt. Der Fall α = q_Y = 0 gibt weiterhin C_Y = E_A und c = u, zusätzlich g = 0.

| Schritt | Befund |
|---|---|
| Y1 | trägt. |
| Y3 | trägt. |
| H-VI | trägt. h ↦ ∇h mod J_Ω ist F-linear und injektiv, also h_Ω + b_Ω ≤ u. |
| N-VI, VI-cert | trägt. |
| Affine Verbesserung | trägt bedingt auf V und auf das Wachstumslemma für Unterräume von H (`degree_one_growth`, nicht beigelegt; Hypothesen prüfen). Für 432 ∤ m ist Gleichheit schon wegen v = m/432 ausgeschlossen; das Lemma wird nur für 432 \| m gebraucht. |
| (WΩ), (W0) | trägt. |
| COMP | trägt. Auf G₀ verschwinden alle Y-Terme; r′ ≤ 3b + u; die Auswahl von r′ Produktformen verdoppelt nichts. |
| §4.4 | trägt. Q′ ist injektiv, also s′ ≥ dim Ŵ; die Grenzwerte r′/b → 5, s′/b → 1, g′/b → 1 folgen aus DIM′ und COMP. Die Reduktion braucht das Wachstumslemma nicht. |

## 6. Urteil zur Lean-Reife von N-V samt V-cert

Die Papierkette trägt, und V-cert ist ein reiner `linear_combination`-Schluss. Für ein Erkundungspaket halte ich das für reif, wenn vorher drei Schnittstellen festgezogen sind:

1. **RP für den vollen Paarraum** als eigenes Lemma: dim 𝒟 = Δ_A und Δ_A ≤ u + y + g, letzteres aus den DS-Lemmata plus g.
2. **Q-V mit der Vereinfachung** aus Abschnitt 3, also ohne G3.
3. **Rahmenexistenz getrennt**: N-V zuerst als bedingte Aussage unter den vier Rahmeneigenschaften, die Existenz eines solchen Rahmens als zweites Lemma. Dort liegt der eigentliche Aufwand (generische Kontraktion, Umparametrisierung X = τ + 1/z, dritte `RatFunc`-Schicht).

Als erste Etappe bietet sich N-IV an: gleiches Skelett, braucht nur die ersten beiden Rahmeneigenschaften und liefert schon 541r ≥ 2626m. Außerdem müssen die Rohidentitäten aus `SlopeBrentMoving` (derzeit `private`) öffentlich gemacht werden.
