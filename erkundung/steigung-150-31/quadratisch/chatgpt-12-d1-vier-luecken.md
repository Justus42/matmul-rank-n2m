Außerhalb der Stufen, ungeprüft, kein Status.

# Defekt d = 1: Starrheit und verschärfter Kettenhaushalt

Stand: main `3e38c36a4006c673f8ea3581c8e823b6647db339`, 03.12.2026. Ein gemeinsamer generischer Scherrahmen mit SC, FE, 2≠0; alle Defekte und Ränge in diesem Rahmen. Kein neuer Rahmenwechsel, keine Lean-Formalisierung.

**Ergebnis:** Ein allgemeiner Defekt-eins-Satz liefert bei g=0 sogar s≤3, unabhängig von h*. Damit entfällt m=15 vollständig und das erste Tupel von m=16. Ein zusätzlicher Ketten-Schnitt schließt das zweite Tupel von m=16 aus. Das dritte bleibt offen. Der positive Projektionsfall bei m=10 und die drei d=1-Tupel bei m=11 bleiben ebenfalls offen.

## 1. Bewiesen: Verschärfung der Starrheit (D1a)

Bei d=1 ist d_Ω entweder 0 oder 1. Für d_Ω=0 gilt Astras verallgemeinertes K52, also 6n≤k−g und s=0. Das widerspricht sämtlichen angegebenen d=1-Tupeln (auch dem mit s=0).

Sei jetzt d_Ω=1. Schreibe N=U⊕Z, M=K″∩F^Ω, V=M/N und W=F^Ω/M. Es gilt dim V=1, dim W=τ. Definiere wie in FP4:

```text
T_i: V → W, [x] ↦ [a_i x],
C_i: J → V, j ↦ [c_i j],
T_1 C_2 = T_2 C_1.
```

Für η≠0 in V sei R=dim span(T_1η,T_2η) ∈ {0,1,2}.

**R=2.** Nach dem Starrheitslemma aus chatgpt-11 ist N unter a_1,a_2 invariant: Für x∈N und [a_i x]=β_i(x)η modulo N liefert Kommutativität β_2(x)T_1η=β_1(x)T_2η. Beide β_i sind null. Ebenso liefert T_1C_2=T_2C_1 nun C_1=C_2=0, also c_i J⊆N.

Wähle c_λ auf Ω nirgends null. FE macht die Multiplikatoren a_i,b_i,c_i und den Kehrwert von c_λ auf Ω zu Faserfunktionen. Durch Interpolation stabilisieren sie N. Aus c_λJ⊆N folgt deshalb J|Ω⊆N (Restriktion mit Nullfortsetzung). Damit liegen auch S|Ω und Θ(J³)|Ω in N. Nach T7 spannen K′ und Θ(J³) den ganzen Umgebungsraum; wegen dim(K′/S)=g folgt:

```text
1+τ = codim(N,F^Ω) ≤ g.
```

Andererseits τ≥2, da R=2. Also R=2 ⇒ g≥3. Insbesondere ist dieser Zweig in **allen** vorgelegten Tupeln unmöglich, nicht nur in dem Haushalt aus chatgpt-11. Zudem impliziert die Invarianz b₀Z⊆N und damit t_all=0 nach Astra (4a).

**R=0.** Hier ist M a-invariant, also b₀M⊆M und t_all=0. Dasselbe Erzeugungsargument mit M statt N (c_i J⊆M genügt) gibt τ≤g.

**R=1.** Es gibt eine nichttriviale Linearkombination ℓ₀=μ₁a₁+μ₂a₂ mit T_μ=0. Dieselbe Kommutativitätsrechnung liefert ℓ₀N⊆N; nach Definition gilt ℓ₀M⊆M. Die μ_i dürfen von z abhängen; es wird nicht nach z in dieser Richtung abgeleitet. Ist t_all>0, liefert die Stabilisatorzerlegung FP3 genau einen nichtinvarianten Block, weil die Summe der lokalen Kodimensionen δ_B höchstens 1 ist. Dieser liegt auf einem Niveau von ℓ₀, enthält mindestens drei kollineare a-Fasern und b₀ ist darauf nicht affin in a. FP5 reduziert seinen primitiven linken Nullvektor auf Grad 0 oder 1.

Insbesondere gilt ohne die zusätzliche Voraussetzung t_λ>g_λ aus FP4:

```text
(D1a) d=1, t_all>0 ⇒ d_Ω=1, R=1,
       genau ein nichtinvarianter kollinearer Ausnahmeblock.
       R=2 ⇒ g≥3; R=0 ⇒ t_all=0 und τ≤g.
```

