> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 15:37
> - Batch: Auftrag claude:msgbatch_011oEKA72Q9j867kZZk3yNAk, abgegeben 10.12.2026, 15:26, fertig 10.12.2026, 15:31
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 39.667 · Ausgabe 38.938 (davon Denken 34.781)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,94 US-$ (Eingabe 39.667 × 4 $/M, Ausgabe inkl. Denken 38.938 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

**Kurzbefund.** In den fünf Bausteinen habe ich keinen Rechenfehler gefunden. Alle hängen aber an Eingaben, die diese Datei nur übernimmt: Profil (2), „T8", die reine Diagonalrelation und der Satz „bei d=0 mit FE". FE ist im Text eine Rahmenannahme, keine Herleitung. Die als (26) bezeichnete Defektgleichung steht nicht in dieser Datei. Die Quelldateien lagen mir nicht vor; die Nebenrechnungen unten stammen von mir und sind selbst ungeprüft.

| Baustein | Fundstelle | Einstufung | Fehlender Satz / Korrektur |
|---|---|---|---|
| 1a. SC | §0 Abs. 1 (nur der Name); Inhalt indirekt in (10), §4.1, §6.1 („SC-Normierung") | angenommen, nicht definiert (Darstellungsmangel) | Definition fehlt. Erschließbar: a₀=1 an allen Stellen; Ω: a×b≠0; Y: b=b₀a. |
| 1b. FE | §0 Abs. 3 („Bei d=0 mit FE …"); §2.4 („prüfe SC/FE"); §3.3 Nr. 3 | angenommen; echte Lücke, wo „[a_L] ist kein Y-Punkt" als Tatsache benutzt wird | Inhalt nur in §3.3 Nr. 3: „keine gemeinsame Ω-/Y-Faser, gleiche normierte α auf mehrfacher Ω-Faser", dort als hinzuzufügende Bedingung. |
| 2a. 𝓥 = Kern der Diagonalkontraktion | §2.1 (𝒳), §3.1 (𝓥=𝒳^⊥) | hergeleitet; A₉-Gestalt nicht ausgeschrieben (Darstellungsmangel) | Für j=0: 𝓥={s∈F³⊗F³⊗F³ : s_{ikl}=s_{kil}, Σᵢ s_{iii}=0}, dim 17. Gemeint sind symmetrische Tensoren, nicht das Bild der Symmetrisierung. |
| 2b. 𝓥=⊕X_P, X_P=P²⊗G_P | §3.2 Abs. 1–2, (21) | hergeleitet relativ zu T8, U=0, C=K′⊕F^Ω (alle übernommen) | Für j=0: 𝓥_P=P⊗P⊗(P^[2])^⊥, also G_P⊆(P^[2])^⊥, d_P∈{1,2}, \|Y_P\|=2d_P. Steht nicht wörtlich im Text. |
| 2c. T,N, Blocktreue | (20) in §3.1; §3.2 nach (21); (22) | hergeleitet; Wohldefiniertheit hängt an (11) | siehe Absatz B |
| 3. Ω-Gestalt | §0 Abs. 4 (übernommen); §2.2 nach (14); (10), (18), (19) | hergeleitet relativ zu Diagonalrelation und (11) | Für j=0: z=λa⊗a⊗n^[2], Pfad (19) mit s=x, t=1: λ(xa+b)^{⊗2}⊗n^[2]. Die Aussage λ≠0 an allen zehn Stellen fehlt im Text. |
| 4. Kubische Unisolvenz | §2.3 Abs. 2 | hergeleitet; tragender Schritt nur implizit, Erweiterungsfrage unerwähnt (Darstellungsmangel) | siehe Absatz D |
| 5a. (23), Eigenbasis | §3.2 nach (22) | hergeleitet | — |
| 5b. (26) | §3.4 | anderer Inhalt | (26) lautet hier span{pr_P z_ω}=X_P. Eine Gleichung „A_n z = s k" kommt nicht vor. |

**A. SC/FE (echte Lücke).**
- **Status im Text:** SC und FE werden nirgends definiert oder hergeleitet. FE ist Teil des übernommenen Rahmens und in §3.3 Nr. 3 ausdrücklich eine Zusatzbedingung („Falls ein SC/FE-Rahmen verlangt wird, ergänze …").
- **Naheliegende Herleitung, nicht im Text:** Die Scherung ist a↦a+zb (Anhang A). Y-Punkte bleiben projektiv fest, weil b∥a. Stammt das Verfahren aus k und ist z transzendent, so ist [a_L+zb_L] nicht k-rational und daher kein Y-Punkt. Das wäre an restprofile §0 zu prüfen.
- **Grenze:** Das gilt nicht für spezialisierte oder „skalierte" Rahmen (§3.3, §8, endliche Körper). Dort bleibt FE eine Bedingung.
- **Verwendung:** Innerhalb dieser Datei geht FE nur über den Satz in §0 ein. Blockzerlegung, (23) und (26) benutzen die Trennung von Ω- und Y-Fasern nicht.

**B. Tragende Kette (3)/(11) (Lücke gegenüber der Quelle, vermutlich schließbar).** Dass l_t und n_t^row in 𝓥 liegen, braucht (11). Daran hängen die Existenz von T,N, die Gleichung (13) und die Ω-Gestalt. Der Text stützt (11) nur auf „bei d=0 mit FE". Meine Nebenrechnung:
- Für ξ∈𝒳 liegen e₁=Lmat·ξ und e₂=Nmat·ξ in K′ (Brent-Spalten).
- Auf Y gilt e₂=β·e₁. Also liegt e₂|_Y in W∩βW=0, somit e₂∈U=0.
- Da β auf W injektiv ist, folgt e₁|_Y=0, somit e₁∈U=0.
- Aus (11) für die Koszul-Syzygien an einer Ω-Stelle folgt p|_H=−b⊗h, wegen a×b≠0.

Danach folgten (11) und die Normalform (10) allein aus U=0 und F^Y=W⊕βW, ohne direkte Verwendung von FE und charakteristikfrei. FE könnte dann höchstens in (2) oder T8 stecken. Diese Rechnung sollte gegengelesen und im Text ergänzt werden.

**C. Reine Diagonalrelation (übernommen, hier nicht prüfbar).** §0 übernimmt aus der „Kernschranke der Vorarbeit" zweierlei:
- Bei L=17 ist der quadratische H-Kern eine reine Diagonalrelation.
- Ihre drei Koeffizienten sind unabhängig und als H-Basis wählbar.

Beides ist für Baustein 3 und 4 wesentlich. Mit Kreuztermen oder abhängigen Koeffizienten gäbe es weder h=λn^[2] noch die Monomgestalt der Θ-Matrix. Nachgerechnet habe ich nur das Folgende: L=17 ist bei m=9 erzwungen (S=HP₂, dim S=17), und „diagonal" ist in Charakteristik 2 koordinateninvariant. Die Folgerung h⊥a^[2],b^[2] ⇒ h=λn^[2] stimmt, weil a^[2]×b^[2]=(a×b)^[2].

**D. Unisolvenz (Darstellungsmangel, kein Fehler).** Das „Daher" in §2.3 überspringt den eigentlichen Grund. Die Kette lautet:
1. Θ:𝒳→F^Ω ist bijektiv (§2.1, gestützt auf Z=F^Ω und |Ω|=m+1 aus (2)).
2. Für m=9 ist die Θ-Matrix gleich diag(λ_ω)·M·C. Dabei ist M die 10×10-Matrix aller kubischen Monome in n_ω und C eine feste invertierbare Spaltenkonvention.
3. Die Monomgestalt kommt aus neun Koszul-Spalten λn_in_l² und der Spalte Σa_ib_ih_i=λn₀n₁n₂. Diese Identität habe ich in der Karte a=(1,0,u), b=(0,1,v) nachgerechnet; sie gilt nur in Charakteristik 2.
4. Also ist λ_ω≠0 für alle zehn Stellen und det M≠0.

Zu den drei Fragen:
- **Woraus folgt sie?** Aus der Θ-Bijektivität, der Ω-Gestalt und der Diagonalrelation. Die Bijektivität lässt sich nach meiner Nebenrechnung auch direkt stützen: Die b_t⊗q_t spannen wegen des vierten Brent-Blocks E_out auf, Y-Stellen liefern βz∈𝓥, und dim E_out/𝓥=10=|Ω|.
- **Ohne Zusatzannahme in Charakteristik 2?** Es geht keine Lageannahme ein. Sie gilt aber nur relativ zu den Rahmendaten |Ω|=10, dim S=17, U=0, T8 und Absatz C.
- **Über Körpererweiterungen?** Ja. det M≠0 ist erweiterungsinvariant, also verschwindet auch keine Kubik mit Koeffizienten in einem Oberkörper auf allen zehn Normalen. Der Text sagt das nicht, benutzt es aber in §6.1 stillschweigend. Unter Spezialisierung von Parametern bleibt die Aussage nicht automatisch erhalten.

Als Folge sind die zehn Normalen paarweise verschieden; jede Ω-Faser wäre unter FE einelementig.

**E. Blockzerlegung und (23) (Darstellungsmängel).**
- **Begründung der a-Invarianz:** „C ist a-invariant" ist stärker als nötig und nicht evident. Es genügt a_iK′⊆K′P₁=C zusammen mit C|_Y=W.
- **Nachgerechnete Schritte:** W=⊕W_P (invarianter Unterraum kommutierender Diagonaloperatoren), die Dualisierung zu 𝓥=⊕X_P mit dim X_P=d_P, β²z=βl−n^row, die Vertauschung der Spaltenoperatoren mit a über die Eindeutigkeit in W⊕βW, und die Blocktreue per Transposition.
- **(23):** Die Paare (z_t,β_tz_t) bilden eine Eigenbasis; das stimmt als Dualfassung von W_P⊕βW_P=F^{Y_P}.
- **Offen bleibt die Stütze:** F^Y=W⊕βW ist reine Übernahme (T8).

**F. (26) (Zuordnungsproblem).** Die hiesige (26) ist die Aufspannbedingung aus dem Faserverbot (9). Für A₉ habe ich sie nachvollzogen: (6) folgt dort schon aus der Dimensionszählung 30−27=3=dim 𝒫₁·R. Der Text nennt A₉ bei (26) nicht ausdrücklich, obwohl §1.3 es abdeckt. Eine Defektgleichung „A_n z = s k" muss aus einer anderen Datei stammen; deren Herkunft und Gegenlesung sind gesondert zu klären.

**Nicht geprüft:** die Quelldateien (restprofile §0, T8, K35a, Fable), die Umkehrung §3.3 (nur überflogen), die Anhänge und alles zu m=10, 11.
