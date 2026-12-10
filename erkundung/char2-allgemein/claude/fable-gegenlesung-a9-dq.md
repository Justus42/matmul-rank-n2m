> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 10.12.2026, 15:20
> - Batch: Auftrag claude:msgbatch_01N6MPVcYJo9ftxxEHRVjt3J, abgegeben 10.12.2026, 15:07, fertig 10.12.2026, 15:13
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 20.391 · Ausgabe 55.487 (davon Denken 51.338)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~1,19 US-$ (Eingabe 20.391 × 4 $/M, Ausgabe inkl. Denken 55.487 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

| Abschnitt / Schritt | Befund | Fehlender Satz bzw. Korrektur |
|---|---|---|
| §1 (C2)–(C4) | trägt (Darstellungsmangel) | `Bz=(q,…)` benutzt stillschweigend a₀=1 für Ω-Stellen. Dann sind c₁,c₂ Komponenten von a×b und c≠0 folgt aus der Unabhängigkeit von a,b. |
| §1 rk π₀=m, (C5) | trägt für A₉; allgemein Lücke (Eingang) | Für A₉ direkt: ker π₀∩𝓥 = (Γ²⟨e₁,e₂⟩⊗F³)∩ker tr, Dimension 9−1=8. Allgemein braucht „q_t=π₀z_t“ a₀=1 und z_t∈𝓥 für alle Stellen, nicht nur Ω. |
| §1 (C6), D=ker B | trägt | — |
| §2 (C7) Blockrahmen | trägt, soweit hergeleitet; Rest Eingang | tr(P²⊗g)=⟨P^[2],g⟩ gibt X_P⊆P²⊗(P^[2])^⊥ und dim X_P≤2. Direktheit der Summe, 𝓥=ker tr und T,N-Invarianz sind übernommen. |
| §2 (C8) | trägt (Kennzeichnungsmangel) | q=λa⊗n^[2], p=λb⊗n^[2] ist Quelleneingang, nicht „hergeleitet“. U_L⊆𝓥 benutzt Char. 2 zweimal (siehe unten). |
| §2 (C9) | trägt | — |
| §2 (C10) | trägt (Darstellungsmangel) | Fehlender Satz: „Für P=sa+tb ist P^[2]=s²a^[2]+t²b^[2] (Char. 2), also g mod n^[2] ∝ (t²,s²) in der zu a^[2],b^[2] dualen Basis.“ |
| §2 kubische Unisolvenz | Lücke (Eingang) | In der Datei nicht hergeleitet. Die gezogenen Folgerungen sind korrekt und brauchen nur zerfallende Kubiken. |
| §2 Ausnahmegeraden, (C11), f≤5, 27/29 | trägt (Darstellungsmangel) | Fehlender Satz: „Verschiedene Normalen durch P haben nichtproportionale n^[2] (Frobenius projektiv injektiv), daher trägt ein Einerblock höchstens eine Markierung.“ |
| §2 (i), (ii) | trägt | — |
| §3 (C12), (C13), Tabelle | trägt | — |
| §3.1 | trägt (Darstellungsmangel) | Bei ρ=1 ist die Begleitmatrix (23) entbehrlich. „Fernpunkt“ ist irreführend: (1:0) ist nie Nullstelle, da K₂(1,0)=k≠0. |
| §3.2 (C16)–(C19) | trägt (Darstellungsmangel) | Vier-Punkte-Fall: liegen drei der vier kollinear, hat der vierte Koeffizient null, also g_P=0, direkter Widerspruch. |
| §4.1, §4.2 | trägt | Alle Fallzahlen nachgerechnet, keine Abweichung. |
| §5.1 Kapazitätsteil | trägt | — |
| §5.1 Bedingung FE | Lücke in der Begründung, schließbar | FE ist Annahme aus §0. Benötigt wird nur „[a_ω] ist keine Markierung von L_ω“, und das folgt aus der T-Invarianz der Blöcke. |
| §5.1 Operatorteil bis Widerspruch | trägt | — |
| §5.2 | trägt | — |
| §6 Restklassen, (C21), D⁺≠D | trägt | Die Restklassen stimmen mit §§3–5 überein. |
| §6 Folgerung aus (26) | Schluss trägt; (26) ist Eingang | pr_P z_ω = s_ω k_P/n_ω(P) für P∉L_ω stimmt. |
| §6 Scherungs-Hebel | offen, wie markiert | Siehe Hinweis unten. |
| §7 Bilanz | deckt sich mit dem Text | — |

**Gesamtbild.** Ich habe nur die DQ-Datei gesehen; die Quellen ((18)–(26), Astra §1) lagen nicht vor. In §§1–6 habe ich von Hand keinen Rechen- oder Schlussfehler gefunden. Echte Lücken sind ausschließlich nicht prüfbare Eingänge, dazu kommt die unten schließbare FE-Stelle. Alles Übrige sind Darstellungsmängel.

**FE in §5.1 (echte Lücke, schließbar).** Die volle Aussage „[a_L] ist kein Y-Punkt“ folgt aus nichts in der Datei. Ein Einerblock am Punkt a mit X_a ≠ F·a²⊗n^[2] wird vom Blockrahmen nicht ausgeschlossen. Sie ist also eine Zusatzannahme (§0, in §6 „generisch“ genannt).

Benutzt wird aber nur φ_P(1,0)≠0, also dass [a_ω] keine der Markierungen von L_ω ist. Ersatzsatz: „Wäre [a_ω] für L_ω markiert, läge z_ω=λa²⊗n^[2] in X_a, wegen TX_a⊆X_a auch l_ω. Aber l_ω=λ(a⊗b+b⊗a)⊗n^[2] liegt nicht in a²⊗F³, da a,b unabhängig und λ≠0.“ Auch in Char. 2 ist a⊗b+b⊗a ≠ 0 und hat Rang 2.

Mit diesem Satz hängt §5.1 nicht mehr von FE ab. Eine andere FE-Verwendung in §§1–5 habe ich nicht gefunden. Für defekte Geraden ist die Aussage ohnehin automatisch, da K₂(1,0)=k≠0.

**Kubische Unisolvenz (echte Lücke, Eingang).** Die Datei übernimmt sie ohne Herleitung. Von ihr hängen ab: höchstens vier Rohgeraden durch einen Punkt, damit die Kapazität 4 je Zweierblock, f≤5, (i), (ii) und alle f-Schranken in §§4–5. Benutzt werden nur zwei Typen zerfallender Kubiken:
- Gerade mal Kegelschnitt: fünf Normalen auf einer dualen Geraden, dazu der Kegelschnitt durch die übrigen fünf.
- Drei Geraden: die Büschelargumente für zwei bzw. drei vierfach markierte Punkte.

Es genügt also, in der Quelle zu prüfen, dass keine solche Kubik alle zehn Normalen enthält. Die Folgerungen selbst (verschiedene Geraden, höchstens vier konkurrent, 16−6=10, Kapazität 27 bei f=5) habe ich nachgerechnet.

**rk π₀=m (Lücke nur im allgemeinen Rahmen).** Das Brent-Argument setzt voraus, dass jede Stelle z_t∈𝓥 mit a₀=1 hat; das steht nicht in der Datei. Für A₉ ist es entbehrlich. ker π₀ auf Γ²F³⊗F³ ist Γ²⟨e₁,e₂⟩⊗F³ (Dimension 9), und tr verschwindet dort nicht identisch. Also ist dim ker π₀∩𝓥=8=m−1, und (C5) gilt für A₉ ohne Brent-Eingang.

**Charakteristik 2: Verwendungsstellen.** Alle sind korrekt, mehrere aber nicht ausgewiesen:
- **(C8), (C9):** ⟨n^[2],P^[2]⟩=n(P)² gibt n^[2]∈(P^[2])^⊥ für P∈L. Außerdem ist tr((a⊗b+b⊗a)⊗n^[2])=2Σaᵢbᵢnᵢ²=0. Ohne Char. 2 läge U_L nicht in 𝓥, und Zweierblöcke wären nicht automatisch markiert.
- **(C10):** Additivität des Frobenius, siehe den Ersatzsatz in der Tabelle. „Über jedem Körper“ gilt nur für die Quartik-Interpolation, nicht für die Normalform.
- **(C11), §5.1:** n↦n^[2] ist projektiv injektiv. In anderer Charakteristik wäre das wegen der Vorzeichen falsch. Darauf beruhen „Einerblock höchstens eine Markierung“ und „drei verschiedene Eigenlinien“.
- **§3.2:** Quadrate kollinearer Punkte sind kollinear mit Normale n₀^[2]. Der Rang 3 der vier P^[2] folgt aus det(M^[2])=(det M)².
- **(C18)–(C20):** n^[2] und n₀^[2] liegen in (Q^[2])^⊥ und sind nicht proportional.
- **Charakteristikfrei:** (C3)–(C6), die Pfadformel (xa+yb)², die Veronese-Injektivität, Γ²(W₁)∩Γ²(W₂)=Γ²(W₁∩W₂) und der Schluss „symmetrisch und π_n=0 ⇒ Γ²(ker n)“. Nirgends wird durch 2 geteilt oder polarisiert.

**§3.1, ρ=1 (Darstellungsmangel).** Die Diagonalisierbarkeit der globalen Begleitmatrix (23) ist ein nicht prüfbarer Eingang und wird nicht gebraucht. Auf einer regulären defekten Geraden ist m_L=2 nach (C13), und nach (C15) sind Markierungen Nullstellen von x²+τxy+ηy². Also gibt es zwei verschiedene rationale Nullstellen, sobald eine solche Gerade existiert. Nur dort wird die Aussage verwendet (§5.1, §5.2, §6).

**§6 (trägt; ein Hinweis).** (C21) folgt aus A_n(Pfad)=s_ωK₂ und der Invertierbarkeit von A_n auf X_K. „d_L=0 formal zulässig bei ρ=3“ stimmt: aus Bild(O_L)⊆Bild(X_L) folgt nur d_L≥3−dim(O_L∩U_L).

Zum Scherungs-Hebel: Nach dem Ersatzsatz oben kann in einem Rahmen, dessen a′ eine Markierung ist, T′ den Block X_{a′} nicht erhalten. Am speziellen Parameter verlässt man also den Blockrahmen aus §1 selbst, nicht nur FE. Das gilt unter der in der Datei ungeklärten Annahme, dass die Blöcke bei Scherung bleiben. Die Werkzeuge (C9)–(C13) wären dort nicht ohne Weiteres anwendbar.

**Nicht geprüft.** Offen bleiben mangels Quellen:
- die Gestalt (C2)/(C8) der Ω-Stellen,
- die direkte Blockzerlegung mit T,N-Invarianz und 𝓥=ker tr,
- die Unisolvenz,
- (23) und (26).

Alle Nachrechnungen sind Handrechnung in Prosa, ohne Skript.