Achtung: t_λ=0 ist nicht gleichbedeutend mit t_all=0. Bei g=1 kann t_λ=2 auftreten; (4c) erlaubt dies. Der Ausschluss des m=10-Unterfalls t_λ=0 aus chatgpt-9 bis -11 wird nicht ohne dessen Spezialvoraussetzungen auf andere Tupel übertragen.

## 2. Bewiesen: Allgemeiner Fehler- und Kettenhaushalt (D1b)

Setze Δ_H=ρ_H−2s wie in K33/Q22 und V₁={h∈V₀:a_i h∈V₀ für i=1,2}. Schreibe ε=dim E_λ, ω=dim W_λ, ν=dim(E_λ|Y). Für d=1 gilt L3a: dim E≤2g+3. Weil E_λ⊆E und dim(E_λ∩U)=ε−ν, gilt der zusätzliche Haushalt

```text
q_Y = dim(E|Y) ≤ 2g+3−ε+ν.
```

Q18, L5, Q19, Q20, Q46 (= dim E_e≤2r_e, T-46) liefern wie zuvor:

```text
6n−dim HP₂ ≤ 6(b_e+r_e)+q_Y
             ≤ 12ε−6ν+q_Y
             ≤ min(12ε+h*−2ν, 11ε+2g+3−5ν).
```

Hier ist ε≤d_Ω+t_λ≤g+2. Benötigt wird nicht die volle exakte Formel Q14: Schon deren elementare untere Kernabschätzung genügt. Die 3ρ_H-dimensionalen Matrizen, deren drei Zeilen lineare Relationen auf H sind, liefern durch Symmetrisierung quadratische Relationen; der schiefsymmetrische Kern ist genau V₀ (eine solche Matrix wird durch ihren (1,2)-Eintrag parametrisiert). Bei 2≠0 folgt dim K₂(H)≥3ρ_H−s=5s+3Δ_H. Dies ist 6n−dim HP₂≥5s+3Δ_H. Zusammen mit HP₂⊆S ergibt sich:

```text
(D1b) max(6n−(k−g), 5s+3Δ_H)
      ≤ min(12(g+2)+h*−2ν, 13g+25−5ν).
```

Insbesondere ist c=min(24+h*,25) bei g=0 eine unbedingte Korrektur zu K52 für d=1. Der wichtigere Gewinn ist die Kettenkomponente links. Nach K33 gilt Δ_H≥s−dim V₁. Für s≥4 gilt stets Δ_H≥3: Bei dim V₁≤1 unmittelbar; bei dim V₁≥2 liefert Wachstumslemma II dim(V₁P₁)≥dim V₁+3 und V₁P₁⊆V₀. Somit:

```text
(D1c) d=1 ⇒ s ≤ max(3, floor((13g+16)/5)).
      Insbesondere g=0 ⇒ s≤3 (ohne Schranke an h*).
      Bei g=1 folgt s≤5.
```

**Kleinere Budgets in den Projektionszweigen.** Ist t_λ=0, so ε≤1 und 5s+3Δ_H sowie 6n−(k−g) sind höchstens min(12+h*−2ν, 2g+14−5ν). Ist sogar t_all=0, folgt E⊆S∩L₀, also dim E≤1 nach L1. Dann q_Y≤1−ε+ν und die gleiche Rechnung gibt die stärkere allgemeine Schranke

```text
(D1d) d=1, t_all=0 ⇒ max(6n−(k−g), 5s+3Δ_H)≤12.
```

Für s≥3 widerspricht dies bereits 5s≥15; bei s=2 und n<6 liefert K37/K33 Δ_H≥2, also 16>12. Insbesondere können die Zweige R=0 und R=2 (falls überhaupt möglich) bei diesen Profilen nicht überleben.

## 3. Bewiesen: Zusätzlicher Schnitt für n≤8 (D1e)

Für zwei unabhängige h,h′∈V₁ gilt hP₃,h′P₃⊆J, also nach K35 unabhängige Monome bis Grad 4 auf h. Ich zeige dim(hP₂∩h′P₂)≤3.

Wähle Darstellungen h f_j=h′ g_j einer Basis des Schnitts, mit homogenen quadratischen Polynomen f_j,g_j in drei Variablen (Auswertung bei (1,a₁,a₂)). Durch Elimination und K35, D=4, gilt f_i g_j=f_j g_i bereits im Polynomring. Kürze ein nichtnulles Paar f_i,g_i durch seinen größten gemeinsamen Teiler zu teilerfremden gleichgradigen p,q. Jedes Paar ist dann (p r_j,q r_j). Der gemeinsame Grad von p,q ist mindestens 1: Andernfalls würde ein nichtnulles quadratisches Polynom eine nichtnullige Linearkombination von h,h′ aus H annullieren, entgegen K35b. Somit haben die r_j Grad höchstens 1 und spannen höchstens drei Dimensionen. Das beweist die Schnittschranke.

