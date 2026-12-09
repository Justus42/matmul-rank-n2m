> **Claude-Antwort**
>
> - Modell: claude-fable-5-2
> - Datum: 09.12.2026, 06:07
> - Batch: Auftrag claude:msgbatch_01LXCv29EhBiX8EiX9hLRZGN, abgegeben 09.12.2026, 06:02, fertig 09.12.2026, 06:04
> - Eingelesene Dateien: speichert die Bridge nicht (siehe Abgabe-Meldung)
> - Tokens: Eingabe 8.791 · Ausgabe 17.830 (davon Denken 14.860)
> - Geschätzte Kosten (Batch, 50 % des Standardpreises, Stand 05.12.2026): ~0,39 US-$ (Eingabe 8.791 × 4 $/M, Ausgabe inkl. Denken 17.830 × 20 $/M; Preisstand 05.12.2026); Schätzung der Bridge, Anthropic liefert keine Kosten
> - Denkstufe: high (effort)
> - Datenregel: laut Anthropic kein Training; Batch: Eingabe und Ergebnis bis 29 Tage ab Abgabe gespeichert (markierte Inhalte bis 2 Jahre); kein ZDR
> - stop_reason: end_turn

---

**Befund:** Die beiden Formeln (A) und (B) samt „every field, no assumption on its characteristic" decken sich mit den zwei Sätzen der Aussagen-Datei. Auch „Yang's bound plus one", 3/65, 5m aus der Hopcroft-Kerr-Formel und der Vergleich für 12 ≤ m ≤ 31 stimmen rechnerisch. Zwei Stellen sind inhaltlich schief (Nr. 1 und 2), der Rest ist Schärfung. Einen ausdrücklichen Erstanspruch gibt es nicht; der Vorbehalt „whether the bounds are new is not established" steht da, aber drei Formulierungen klingen dagegen an (Nr. 2–4).

## (1) Mehr, anderes oder Ungenaueres als die zwei Sätze; Neuheitsklang

1. **„(B) is stronger at m = 32 and for every m >= 47"** liest sich als vollständige Liste, ist es aber nicht. (B) ist auch bei m = 37, 38, 42, 43, 44, 45 echt stärker (z. B. m = 37: (A) gibt 895/5 = 179, (B) gibt ⌈2331/13⌉ = 180). Bei 33–36, 39–41 und 46 sind beide gleich.
   → „After rounding up, (A) is at least as strong as (B) for 12 <= m <= 31, and (B) is at least as strong as (A) for every m >= 32, strictly so at m = 32, 37, 38, 42 to 45 and for every m >= 47."

2. **„found, among the accessible sources, neither … nor a bound above ceil((24m + 2)/5) for any m >= 12"** widerspricht dem eigenen Satz davor: Die früheren Einträge desselben Repositoriums liefern genau solche Schranken (m = 12: 59 gegen 58). „accessible sources" ist außerdem vage.
   → „A literature search on 8 December 2026 found, outside this repository, no lower bound for <3,2,m> with slope above 24/5 and no bound above ceil((24m + 2)/5) for any m >= 12. The search was not exhaustive, so it is not established that the bounds are new."

3. **„Statement (B) raises the slope from 24/5 = 4.8 to 63/13 = 4.846..., a small step of 3/65."** „raises … from" setzt 24/5 als bisherigen Bestwert voraus und klingt nach Verbesserung des Stands.
   → „Statement (B) has slope 63/13 = 4.846..., which is 3/65 above the slope 24/5 = 4.8 of the two bounds cited."

4. **„No new rank follows, and nothing new is claimed for m <= 11."** Im Umkehrschluss heißt das: Für m ≥ 12 wird Neues beansprucht. Das beißt sich mit dem Vorbehalt am Ende.
   → „Where the statements exceed Yang's bound (m >= 12) they stay below 5m, so they determine no rank. For m <= 11, (A) makes no claim and (B) does not exceed Yang's bound." (Nachgerechnet: Für 3 ≤ m ≤ 11 ist (B) gerundet gleich Yangs Schranke.)

5. **„Hopcroft and Kerr's formula gives the upper bound 5m for m >= 3."** Der Satz steht ohne Abgrenzung neben „This entry proves". Die Aussagen-Datei sagt ausdrücklich „no claim about an upper bound", und laut Quellennotiz ist die Schranke hier nicht formalisiert.
   → anfügen: „(cited for context; not part of this entry and not formalised here)".

