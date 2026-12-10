> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 15:59
> - Batch: Auftrag claude:msgbatch_01Cu3zTCTaJ562kGXGxKd5yL, abgegeben 10.12.2026, 15:43, fertig 10.12.2026, 15:46
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 38.436 · Ausgabe 29.950 (davon Denken 25.936)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,75 US-$ (Eingabe 38.436 × 4 $/M, Ausgabe inkl. Denken 29.950 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

**Kurzbefund.** Die Nebenrechnung trägt für das Verschwinden der Fehlerpaare in der A-Familie, wenn man zwei Sätze ergänzt. Der Schlusssatz „allein aus U = 0 und T8, ohne FE" trägt so nicht: (10)/(11) brauchen weitere Eingaben, und die Eindeutigkeit des m = 9-Profils hängt über P11 weiter an FE. Drei Bezüge des Auftrags passen nicht zur Datei: „T8" und „F^Y = W ⊕ βW" kommen dort nicht vor, „(2)" ist dort kein Profil, und SC/FE sind in keiner der beiden Dateien definiert.

Meine Lesart, wo die Dateien nichts hergeben: W := K′|_Y, β := b₀|_Y, e₁/e₂ := erster/zweiter Brent-Fehler, 𝒳 ⊇ J³₀; die Marken (10), (11) lese ich als die der Datei.

| Baustein | Fundstelle | Einstufung | Fehlender Satz / Korrektur |
|---|---|---|---|
| 1. T8 | Nicht in der Datei. Nächstliegend §3, Absatz vor (15) („F^Y = K′_Y + b₀K′_Y") und (15) | Lücke (Aussage fehlt); aus §3 herleitbar, von mir nachgerechnet | Das W der Datei ist V₀ = 0 (s = 0). Ergänzen: „Für g=d=q=u=0 ist ℓ₀=0, also K′_Y ∩ b₀K′_Y = 0 und b₀ auf K′_Y injektiv; mit \|Y\| = 4m−2 = 2·dim K′ folgt F^Y = K′_Y ⊕ b₀K′_Y." |
| 1a. V = K′ ⊕ Θ(J³), V = C + b₀K′ | §3, Absatz vor (15) | angenommen (steht unter „hergeleitet", ohne Herleitung und Quelle) | Quelle nachtragen. Dimensionen stimmig: (r−3m)+3m = r. |
| 2. U = 0 | §2.2, Satz „q=0, U⊆L₀=0" | hergeleitet aus angenommenem (1) (dim L₀ = g+d) und (3) (q ≤ g+d) | Zwischenschritt: „q=0 ⇒ F^Ω ⊆ C ⇒ b₀U ⊆ C ⇒ U ⊆ L₀". Angeben, ob q=0 aus (3) oder aus P11 (FE) stammt. |
| 3a. Dreieckskopplung (8) | §2.1, übernommen aus C16 | angenommen; direkt nachgerechnet | Gilt auf Ω genau dann, wenn Σ a_i a_k ψ(T_ik) = 0, also für Einträge in E. Die Voraussetzung x ∈ K₂(E) fehlt; bei d=0 unschädlich (E=H). |
| 3b. Kern rein diagonal | §2.1, Absatz nach (8) | hergeleitet (nachgerechnet) | Eingaben: Fehlerfreiheit, Θ injektiv auf J³₀, s=0. |
| 3c. (9), (10) | §2.1 | hergeleitet (nachgerechnet) | w_Brent ist nirgends definiert; mit w_Brent(j) = Σ b_i π(j_i) stimmt (9). |
| 3d. Drei Koeffizienten unabhängig | §2.1, zwei Absätze nach (10) | hergeleitet (nachgerechnet) | Σ n_i z_i = Θ(Δ(−z₂, z₁, −z₀)); Eingabe dim Δ(H³) = 3n−s. |
| 3e. dim K₂(H) ≤ 1 | (11) | laut Lesenotiz schon geprüft | nicht wiederholt |
| 3f. L = 17, Tripel als H-Basis | §2.1 Ende; §2.2, Absatz „Wähle J=HP₁⊕G₀" | hergeleitet | L ≤ dim S = 17 (HP₂ ⊆ JP₁) und k_H = 9 aus (6). |
| 4. Profil m = 9 | §1 Tabelle (A₉), Skript `profiles`, (12). „(2)" der Datei sind die Fehler-/Liftidentitäten | Werte hergeleitet; Eindeutigkeit hängt an FE | siehe Absatz D |
| 4a. \|Ω\| = 10, dim S = 17 | (1), (12) | hergeleitet (nachgerechnet) | dim S = 44−27 = 17; ρ_J = 27−17 = 10; F^Ω = Z ⊕ U = Z; \|Y\| = 34; h* = 10−9 = 1. |
| 5a. Inhalt von SC/FE | §0, §5 (L3, vor (20)), §8 | angenommen, nicht definiert | Definition und Quelle nachtragen; „[a_L] ist kein Y-Punkt" steht in keiner der Dateien. |
| 5b. Verwendung von FE | P11 (§0 nach (3)); L3; (20); §5.1; Skript | in der A-Familie nur über P11 | siehe Absatz E |
| 5c. Nebenrechnung | Allgemeine Form schon in §3 nach (15): Paarraum hat Dimension 2u+ℓ₀; (17) | Kern trägt; zwei Lücken | siehe Absätze B, C |

**A. T8 (echte Lücke in der Zuordnung).** Die Datei enthält nur die Summe F^Y = K′_Y + b₀K′_Y und die Formel ℓ₀ = g + d_Ω + q − u, beide unter der Überschrift „für d=1". Die Anwendung auf d=0 wird nicht ausgesprochen. (14) und (15) habe ich per Rang-Nullität nachgerechnet; sie stimmen. Für die A-Familie ergibt sich ℓ₀ = 0 und damit die direkte Zerlegung. Sie hängt an 1a, an U=0 und an |Ω| = m+1.

**B. „β auf W injektiv" (echte Lücke, schließbar).** Aus W ∩ βW = 0 und W + βW = F^Y folgt die Injektivität nicht. Sie folgt erst aus der Zählung |Y| = 2·dim K′ (bei m=9: 34 = 2·17), wobei dim K′_Y = dim K′ schon U=0 benutzt. Gleichwertig ist ℓ₀ = 0 aus (15). Die Nebenrechnung benutzt damit auch (12), nicht nur U=0 und T8.

**C. „Allein aus U=0 und T8, ohne FE" (echte Lücke).** Die Schritte e₂|_Y ∈ W ∩ βW = 0, e₂ ∈ U = 0, dann e₁ = 0 sind richtig. Vorausgesetzt ist dabei:
- **Paareigenschaften:** e₁, e₂ ∈ K′ ist in §3 nur behauptet. e₂ = b₀e₁ auf Y folgt für Richtungsfehler aus (2), dritte Zeile, weil c_λ auf Y null ist.
- **Umfang von 𝒳:** 𝒳 muss die Koszul-Syzygien (a_i h, −h, 0) mit h ∈ H, die Syzygie T_x·a und das Diagonaltripel enthalten. Ich habe nachgerechnet, dass u_i(h) der erste Brent-Fehler von (a_i h, −h, 0) ist.
- **Fehlender Satz zu ψ:** „Aus u_i = w_i = 0 folgt c_i ψ(h) = 0 für i=1,2; auf Ω ist (c₁,c₂) ≠ 0, weil n₀ = a₁c₂ − a₂c₁; also ψ|_H = 0, E = H, EE = 0."

Damit ersetzt die Nebenrechnung P11 innerhalb der A-Familie. Für (10)/(11) bleiben aber weitere Eingaben nötig:
- (8) oder die direkte Rechnung aus 3a,
- Θ-Injektivität auf J³₀ mit Z ⊆ F^Ω,
- c-Injektivität (für k_H = 9 über (6)),
- dim Δ(H³) = 3n−s,
- s=0, n=3 und dim S = 17.

Ob (1), (3), K35 und die c-Injektivität selbst FE-frei sind, lässt sich aus den beiden Dateien nicht entscheiden.

**D. Profil m = 9 (echte FE-Abhängigkeit).** Von Hand durchgezählt: Neben A₉ erfüllt (v,g,d,e,h*,n,s) = (3,1,0,0,0,4,1) alle Filter von `profiles` außer `d==0 and s>0`. Diese Zeile ist P11, also FE. Für dieses Profil ist ℓ₀ = 1+q−u, die Nebenrechnung greift dort nicht. Die Aussage „bei m=9 bleibt nur A₉" ist also weiter FE-abhängig. Die Werte |Ω|=10 und dim S=17 innerhalb von A₉ sind es nicht.

**E. SC/FE (echte Lücke der Dokumentation).** Aus der Datei sind nur Folgerungen ablesbar:
- **P11** (§0): bei d=0 mit FE gilt s=B=q=0, und alle Fehler verschwinden.
- **L3** (§5): die b_i sind auf jeder Ω-Faser eines a-Punkts konstant.
- **Vor (20)**: mit SC und FE sind die α-Matrizen auf einer Faser identisch.
- **§5.1**: r_c ist auf einer Faser konstant.

In §1–§2.2 tritt FE nur über P11 auf:
- im Profilfilter (§1),
- in „Für d=0 sind E=H, EE=0, η=0" (§2),
- in „verschwinden beide Fehlerseiten" und „w_Brent=0, ψ=u_i=0" (§2.1),
- in „u_Brent=0" und „wegen EE=0" (§2.2).

L3 und (20) werden in der A-Familie nicht benutzt.

**F. Darstellungsmängel (keine Lücken im Argument).**
- (8) steht ohne die Voraussetzung x ∈ K₂(E).
- w_Brent ist nicht definiert.
- §2.1 und §3 tragen „hergeleitet (Prosa)", obwohl P11, (8) und 1a übernommen sind.
- Die Quelle von q=0 in §2.2 ist nicht benannt.
- Zu Punkt 3: Die Diagonalrelation ist hier nicht bloß übernommen, sondern in §2.1 hergeleitet. Übernommen sind nur (8), der Satz nach (4) („Restkern aus reinen Diagonalrelationen") und Fables Angabe in §2.2.

**Nicht geprüft:** der Inhalt von K35a/b, (1), (3), P11 und C16; der Determinantenschluss in (11) und die Skriptzählwerte (laut Lesenotiz erledigt); §4–§7.