Weil hP₂+h′P₂⊆H, wäre n≥6+6−3=9. Folglich gilt:

```text
(D1e) n≤8 ⇒ dim V₁≤1 ⇒ Δ_H≥s−1.
      n<6 ⇒ dim V₁=0 ⇒ Δ_H≥s (K37).
```

Der Schnitt verwendet K35 für Grad 4, nicht nur die in Lean bereits bearbeiteten Spezialfälle K35a/b. K35 ist als Prosasatz vorhanden; keine neue Formalisierung beansprucht.

## 4. Anwendung auf die vorgelegte Restliste

Alle d=1-Tupel haben e=0. Die folgende Rechnung verwendet D1b (mit ν=0 als günstigstem Fall) und D1e; für n<6 gilt zusätzlich Δ_H≥s. Die Spalte Budget ist min(12(g+2)+h*,13g+25).

| m | (v,g,d,e,h*,n,s) | 6n−(k−g) | Untergrenze 5s+3Δ_H | Budget | Ergebnis |
|---|---|---:|---:|---:|---|
| 10 | (3,0,1,0,0,4,1) | 5 | 8 | 24 | offen, t_λ=1 (t_λ=0 nach chatgpt-9–11 ausgeschlossen) |
| 11 | (3,0,1,0,1,4,1) | 3 | 8 | 25 | offen |
| 11 | (3,1,1,0,0,5,2) | 10 | 16 | 36 | offen, t_λ≥1 |
| 11 | (4,0,1,0,0,4,0) | 3 | 0 | 24 | offen |
| 15 | (3,0,1,0,0,7,4) | 14 | 29 | 24 | **ausgeschlossen** |
| 16 | (3,0,1,0,1,7,4) | 12 | 29 | 25 | **ausgeschlossen** |
| 16 | (3,1,1,0,0,8,5) | 19 | 37 | 36 | **ausgeschlossen** |
| 16 | (4,0,1,0,0,7,3) | 12 | 21 | 24 | offen, t_λ=1 |

Für m=15 und das erste m=16-Tupel genügt bereits D1c. Für das zweite m=16-Tupel ist D1e entscheidend. Beim letzten m=16-Tupel sind d_Ω=1, R=1 und t_λ=1 zwingend: t_λ=0 gäbe höchstens 12, gegenüber mindestens 21. Außerdem Δ_H∈{2,3}; Δ_H≥4 wäre unmöglich. Falls V₁=0, gilt Δ_H=3, und der Haushalt 24≤24 erzwingt ν=q_Y=0, ε=ω=2 und b_e+r_e=4. Dies ist eine notwendige Bedingung, kein realisiertes Verfahren.

## 5. Skizze / offen: der tatsächlich verbleibende Ausnahmeblock

FP5 unterscheidet den festen linken Rang-zwei-Block (Grad 0) und den bewegten Block (Grad 1). Die mögliche neue Normierungszeile im Grad-1-Fall kann an einem Rang-eins-Summanden identisch null sein. Selbst ohne dieses Hindernis bleiben bei der Umnormierung n,s,h*,e neu zu bestimmen; die alten Profile dürfen nicht weiterverwendet werden. Ein allgemeines Verschwinden von t_λ oder eine ausreichend kleine Schranke für das projizierte zweite Fehlerbild im R=1-Zweig ist noch nicht gezeigt. Der vorliegende Satz schließt deshalb nicht alle d=1-Tupel aus. Für m=16 ist der letzte Haushalt aus §4 das kleinste nächste Angriffsziel.

Die beiden d=0-Tupel mit s=0 werden auftragsgemäß nicht weiter untersucht: Für m=10 lässt K52 18≤19 zu, für m=11 18≤21. K52 macht dort alle bewegten Fehler null und die quadratische Auswertung auf H injektiv; ein zusätzlicher struktureller Ausschluss bleibt erforderlich.

**Status:** D1a–D1e und die angegebenen Ausschlüsse sind ausgeführte Prosaherleitungen aus den vorhandenen Sätzen, noch unabhängig gegenzulesen. Keine Neuheitsbehauptung, keine Repository-Änderung, kein Lean-Lauf. Die Restliste ist als vorgegeben übernommen, nicht neu enumeriert.

Quellen (Repository-Stand wie oben): `erkundung/astra-lage-3/antwort.md`, (3)–(5); `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md`, FP3–FP5; `chatgpt-11-m10-starrheit.md`; `chatgpt-4-kette.md`, K33/K35/K37; `chatgpt-5-m9.md`, Wachstumslemma II; `chatgpt-2-606-125.md`, Q14/Q18–Q20/Q22; `uebergabe-chatgpt.md`, L1–L5.