6. **„for m = 5k + 2 and m = 5k + 3 it was registered before from the same repository"** nennt die Bereiche nicht und ist unidiomatisch.
   → „the cases m = 5k + 2 (k >= 1) and m = 5k + 3 (k >= 2) were registered earlier from the same repository (…); for (A), this entry adds m >= 12 with m congruent to 0, 1 or 4 modulo 5." (Die Bereiche stammen aus den Notizen unter `related_formalizations`.)

7. **„a bilinear algorithm A*B = sum_{t<r} alpha_t(A) beta_t(B) C_t"** sagt nicht, was alpha_t, beta_t und C_t sind. Die Aussagen-Datei verlangt Linearformen und feste n×m-Matrizen.
   → „…, with linear forms alpha_t, beta_t and fixed n x m matrices C_t over K".

8. **„prove R > 24m/5 (arXiv:2609.22054)"** steht ohne Körper und ohne m-Bereich, und R ist ohne Index. Auch bei Yang fehlt der Körper. Der Leser kann so nicht sehen, ob auf gleicher Allgemeinheit verglichen wird.
   → „prove R_K(<3,2,m>) > 24m/5 for m >= 1" plus Körperangabe für beide Arbeiten. Die Körperangabe kann ich nicht liefern, siehe unten.

## (2) Sprache

9. **„Both proofs extend the formalisation of Yang's argument."** „the" ist mehrdeutig, weil später auch die Formalisierung von Alejos Zapata genannt wird.
   → „Both proofs build on this repository's formalisation of Yang's argument."

10. **„is normalised over a field of rational functions, and dimension conditions on spaces attached to it leave no admissible case, after a finite check for m = 15, 16 and 21"** lässt drei Dinge offen: worüber der Funktionenkörper liegt, worauf sich „it" bezieht und was „after" heißt.
    → „For residues 0, 1 and 4, a hypothetical algorithm with 5r <= 24m + 6 is put into a normal form over a rational function field; dimension conditions on spaces attached to the algorithm then rule out every case. The values m = 15, 16 and 21 need an additional finite check. Residues 2 and 3 are taken from the earlier entries." (Das ist meine Lesart; bitte gegen den Beweis prüfen.)

11. **„(B) combines linear inequalities between such dimensions with fixed weights; one input needs a separate argument when 2 = 0 in K, but the statement itself has no such hypothesis."** Der Bezug von „with fixed weights" ist unklar, „one input" ist vage, und „no such hypothesis" hat keinen Bezugspunkt.
    → „(B) is a combination, with fixed weights, of linear inequalities between such dimensions. One of these ingredients needs a separate argument in characteristic 2; the statement holds in every characteristic."

12. **„both have slope 24/5"** benutzt „slope" ohne Einführung.
    → „both grow like (24/5)m (slope 24/5)".

## (3) Was zum Einordnen fehlt

13. **Ein Zahlenbeispiel mit Abstand zur oberen Schranke.** Etwa: „For m = 12: Yang 58, (A) 59, upper bound 60." Erst so sieht man, dass es um +1 in einem verbleibenden Fenster geht.

14. **Die Abgrenzung aus der Aussagen-Datei.** Ein Halbsatz genügt: „The statements concern tensor rank (bilinear, non-commutative algorithms), not border rank or commutative algorithms, and are lower bounds only."

## Aus den Dateien nicht beurteilbar

- **Zitierte Literatur:** Ob Yangs Theorem 1, Tsyganov et al. und Hopcroft-Kerr korrekt wiedergegeben sind, und über welchen Körpern sie gelten, geht aus den Dateien nicht hervor.
- **Frühere Einträge:** Ihren Inhalt kenne ich nur aus den Notizen in der YAML-Datei.
- **Beweisskizze:** Ob sie die Beweise trifft (Funktionenkörper, endliche Prüfung, Charakteristik 2), lässt sich nicht prüfen.
- **„proves in Lean 4":** In der Aussagen-Datei stehen beide Sätze mit `sorry`. Dass ein Beweis existiert, stützt sich allein auf `review.notes`.
- **Literatursuche:** Umfang und Urheber sind nicht erkennbar.
- **Formalisierung von Alejos Zapata:** Laut Metadaten wurden nur das README und der Satzkopf gelesen.
