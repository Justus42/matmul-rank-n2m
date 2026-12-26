Außerhalb der Stufen, ungeprüft, kein Status.

# V-OH6UG: Punktpreis für nicht direkte Farbhüllen, binäre Reste von H6 bei θ ≥ 3

- **Ziel:** Die binären Restzeilen von H6 bei θ ≥ 2 (Profil 14.3, π′ = 2) mit einem Punktpreis ausschließen, der keine Direktheit der Farbhüllen braucht. Auftrag: `erkundung/char2-allgemein/auftrag-opus-14-3-h6-ungesaettigt.md`. Bericht und Programme: `erkundung/char2-allgemein/opus-14-3-h6-ungesaettigt.md` und der gleichnamige Ordner.
- **Was trägt (siehe Bericht §§2–4):**
  - Der Punktpreis B″: |Ω| ≤ 2(u_c + s_c) + E_c(N) + d. N ist der Kern der Summenabbildung der drei Farbhüllen, dim N = ε = Σu_c − 24. E_c(N) zählt die Schnittdimensionen von N mit den sieben Bildräumen der Geradenfamilien in Farbe c. d ist der Injektivitätsdefekt.
  - Mit exakten Inzidenztafeln für ε ≤ 4 und der Einschränkung auf Kernerweiterungen aus Rang-eins-Tensoren fallen alle binären Restzeilen bei θ = 2 und ein Teil bei θ = 3.
- **Idee und Scheitern, Rest bei θ = 3 (24 Zeilen):**
  1. **Grobe Schranke** E_c ≤ ε + 6γ_c. Für die θ = 3-Zeilen reicht sie nicht.
  2. **Inzidenzschranke über Punktmengen.** Für jedes Element von N gilt: Es trifft die Bildräume nur einer Farbe, und es trifft höchstens drei Punkte (eine Gerade) oder höchstens einen. Das ergibt eine Zählschranke. Sie verkleinert den Rest bei θ = 3, u = 1 von 54 auf 6 Zeilen, aber nicht weiter.
  3. **Exakte Inzidenztafeln** bis ε = 4 (alle Teilräume von N aus Sonderelementen, M-wertig über eine Filtration von M). Die Zeugen der Überlebenden haben Kernlagen mit Σκ_c ≤ 3, also ε ≥ 3. Schon bei ε = 3 erlaubt die Tafel den Vektor (8,3,3); in Zeile 15207 mit κ = (3,0,0) gibt das den Preis 19 ≥ |Ω| = 18, mit κ = (2,0,0) und ε = 4 über (8,8,8) den Preis 22. Bei ε ≥ 5 fehlt jede Tafel.
- **Idee und Scheitern, Rest bei θ = 4 (9 Zeilen):** Zeugen mit ε bis 7. Die Suche über die Kernerweiterungen dauert mit den exakten Tafeln pro Zeile länger als ein Rechenblock erlaubt. Mit der Zählschranke aus Punkt 2 überleben alle neun.
- **Was man daraus lernt:**
  - Nach B″ überlebt bei θ = 3 keine Zeile ohne volle reine Relation in einer Farbe mit dim D_c = 13. Der ganze binäre Rest liegt in der Klasse (R1′). Unter der starken Form der Vermutung zu (R1′) (keine Labelvergleiche in dieser Farbe) fallen alle 24 Zeilen bei θ = 3 (bedingter Lauf, Bericht §5.2).
  - Der Preis wächst mit ε zu schnell: Ein Element von N, das an einer Geraden liegt, bringt drei Inzidenzen. Ohne eine Aussage, die große ε selbst teuer macht, bleibt der Rest bei θ ≥ 3.
  - Die Überlebenden sind fast kernlos. Eine Schranke für ε von oben aus anderer Quelle (Normalenrang, Fünf-Richtungen-Satz, Länge) wäre der Hebel.
- **Wiedereinstieg:**
  - Die Vermutung zu (R1′) herleiten: volle reine Relation bei dim D_c = 13, 14 gegen Labelvergleiche in derselben Farbe.
  - Den einseitigen Fünf-Richtungen-Satz (H6 §3) auf die Zeilen mit voller Bildrichtung anwenden.
  - Eine Schranke für dim N aus dem Normalenrang zwölf aller Ω.
  - Tafeln für ε ≥ 5 mit einer geschickteren Aufzählung (Bahnen unter GL_3(F_2)).
- **Nicht abgedeckt:** nichtbinärer Teil; π′ ≠ 2; Realisierbarkeit der Überlebenden.
- **Runde und Datum:** außerhalb der Stufen, 25.12.2026.
