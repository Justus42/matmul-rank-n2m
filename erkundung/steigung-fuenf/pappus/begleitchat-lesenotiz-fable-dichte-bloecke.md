Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Fable zu dichten Blöcken, Defektbilanz und Reichweite

Gegenstand: `claude/fable-dichte-bloecke-codes.md` (Fable, Bridge-Batch `claude:msgbatch_01KdooaDBCfdWD49wMBsk1hr`, Kosten etwa 2,42 US-$). Fable kannte weder §11 der Lesenotiz `begleitchat-lesenotiz-pappus-koerper.md` noch den Bericht `chatgpt-g2-unter-14.md`.

## 1. Nachgerechnet

**gerechnet (Programm)** — Die Kennzahlen in §1 stimmen für alle fünf Blöcke der Tabelle und für die Ziele (4, 27) und (6, 41). Nachgerechnet wurden δ = ℓ − 3e, m = 5e/2 + δ, r = 12e + 5δ, 5r = 24m + δ und r/m = 5 − 1/(5 + 2θ). Die Ziele ergeben 123/25 und 187/38, beide unter 64/13. Die Umrechnung der Untergrenzen stimmt: 63/13 entspricht θ ≥ 3/4, 354/73 entspricht θ ≥ 9/11. Im Vollrang-Regime ergibt p = 9 die Steigung 69/14. Für e = 2 folgt m = ℓ − 1 und r = 5m − 1, wie im ChatGPT-Bericht.

**nicht nachgerechnet** — die Lemmata in §2 und §3, der Punktsatz (er stützt sich auf eine erinnerte Klassifikation), die Vollrang-Schranke in §5, die Handproben am G2-Kern und der Überschlag zu zyklischen Netzen.

## 2. Eine Lücke

**hergeleitet (Prosa)** — Fable schreibt in §1, mit e = 2 sei nur noch δ = 7 besser als der 64er-Block, denn ℓ = 12 und ℓ = 11 hätten δ < 7. Das stützt sich auf δ ≥ 7. Diese Schranke folgt aber aus Claim A, und Claim A gilt nur für m ≥ 12. Bei ℓ = 12 ist m = 11, bei ℓ = 11 ist m = 10. Dort gelten nur Yangs Schranke (δ ≥ 2) und die Steigungsschranken (θ ≥ 3/4 bzw. 9/11).

- **ℓ = 12** wäre ⟨3,2,11⟩ mit 54 Produkten, Steigung 54/11 ≈ 4,909.
- **ℓ = 11** wäre ⟨3,2,10⟩ mit 49 Produkten, Steigung 4,9. Das ist genau die Lage des offenen A₁₀-Strangs in Charakteristik 2.

Beide sind durch die bekannten Untergrenzen nicht ausgeschlossen. ChatGPT hat bei ℓ = 13 abgebrochen und ℓ ≤ 12 nicht untersucht. Bei e = 2 ist ein kleineres ℓ besser, nicht schlechter. Ob es schwerer zu erreichen ist, weiß niemand.

## 3. Was trägt, was offen ist

- **Trägt (nach Lesen):** Die Kennzahl θ macht alle Blöcke vergleichbar und zeigt, wo die Lücke liegt: zwischen θ = 4 (gefunden) und θ ≈ 0,75 bis 0,82 (Untergrenzen). Das Ergebnis der Vollrang-Schranke ist klar formuliert: Unter 69/14 kommt man in 𝔐 nur mit Punkten vom Rang kleiner als e. Gleiche Spalten am Mutationspunkt seien erzwungen, keine Wahl der Suche.
- **Überholt:** Im Steigungssatz am Ende nennt Fable nur GF(7), GF(11) und GF(13). Nach §11 gilt 64/13 in jeder Charakteristik ≠ 2 und über GF(4) und GF(8).
- **Prüfbar:** Die Tests T1 bis T5 in §7 sind endliche Rechnungen. T1 (Paarlemma, Kanten-Triaden-Zerlegung, m gleich Prüfredundanz an den gespeicherten Kernen) ist billig und prüft die Lemmata direkt.
- **Gegenlesung:** Fable ist ein Claude-Modell, also liest ein Nicht-Claude-Modell gegen. Vorrang haben der Punktsatz und die Vollrang-Schranke.

**offen** — ℓ = 12 und ℓ = 11 bei e = 2; die Tests T1 bis T5; die Gegenlesung.

## 4. Nachtrag: Gegenlesung des Punktsatzes durch Neon

**übernommen (Quelle)** — `gemini-neon-gegenlesung-punktsatz.md` (Antigravity, Gemini 4 Neon, Stufe hoch). Urteil: **trägt**, ohne Reparatur, über jedem Körper.

**hergeleitet (Prosa), nachvollzogen** — Der Begleitchat hat die Herleitung gelesen und für schlüssig befunden. Die Klassifikation hat fünf Typen bis auf Permutation; (1;0,0,0) fällt weg, weil V_c = W₁ + W₂ + W₃. Die Abbildung Φ: W₁ ⊕ W₂ ⊕ W₃ → V_c ⊗ x_c^⊥ ist additiv. Ihr Kokern ist 1 bei (1;1,0,0) und bei (2;1,1,1), 0 bei Kanten und Triaden. Mit η₁ + η₂ + η₃ = 0 folgt ker Φ ≅ W₁ ∩ W₂ ∩ W₃. Neu gegenüber Fable ist: Die Gleichung δ_c = dim(W₁ ∩ W₂ ∩ W₃) gilt ohne Rest. Voraussetzung bleibt Fables Annahme, dass die Spalten je Gerade unabhängig sind. Nicht gegengelesen sind die Fälle mit vier und mehr Geraden, das Paarlemma und die Vollrang-Schranke.

## 5. Nachtrag: SAT-Suche über F₂ bei ℓ = 14 (Antigravity)

**übernommen (Quelle)** — `antigravity-fano-sat-f2-l14.md`. Das ist im Kern Fables Test T5 für ℓ = 14. Gesucht war ⟨3,2,13⟩ mit 64 Produkten über F₂, also ein Block mit e = 2 auf den 42 gefärbten Fano-Tripeln.

- **Modell 1** (N_c = M|_c, das ist die Klasse 𝔐): kein Block. Die Suche ist vollständig und mit zwei Solvern bestätigt. Der beste Abstand ist (x, σ) = (1, 1) mit dim U = 38 statt 39. Er wird von drei Orbits erreicht, und alle drei erfüllen H.
- **Modell 2** (zusätzliche lokale Relationen): Δ = 1 ist unerfüllbar. Δ = 2 ist nur teilweise abgedeckt, nämlich ohne Nullgewichtsterme und Duplikate.
- **Positivkontrolle:** Der Löser findet den bekannten Fano-Block (ℓ = 17, m = 16, 79) selbst.

**gerechnet (Programm), Nachtrag** — Antigravity hat Skripte und Zeugen per PR #1015 in `antigravity-fano-sat/` abgelegt. Der Begleitchat hat die drei Orbit-Zeugen mit seinem eigenen Prüfer `begleitchat-pruefung-g2-unter-14.py` nachgerechnet, nach Umformung in dessen Format. Bei allen dreien gilt rank N = 15, m = 13, dim W = 25, dim U = 38 (auch direkt aus U) und genau eine Q-Relation modulo W. Die Schranke ist geklärt: Modell 1 kodiert p_w ≥ k_w + 2, Δ = 1 kodiert p_w ≥ k_w + 1, Δ = 2 kodiert p_w ≥ k_w. Die Herleitung für Modell 1 (aus H mit e(Ω′) ≤ 1 und D(Ω′) = D − p_w, also 2p_w ≥ 2k_w + 3) ist gelesen und trägt. **Nicht nachgerechnet** sind die SAT-Läufe selbst und die übrigen Reduktionssätze. Bis zu diesem Nachtrag galt: Skripte und Zeugen lagen nur im Scratch-Ordner von Antigravity. Die Sätze 1 bis 5 dort (Reduktionen auf 126 Variablen, Schranke p_w ≥ k_w + 2, Reduktion von Modell 2) sind ungeprüfte Prosa von Neon. Die Lauf-Hinweise zeigen außerdem eine Unstimmigkeit: Einmal steht dort p_w ≥ k_w + 1, im Bericht p_w ≥ k_w + 2. Welche Schranke kodiert war, ist offen.

**hergeleitet (Prosa)**, vorbehaltlich:

- Über F₂ gibt es in 𝔐 keinen Block bei ℓ = 14. Ein Ausschluss für R_{F₂}(⟨3,2,13⟩) = 64 folgt daraus nicht.
- Es passt zu Fables Bild: Über F₂ hat jeder Punkt höchstens drei Geraden. Unter 69/14 braucht man aber Punkte von kleinem Rang und unzerlegte Anordnungen, und dafür bleibt über F₂ wenig Platz.
- Der Befund (x, σ) = (1, 1) entspricht dem früheren ChatGPT-Befund über F₂.

**offen** — Δ ≥ 2 vollständig; Nachrechnung, falls Justus die Antigravity-Dateien hochlädt.

## 6. Nachtrag: Fables Tests T1 und T2 (ChatGPT)

**übernommen (Quelle)** — `chatgpt-t1-t2-dichte-bloecke.md`, Skripte und Rohausgabe in `chatgpt-t1-t2-dichte-bloecke/`.

**gerechnet (Programm)** — ChatGPTs `check.py` hat der Begleitchat mit `--json-dir` auf die sechs Originalzertifikate angewandt. Die Konsolenausgabe stimmt zeichengleich mit `raw.txt` überein. Das ist eine Reproduktion, keine unabhängige Prüfung. Unabhängig nachgerechnet ist T2, mit `begleitchat-pruefung-g2-stabilisator.py` aus den im Bericht ausgegebenen Basen der elf W_τ: Die Stabilisatoralgebra hat Dimension 1 und besteht nur aus den Skalaren. G2 ist also keine verkleidete direkte Summe aus den Blöcken m = 13 und m = 14. Vorbehalt: Die Basen selbst stammen aus ChatGPTs Extraktion.

**hergeleitet (Prosa)**, vorbehaltlich:

- **Was trägt:** Die Prüfredundanz Σ codim N_c − codim M ist in allen sechs Fällen genau m, wie Fables Wörterbuch vorhersagt. Das Paarlemma gilt überall in 𝔐. Wo die Spalten je Gerade unabhängig sind, gilt δ_c = dim des Dreifachschnitts ausnahmslos.
- **Außerhalb von 𝔐:** Die GF(3)-Blöcke für m = 15 und m = 16 haben an Kopplungspunkten N_c ⊋ M|_c. Dort versagt die Spaltenform des Paarlemmas beim 79er, mit Verbindungsterm und Nullspalte. Die allgemeine Paarbedingung gilt trotzdem. Das passt dazu, dass Fable diese Aussagen nur für 𝔐 formuliert.
- **Korrektur an Fable:** Fable schreibt in §3, über F₂ bestehe jeder Block in 𝔐 lokal nur aus Kanten und Triaden. Das stimmt nicht. Der binäre 79er liegt in 𝔐, hat aber an drei Punkten vier gefärbte Tripel auf nur zwei geometrischen Geraden, mit abhängigen Spalten je Gerade und δ = 2, 1, 2. Der bedingte Punktsatz ist damit nicht widerlegt, denn seine Voraussetzung fehlt dort. Die Voraussetzung „Spalten je Gerade unabhängig“ ist aber gerade bei den guten Blöcken oft verletzt. Für die Antigravity-SAT-Suche (§5) ist das unschädlich, weil sie gefärbte Tripel kodiert, nicht geometrische Geraden.
- **G2 ist echt e = 4.** Weil die Anordnung nicht zerfällt, zeigt G2, dass Blöcke mit e > 2 eigenständig vorkommen. Das ist eine Voraussetzung für Fables Ziele (4, 27) und (6, 41).

## 7. Nachtrag: erweiterte Suche bei ℓ = 13 und 12 (ChatGPT, Auftrag A)

**übernommen (Quelle)** — `chatgpt-g2-erweitert.md` und die sechs besten Kerne `chatgpt-g2-erweitert-best-{7,11,13}-{13,12}.json`. Das ZIP mit Skripten und allen gespeicherten Zeugen liegt nicht im Repo.

**gerechnet (Programm)** — Der Begleitchat hat die sechs Kerne mit seinem eigenen Prüfer `begleitchat-pruefung-g2-unter-14.py` nachgerechnet:

```text
ℓ=13, GF(7), GF(11), GF(13):  rank N 14, m 12, dim W 23, dim U 35 (statt 36), Q mod W 12
ℓ=12, GF(7), GF(11), GF(13):  rank N 13, m 11, dim W 21, dim U 32 (statt 33), Q mod W 11
```

Alle sechs angegebenen Q-Relationen haben fünf Terme, sind nicht null und liegen in W + K³⊗N. H ist nicht nachgerechnet.

**hergeleitet (Prosa)**, vorbehaltlich:

- Es gibt keinen Block mit x = 0 bei ℓ = 13 oder ℓ = 12. Das ist eine Stichprobe von 108 000 Ziehungen mit 2894 ranggeprüften Blöcken, alle mit x = 1. Der Suchraum war deutlich breiter als im ersten Lauf: andere Netze, freie Punktpartitionen, private Terme, Punktsatz und Paarlemma als exakte Vorfilter.
- Das Muster ist stabil, auch über F₂ bei ℓ = 14 (§5): H trägt, und es fehlt genau eine Dimension wegen einer kurzen Q-Relation. Zwei Zeugen außerhalb der L9-Familie zeigen dasselbe, sodass das Template als Ursache unwahrscheinlicher wird. Ein Ausschluss ist es nicht. Die Suche bei ℓ = 12 ist dünner, und lokale Codes N_c ⊋ M|_c fehlen ganz.
- Die naheliegende Frage geht an Fable: Ist die Relation erzwungen? Auftrag `claude/auftrag-fable-eine-relation.md`.

## 8. Nachtrag: Suche mit e = 4 bei ℓ = 27 und 26 (ChatGPT)

**übernommen (Quelle)** — `chatgpt-g2-e4-unter-28.md` und die beiden gekoppelten GF(11)-Kerne `chatgpt-g2-e4-coupled-11-{27,26}.json`. Die übrigen acht Kerne und die Skripte liegen nur im ZIP.

**gerechnet (Programm)** — Nachgerechnet mit den eigenen Prüfern `begleitchat-pruefung-g2-unter-14.py` und dem neuen `begleitchat-pruefung-stabilisator-kern.py`:

```text
coupled-11-27: rank N 29, m 25, dim W 48, dim U 74 (statt 75), Q mod W 26; Relation mit 6 Termen in W; Stabilisator Dimension 1 (15 Tripel)
coupled-11-26: rank N 28, m 24, dim W 46, dim U 71 (statt 72), Q mod W 25; Relation mit 8 Termen in W; Stabilisator Dimension 1 (13 Tripel)
```

**hergeleitet (Prosa)**, vorbehaltlich:

- Es gibt keinen Block mit e = 4 bei ℓ = 27 oder 26. Der beste Abstand ist wieder (x, σ) = (1, 0), mit genau einer Q-Relation. Die sechs „best“-Kerne sind nur Summenkontrollen aus einem 14er- und einem 13er- bzw. 12er-Kern; dort ist x = 1 trivial ererbt. Aussagekräftig sind die gekoppelten, unzerlegbaren GF(11)-Kerne. Auch dort fehlt genau eine Dimension.
- Die freien T4-Rangmuster lieferten fast nur x = 3. Die Suche ist bei ℓ = 26 dünn. Ein Ausschluss folgt nicht.

## 9. Nachtrag: Fable zur einen Relation

**übernommen (Quelle)** — `claude/fable-eine-relation.md` (Bridge-Batch `claude:msgbatch_011jdDUaKJzDHkyo5hLk2oYJ`, etwa 2,86 US-$). Fable kannte §8 nicht.

**gerechnet (Programm)** — Fables Handrechnung am ℓ = 12-Kern (GF(7)) ist nachgerechnet. Der Teilkern S auf den Termen {1, 2, 3, 4, 6} hat nur ein Gewicht, nämlich die zweite Zeile der Gewichtsmatrix. Er hat D = 6, Budget σ_f = 1 und dim U = 13, also x = 1. Die Relation (4, 3, 4, 4, 1) liegt schon dort in W. Die Q-Relation des ganzen Kerns ist also genau die Relation dieses Teilkerns, wie Fable es sagt. Damit trifft für diesen Fall auch ChatGPTs Vorbehalt nicht zu, die Trägerterme bildeten für sich vielleicht keinen abhängigen Teilkern.

**hergeleitet (Prosa)**, gelesen, nicht gegengelesen:

- **Satz A (Monotonie):** x(Ω′) ≤ x(Ω) für Teilkerne. Der Beweis ist kurz und schlüssig: Rel′/Fan′ liegt injektiv in Rel/Fan. Ein Block braucht also x = 0 auf jedem Teilkern. H prüft davon nur den Zählschatten.
- **Satz B (Schnittbudget)** und **Satz C (Kollaps)** machen das lokal: Doppeltripel und Termpaare mit zwei gemeinsamen Punkten erzeugen Schlupfformen. Übersteigen sie das Budget eines Schnitts, ist x ≥ 1.
- **Satz D (Keimlemma):** Ein reiner Ein-Gewichts-Teilkern mit Budget 1 und x = 0 hat mindestens 8 Terme. Der Beweis ist eine Fallunterscheidung von Hand und sollte gegengelesen werden.
- **Folgerungen:**
  - Netze der Ordnung 3 tragen in 𝔐 keinen Block bei ℓ = 13 oder 12.
  - Über F₂ ist x ≥ 1 für das gemeldete Profil.
  - Die Stichprobe bei 13 und 12 war vermutlich durch eine dominante Richtung verzerrt.
- **Neue Kennzahl ℓ/e:** 7 beim 64er, 6,75 bei (4, 27), 6,5 bei (4, 26) und (2, 13). Fable hält (4, 27) für das aussichtsreichste Ziel.
- **Grenzen:** Eine Schranke ℓ ≥ 14 für e = 2 liefert das nicht. Fable sagt das selbst. Die Vermutung „mindestens vier Richtungen bei ℓ = 14“ würde die F₂-Grenze erklären, ist aber nur schwach gestützt.

**offen** — Gegenlesung der Sätze A bis D durch ein Nicht-Claude-Modell; die Tests T6 bis T10 aus Fables §7.

## 10. Nachtrag: Gegenlesung der Sätze A–D und Tests T6, T7 (ChatGPT)

**übernommen (Quelle)** — `chatgpt-gegenlesung-eine-relation.md` und `chatgpt-t6-t7-eine-relation.md`.

**Gegenlesung (ChatGPT, kein Claude-Modell):**

- **Satz A** (Monotonie) trägt.
- **Satz B** trägt, wenn σ_f(Ω) = 0 vorausgesetzt wird. Allgemein gilt σ_f(Ω∖T) = σ_f(Ω) + b(T).
- **Satz C** trägt mit Reparatur. Die Paarformel braucht unabhängige Spalten. Sonst ist sie nur eine Untergrenze, und der volle Verlust ist |Γ| − dim W_Γ + dim(W_Γ ∩ V_c^T ∩ V_d^T). Die Additivität trägt, und daraus folgt x(Ω) ≥ Σ dim L_i − b(T).
- **Satz D** trägt mit Reparatur. Die Fallliste war unvollständig: ℓ′ = 1, 2, 3 fehlten. Der Fall (4, 3, 2) war zu knapp begründet; ChatGPT ergänzt ihn.

**Tests T6, T7 (ChatGPT):**

- Bei allen zwölf x = 1-Kernen mit e = 2 im Repo gibt es **genau eine Richtung, deren Kollapsverlust das Budget um eins übersteigt**. Darunter sind die neun über ungeraden Primkörpern und die drei F₂-Orbits.
- Bei keinem Kern sind alle Budgets eingehalten. Einen zweiten, budgetunsichtbaren Mechanismus gibt es in diesen Daten nicht.
- Der inklusionsminimale x = 1-Teilkern ist jedes Mal **genau der Q-Träger und das Komplement der kritischen Richtung**. Das sind 5 Terme in acht Fällen, 6 in einem, 8 bei F₂.
- T7 bestätigt Fables Vorhersagen am 64er vollständig, Budgets und Schlupfformen.
- Einschränkung: Nur 8 der 12 kritischen Richtungen sind straff (b = 1). Fables Wort „dominante straffe Richtung“ ist also zu eng; die Kollapsvorhersage stimmt trotzdem.

**gerechnet (Programm)** — Stichprobe mit eigenem Code (`begleitchat-pruefung-t6-richtung.py`). Er setzt aus dem Komplement der kritischen Richtung und der Gewichtszeile, die sie tötet, einen Kern zusammen:

- `erweitert-best-13-12` (1,0): S = {0, 2, 6, 7, 11}, D = 6, dim U = 13, x = 1.
- `unter-14-best-11-13-1102` (1,8): S = {0, 2, 5, 9, 10, 11}, D = 6, dim U = 17, x = 1.

Beides stimmt mit ChatGPT überein. Beim F₂-Orbit 0 ergibt der Ein-Gewichts-Kern ebenfalls x = 1, aber mit D = 6 und dim U = 25 statt D = 8 und dim U = 23. Der Grund: Fables Teilkern behält an Punkten ohne Terme der kritischen Richtung den Rang 2, der Ein-Gewichts-Kern nicht. Für F₂ ist ChatGPTs Zahl also nicht unabhängig nachgerechnet.

**hergeleitet (Prosa)**, vorbehaltlich:

- In allen bisher gefundenen Fehlversuchen ist der Mechanismus derselbe: Eine Gewichtsrichtung ist so verteilt, dass in ihrem Komplement Doppeltripel kollabieren. Die Ursache ist lokal und erkennbar. Das stützt Fables Vermutung, dass die Stichproben durch die Bauart verzerrt waren.
- Daraus folgt nicht, dass ℓ = 13 oder 12 möglich ist. Der nächste sinnvolle Schritt ist Fables Test T8: eine Suche, die genau diese Kollapsbedingung als Vorfilter nutzt.

## 11. Nachtrag: T8, Starrheitstransfer und Geradenkomponenten-Schranke (ChatGPT)

**übernommen (Quelle)** — Drei Berichte:

- `chatgpt-t8-kollapsfilter.md`, mit drei Obstruktionsdateien in `chatgpt-t8-obstruktionen/`;
- `chatgpt-starrheit-transfer.md`, eine Literaturprüfung;
- `chatgpt-whiteley-geradenkomponenten.md`, gelesen am Commit 7fa15c48.

**T8 (Suche mit Fables Filtern bei ℓ = 13, e = 2):**

- 81 000 Ziehungen über GF(7), GF(11) und GF(13). 11 142 vollständige Belegungen wurden geprüft, **keine besteht alle Filter**. Am häufigsten scheiterte als erste Bedingung die Straffheit, dann der Kollaps, dann das Klassenbudget.
- Im konstruktiven Lauf gab es 118 Rangmuster und 1394 zulässige Klassenmasken. In **jedem** der 118 Muster lässt sich eine Gleichheitskomponente durch keine zulässige Klasse überdecken. Die drei Obstruktionsdateien belegen das je für einen Fall.
- Auch eine koordinatenfreie, rein kombinatorische Stichprobe (30 000 Ziehungen) fand keinen Zeugen.
- x wurde nie gerechnet. Das ist kein Ausschluss, aber ein deutlich stärkeres Signal als die früheren Stichproben.

**Starrheitstransfer:**

- Die Übersetzung trägt als projektives, gewichtetes Inzidenz-Hebungssystem im Sinne der scene analysis, nicht als ebenes Stabwerk. x entspricht den nichttrivialen Hebungen, s den Selbstspannungen. H ist eine Maxwell-Bilanz, aber keine Laman-Charakterisierung.
- Die nächsten Quellen sind Whiteley 1989 (k-plane matroid) und Brakensiek u. a. 2024/2026 (Starrheits- und Tensorprodukt-Matroide).
- Die Doppeltripel-Kollapse sind strukturell, keine nicht-generischen Zufälle.
- Die Literaturangaben hat der Begleitchat nicht geprüft.

**Geradenkomponenten-Schranke (GKS):**

- Das ist eine neue, eigene Herleitung von ChatGPT: x(Ω) ≥ Σ_C L_C − B(T), summiert über die Zusammenhangskomponenten C je geometrischer Gerade im Komplement eines Schnitts T.
- Sie verallgemeinert Fables Satz C auf beliebige Multiplizitäten und abhängige Spalten. Im reinen Ein-Gewichts-Fall wird sie zur Zyklenzahl eines bipartiten Graphen, also genau zu Whiteleys graphischem Fall.
- An 14 Kernen verwirft die Schranke alle zwölf x = 1-Zeugen und lässt beide x = 0-Kontrollen durch.
- **Neu:** Die beiden unzerlegbaren e = 4-Beinahetreffer (GF(11), ℓ = 27 und 26) scheitern je an genau einem Hyperebenenschnitt vom Rang 3. Bei ℓ = 27 ist das ein Dreifachtripel (K₃,₃), bei ℓ = 26 sind es zwei Dreifachtripel in einem nicht reinen Teilkern.

**gerechnet (Programm)** — Neuer Prüfer `begleitchat-pruefung-teilkern.py`. Er baut den verkürzten Teilkern genau nach Satz B: N′_c = {β∘a : β ⊥ V_c^T}. Ergebnisse:

```text
e4-coupled-11-27, S = {7,17,19,22,23,26}:        D′ 6, e′ 1, σ_f 3, dim U 17, x 1
e4-coupled-11-26, S = {0,1,10,15,16,18,19,20}:   D′ 7, e′ 1, σ_f 5, dim U 24, x 1  (ein Punkt mit Rang 2)
erweitert-best-7-12, S = {1,2,3,4,6}:            D′ 6, σ_f 1, dim U 13, x 1
F₂-Orbit 0, S = {5,6,7,8,10,11,12,13}:           D′ 8, σ_f 3, dim U 23, x 1
```

Das stimmt mit GKS und T6 überein. Beim F₂-Orbit ist die Abweichung aus §10 damit geklärt: Der exakte Teilkern gibt ChatGPTs Werte. Nach jeder Einzellöschung aus S ist x = 0; geprüft an drei Fällen. Nicht nachgerechnet: die GKS-Herleitung selbst, der vollständige Flat-Scan und T8.

**hergeleitet (Prosa)**, vorbehaltlich:

- Bei e = 2 und e = 4 hat jeder bisher gefundene Fehlversuch dieselbe lokale Ursache. Ein Schnitt drückt das effektive Gewicht auf eins, und dann kollabieren mehrfach besetzte Geraden über das Budget hinaus. Eine Kopplung, die die Unterraumanordnung unzerlegbar macht, verhindert das nicht.
- T8 legt nahe, dass ℓ = 13 bei e = 2 in 𝔐 schon kombinatorisch blockiert ist. Ein Beweis fehlt. Er wäre eine Schranke ℓ ≥ 14 in 𝔐, die nicht auf Claim A beruht. Das ist eine Frage für Fable.
- GKS ist noch nicht gegengelesen. Ein Nicht-OpenAI-Modell sollte das tun.

**offen** — Beweis ℓ ≥ 14 für e = 2 in 𝔐; Gegenlesung der GKS; die Suche bei e = 4 mit GKS als Filter, die ChatGPT vorschlägt.

## 12. Nachtrag: Gegenlesung der Geradenkomponenten-Schranke (Gemini)

**übernommen (Quelle)** — `gemini-gegenlesung-gks.md` (Gemini-App mit Begleitdatei). Urteil zu §2.3 (Herleitung der GKS) und §2.4 (reiner Fall, Zyklenzahl, auch in Charakteristik 2): **trägt**, ohne fehlerhaften Schritt. Gemini präzisiert zwei Formulierungen: „liegen in s(S)“ meint den Raum, und die primale Kompression in §2.4 benutzt stillschweigend die η-Normierung aus §2.3. Damit ist die Schranke von einem Modell außerhalb von OpenAI gegengelesen.

**offen** — Fable-Batch `claude:msgbatch_015eecJ4FpBrJEjzRoF9nrs1` zur Schranke ℓ ≥ 14 läuft. ChatGPT sucht bei e = 4 mit der GKS als Filter.

## 13. Nachtrag: e = 4 bei ℓ = 27 mit GKS-Filter (ChatGPT) — ein geradenübergreifender Defekt

**übernommen (Quelle)** — `chatgpt-gks27-hyperplane.md` sowie die beiden Zeugen `chatgpt-gks27-best-smallcore.json` (Kandidat 234) und `chatgpt-gks27-best-strict.json` (Kandidat 41). Die übrigen 374 Überlebenden und die Skripte liegen nur im ZIP.

**gerechnet (Programm)** — Nachgerechnet mit den eigenen Prüfern:

```text
smallcore (234): rank N 29, m 25, dim W 48, dim U 72 (statt 75), also x = 3
  Teilkern S (13 Terme): D′ 10, e′ 1, σ_f 9, dim U 41, x 1
strict (41):     rank N 29, m 25, dim W 48, dim U 72, also x = 3
  Teilkern S (17 Terme): D′ 11, e′ 1, σ_f 15, dim U 56, x 1
```

Das stimmt mit dem Bericht überein. Nicht nachgerechnet sind die gemeinsame Gewichtslinie J, der Rang 6 der 9×9-Matrix, die GKS-Scans über alle Flats und die Minimalität.

**hergeleitet (Prosa)**, vorbehaltlich:

- **Messung:** 500 vollständig B1- und H-geprüfte Kandidaten über GF(11). 124 verletzen GKS. **Alle 376 übrigen haben x = 3.** Es gibt keinen Block.
- **Neuer Mechanismus, den GKS nicht sieht:** Alle Kandidaten liegen auf einem gesättigten Netz aus neun Geraden. Neun lokale Räume in K⁴ mit Σ k_c = 33 haben zusammen nur Kodimension 3. Deshalb gibt es eine gemeinsame Gewichtslinie J, und bei gesättigten Dreifachschnitten liegt sie in jedem W_τ. Die skalare Inzidenzmatrix der Normalenrelationen hat Rang 6 statt 9. Daraus entstehen (9 − 6)·dim J = 3 geradenübergreifende Schlupfformen, und das ist genau x = 3.
- Im kleinsten Teilkern gilt Σ s_C = 9, aber s = 10. Die fehlende Dimension verbindet verschiedene Geraden. **GKS ist also notwendig, aber nicht hinreichend**, auch wenn man h_C exakt rechnet.
- **Einschränkung:** Alle 500 stammen aus unmutierten Netzen mit neun Geraden. Die Familie mit neuen Punkten lieferte keinen einzigen tragfähigen Kandidaten. Das Ergebnis ist eine Diagnose dieses Netzes, kein Ausschluss von (4, 27).
- Für die nächste Suche bei e = 4: Gesättigte Profile mit neun Geraden sind zwangsläufig defekt. Ein Block braucht neue farbige Punkte oder ungesättigte Geradenräume, die die gemeinsame Linie zerstören. Zuerst muss dafür die Erzeugung B1-tauglicher Profile besser werden.

**offen** — Gegenlesung des Mechanismus in §4 des Berichts; Fables Lauf zu ℓ ≥ 14 endete ohne Text (siehe LOG).

## 14. Nachtrag: Fable zu ℓ ≥ 14 (Satz K und Satz L)

**übernommen (Quelle)** — `claude/fable-schranke-14.md`. Erster Batch `claude:msgbatch_015eecJ4FpBrJEjzRoF9nrs1` lieferte nur Denken. Die Fortsetzung `claude:msgbatch_015HLg1sb6QhtXVZ7ezjtAcq` mit „Liefere die Antwort.“ lieferte den Text. Kosten zusammen etwa 2,91 + 1,11 US-$.

**Inhalt (hergeleitet von Hand durch Fable, nicht gegengelesen):**

- **Satz K:** In jedem Block aus 𝔐 (σ_f = 0, x = 0, beliebiges e) liegen außerhalb jeder Hyperebene von K^e mindestens 8 Gewichtsspalten. Der Gewichtscode hat also Minimalabstand ≥ 8. Das verallgemeinert das Keimlemma ohne „rein“ und „Budget 1“. Der Beweis ist eine Fallunterscheidung für |S| ≤ 7 mit Diagonal- und Würfelargument.
- **Satz L:** Bei e = 2 gibt es in 𝔐 keinen Block mit ℓ ≤ 13. Der Beweis ist rein kombinatorisch über Farbprofile, mit Sternregel, Paarlemma, Gradschranke und k_α ≤ ℓ − 8. Er erklärt die T8-Obstruktionen. Der Fall obstruction-7 ist der letzte Fall in §3.
- Für e = 4 gibt Fable fünf notwendige Bedingungen an, keine Entscheidung über (4, 27). Vermutet: ℓ ≥ 7e in 𝔐, also 64/13 als Grenze der Klasse.

**gerechnet (Programm)** — Satz K an den Daten, mit dem neuen eigenen Prüfer `begleitchat-pruefung-abstand.py`. Er zählt die Spalten in jeder Hyperebene über dem Primkörper.

```text
64er (7-14-714, x = 0)           Minimalabstand 8   (Gleichheit)
G2 kern-gf7 (e = 4, x = 0)       Minimalabstand 16
erweitert-best-7-13 (x = 1)      Minimalabstand 5   (verletzt)
core-gf2-best1 (e = 4, x = 1)    Minimalabstand 2   (verletzt)
e4-coupled-11-27 (x = 1)         Minimalabstand 6   (verletzt)
e4-coupled-11-26 (x = 1)         Minimalabstand 8   (Gleichheit; scheitert an GKS)
gks27 smallcore/strict (x = 3)   Minimalabstand 13/17 (erfüllt; scheitert an der gemeinsamen Linie)
```

Alles passt zu Satz K. Kein Block mit x = 0 verletzt ihn, und alle Verletzer haben x ≥ 1. Satz K ist notwendig, nicht hinreichend.

**hergeleitet (Prosa)**, vorbehaltlich:

- Wenn Satz L hält, ist bei e = 2 in 𝔐 der 64er nicht zu unterbieten. Weitere Suchen dort lohnen nicht. Der Weg unter 64/13 führe dann nur über e ≥ 4 oder außerhalb von 𝔐.
- Satz L gilt nur unter σ_f = 0 und in 𝔐. Mit Claim A hat er nichts zu tun. Er ist eine Aussage über die Klasse der Konstruktionen, nicht über den Tensorrang.
- Zwei Prüfungen fehlen. Die Gegenlesung von Satz K und Satz L durch ein Nicht-Claude-Modell; am fehleranfälligsten sind nach Fable der Fall dreimal (2, 1) bei ℓ = 12 und die UP-Zeilen bei |S| = 7. Und die vollständige Aufzählung T13.
- Für die Einreichung ist Satz L nicht vorgesehen: ungeprüft und nur eine Klassenaussage.

## 15. Nachtrag: Gegenlesung von Satz K und Satz L (ChatGPT)

**übernommen (Quelle)** — `chatgpt-gegenlesung-satz-k-l.md`. Gelesen wurde Commit `725981353507761eeea0fd9e035dd78ac55ae69a`. Die Gegenlesung erfolgte in der App von Justus, ohne Bridge-Anfrage.

**Urteil von ChatGPT:** Beide Sätze tragen mit Reparatur. Die Reparaturen sind lokal und kommen ohne neue Strukturannahme aus. Die Abbruchregel zu Satz K greift nicht.

- **Satz K**, erster eindeutig falscher Schritt: die pauschale Unabhängigkeit von Verlustformen mit verschiedenen Zweierträgern. Gegenbeispiel: Drei Terme durch dasselbe Paar reiner Punkte haben die Paarformen λ₁₂ + λ₂₃ = λ₁₃. Reparatur: Nur termdisjunkte Verlustgruppen werden addiert.
  Dazu kommen drei weitere Reparaturen:
  - V3 wird als Untergrenze 2j − q − 1 formuliert.
  - „Zwei restunabhängige Spalten je Gerade“ gilt nur bei genau zwei Geraden am Punkt.
  - Die Zeile UP, UP, P2 wird über die vier Tripeltypen vervollständigt.
  Der Beweis braucht e = 2 an keiner Stelle.
- **Satz L:** ChatGPT ergänzt drei Stellen.
  - Sternargument bei ℓ = 12: ein gemeinsamer Term von B₃, C₃ außerhalb von A_*.
  - Würfelfall dreimal (2, 1): eine Trennung in Fall A und Fall B.
  - Letzter Fall bei ℓ = 13: Der Zweig „kein P_i trägt α“ fehlte. Die Bilanz lautet 8/3/4 statt 9/5/6.

**hergeleitet (Prosa, Begleitchat)** — Drei neue Argumente von ChatGPT habe ich von Hand nachvollzogen:

- **Gegenbeispiel zur Unabhängigkeit:** Es ist richtig.
- **Würfelfall B:**
  - Aus der Sättigung trägt jede Zelle (A_i, B_j) zwei Terme, davon höchstens einer über C₃. Jede Paarprojektion des Kernwürfels ist also voll.
  - Damit sind mindestens vier Ecken belegt. Ohne Nachbarecken ist das genau eine Paritätsklasse.
  - Sechs Kernterme auf vier Ecken mit höchstens zwei je Ecke (F2) ergeben mindestens zwei Doppelecken.
  - Zwei gleichparitätige Ecken stimmen in genau einer Koordinate überein. Der gemeinsame Punkt trägt dann vier Kernterme statt drei.
  - Das Argument trägt.
- **Zeile UP, P3, P2:** Das 2×2-Raster hat nur zwei Diagonalen, die drei P3-Punkte brauchen aber drei verschiedene. Das Argument trägt.

Die Budgets 3 und 5 im letzten ℓ = 13-Fall habe ich nicht nachgerechnet.

**Folgerung, vorbehaltlich:**

- Satz K ist nach der Reparatur zweifach gestützt: durch die Gegenlesung und durch die acht Datenpunkte aus §14. Er darf im e = 4-Auftrag als Werkzeug dienen.
- Satz L wartet noch auf T13 als rechnerische Gegenprobe.
- Für die Einreichung bleibt es dabei: Beide Sätze sind Klassenaussagen und gehören nicht in den Eintrag.

## 16. Nachtrag: T13 und T15, vollständige koordinatenfreie Aufzählung bei e = 2 (ChatGPT)

**übernommen (Quelle)** — `chatgpt-t13-aufzaehlung.md`, Programme und Rohdaten unter `chatgpt-t13-aufzaehlung/` (`enumerate.py`, `search.cpp`, `results/`). Gelesen wurde Commit 7259813. Lauf in der App von Justus.

**gerechnet (Programm, Begleitchat)** — Die Programme habe ich in einem eigenen Verzeichnis neu kompiliert und laufen lassen, ℓ = 9 bis 14:

```text
ℓ    F4-Überlebende   COUNT (Stufen 0..5)        Ergebnis
9         4           0 2 2 0 0 0                 0 bestehen
10       19           0 11 8 0 0 0                0
11       23           0 14 9 0 0 0                0
12      133           0 69 63 1 0 0               0
13      210           0 104 103 1 2 0             0
13  --budget-only     0 0 0 0 2 0                 beide Budgetfälle scheitern weiter
14      870           JOINT 829 41                41 bestehen, 64er = ID 837
```

Alle Zähler und Profillisten sind identisch mit den mitgelieferten. Das Rangprofil des 64er habe ich zusätzlich mit eigenem Code direkt aus `chatgpt-g2-unter-14-best-7-14-714.json` abgeleitet:

- Farben R2[4,5,5], R2[6]; R1[2,3,3] und R2[4,5,5],
- Gewichtsklassen 2, 2, 4, 6.

Das passt zum Bericht.

**hergeleitet (Prosa)**, vorbehaltlich:

- Satz L ist damit rechnerisch bestätigt, bedingt auf Satz K und die Regeln F1, F2, F4 und das Schnittbudget. Das Programm schließt den Würfelfall dreimal (2, 1) bei ℓ = 12 durch erschöpfende Aufzählung und erzwungene Geradenvereinigung aus, also unabhängig von Fables Handargument.
- Bei ℓ = 14 bestehen 41 Profile. Die Filter sind also nicht scharf. Fables T15-Frage „Ist der 64er das einzige?“ ist auf dieser Filterstufe mit Nein beantwortet. Ob einer der übrigen 40 realisierbar ist, bleibt offen. Für die Steigung wäre das ohnehin gleichwertig: ℓ = 14 bei e = 2 ergibt wieder 64/13.
- Ich habe nur reproduziert, nicht den Code gegen die Regeln gelesen. Ob `search.cpp` die Regeln korrekt umsetzt, ist nicht geprüft.

**Zum e = 4-Auftrag:** `claude/auftrag-fable-e4.md`. Er baut auf dem reparierten Satz K, auf T13 und auf dem Befund der gemeinsamen Gewichtslinie aus §13 auf.

## 17. Nachtrag: T14, e = 4 bei ℓ = 27 abseits gesättigter Netze (ChatGPT)

**übernommen (Quelle)** — `chatgpt-t14-e4-27.md` mit den beiden Ausschlusszeugen `chatgpt-t14-mutations-ausschluss.json` (Zeuge A) und `chatgpt-t14-crossnet-ausschluss.json` (Zeuge C). Die Skripte und Rohdaten blieben im ZIP und sind nicht abgelegt. Gelesen wurde Commit 481edff. Der Lauf erfolgte in der App von Justus, ohne Bridge-Anfrage.

**Inhalt nach ChatGPT:**

- 62 000 Ziehungen über GF(11) und GF(13), dabei kein Überlebender aller Vorfilter. 15 923 Kandidaten bestehen die Strukturtests mit J = 0, B1, F5, Paarunabhängigkeit und e = 4. Davon scheitern 4135 an Fables Bedingung 1 (Abstand) und alle übrigen 11 788 an Bedingung 4 (Mehrfachtripelbudget).
- Neue Erzeuger (gekreuzte Sechs-Term-Büschel, 4×4-Netz über GF(13)) zerstören die gemeinsame Linie J verlässlich. Die neue Hürde ist das Kollapsbudget.
- Vollständig ausgeschlossen ist die feste Unterraumanordnung des alten gekoppelten 27ers: Von 120 Multiplizitätsprofilen bleibt keines übrig. Ein Ausschluss von (4, 27) folgt daraus nicht, und ChatGPT behauptet keinen.
- ChatGPT hat kein x gerechnet und meldet daher „keinen gemessenen GKS-unsichtbaren Mechanismus“.

**gerechnet (Programm)** — mit eigenen Prüfern ohne ChatGPT-Code (`begleitchat-pruefung-g2-unter-14.py`, `…-abstand.py`, `…-teilkern.py`, neu `…-schnitt-scan.py`):

```text
Zeuge A (mutations, GF(11)):  rank N 29, m 25, dim W 48, dim U 74, also x = 1; Abstand 8
  Schnitt β = (0,1,0,0), S = {0,1,2,3,15,16,23,24}: D′ 6, σ_f 7, dim U 25, x 1
  Scan aller Rang-3-Schnitte mit |S| ≤ 20: 18 Schnitte, genau einer mit x > 0 (dieser)
Zeuge C (crossnet, GF(11)):   rank N 29, m 25, dim W 48, dim U 72, also x = 3; Abstand 13
  Schnitt β = (1,0,0,0), S = 13 Terme wie im Bericht: D′ 10, σ_f 9, dim U 41, x 1
  Scan aller Rang-3-Schnitte mit |S| ≤ 20: 45 Schnitte, 16 mit x = 1
```

D = 33 und σ_f = 0 folgen aus m = 25 (m = 2ℓ − D + e). Bei Zeuge A stimmt alles mit dem Bericht überein: x = 1, und der eine Schnitt mit Überschuss eins erklärt den Defekt vollständig.

**Neu gegenüber dem Bericht (Zeuge C):**

- Der Kandidat hat **x = 3**, nicht nur x ≥ 1. ChatGPT meldet für ihn genau einen F4-Schnitt und genau einen GKS-Schnitt, beide mit Überschuss eins.
- Mein Scan findet dagegen **16 Rang-3-Schnitte, deren verkürzter Teilkern x = 1 hat**. Alle 16 Hyperebenen enthalten die Richtung e₄ (β₄ = 0). Auf genau dieser Achse liegen die Gewichte der Terme 24, 25 und 26; ihre Spalten sind Vielfache von e₄.
- Falls ChatGPTs Zählung stimmt (ein GKS-Verstoß auf Rang-3-Flats), sehen 15 dieser Schnitte weder GKS noch F4. Dann gäbe es auch **bei J = 0 einen geradenübergreifenden Defekt**, diesmal um eine Teillinie ⟨e₄⟩ statt einer gemeinsamen Linie aller W_τ. Die Differenz x = 3 gegen einen sichtbaren Verstoß ist gerechnet. Die Deutung über ⟨e₄⟩ ist eine Vermutung.
- Nicht nachgerechnet: GKS selbst auf diesen Schnitten, H, die Zähler der 62 000 Ziehungen und der Ausschluss in §5 des Berichts. Zeuge D liegt nur im ZIP.

**hergeleitet (Prosa)**, vorbehaltlich:

- T14 verschiebt die Hürde, schließt (4, 27) aber nicht aus. Die gemeinsame Linie lässt sich vermeiden, das Kollapsbudget bisher nicht.
- Zeuge C zeigt: Auch ohne J kann x über das hinausgehen, was F4 und GKS auf Rang-3-Flats anzeigen. Ein Filter „J = 0 plus GKS“ reicht also nicht als Ersatz für die x-Rechnung. Nächste Suchen sollten x direkt rechnen, sobald ein Kandidat F4 nur knapp verfehlt, und Schnitte mit x > 0 scannen.
- Für die Steigung ändert sich nichts: 64/13 bleibt der beste Wert der Klasse 𝔐.

**offen** — GKS auf den 16 Schnitten von Zeuge C nachrechnen; prüfen, ob die drei Achsenterme 24–26 die Zusatzdimensionen tragen (Teilkern ohne sie); Gegenlesung der Deutung durch ein Nicht-Claude-Modell. Der Fable-Batch zu e = 4 (`claude:msgbatch_0144neT3KcxEH1D93MqTsCiR`) endete ohne Text (max_tokens, nur Denken); eine Fortsetzung braucht die Freigabe von Justus.

## 18. Nachtrag: Fable zu e = 4, Kandidat F27 mit x = 0

**übernommen (Quelle)** — `claude/fable-e4.md`. Der erste Batch `claude:msgbatch_0144neT3KcxEH1D93MqTsCiR` endete ohne Text (etwa 2,98 US-$). Die Fortsetzung `claude:msgbatch_01GAvSZm73DtjzwxAtnvjkRv` mit „Liefere die Antwort.“ lieferte den Text (etwa 1,57 US-$). Fable kannte T14 (§17) nicht.

**Inhalt (hergeleitet von Hand durch Fable, nicht gegengelesen):**

- Satz R: Auf dem Neun-Geraden-Netz mit Umleitungen über Zusatzpunkte ist der Schlupfformraum {z ∈ ⊕ I_c : Σ_{c∈τ} κ_{c,τ} z_c = 0}.
- Satz J: s ≥ dim J · s₁ für jeden gemeinsamen Unterraum J; das erklärt die x = 3-Messungen.
- Satz N: Reine Neun-Geraden-Netze haben bei (4, 27) immer x ≥ 3, auch ungesättigt.
- Satz 7e: ℓ ≥ 7e, wenn Zusatzpunkte nur in einer Farbe liegen. Den Bautyp des 64er deckt das ab.
- Ein allgemeiner Beweis von ℓ ≥ 7e scheitert an „Umleitungspunkten“. Daraus baut Fable den expliziten Kandidaten **F27** (§5): Netz des alten gekoppelten 27ers über GF(11), drei Zusatzpunkte a′, b′, c′ (einer je Farbe), Gewichte in den Hyperebenen H, H_A, H_B, H_C.
- Fables Vermutung ℓ ≥ 7e aus dem letzten Lauf zieht er selbst zurück, falls F27 trägt.

**gerechnet (Programm, Begleitchat)** — F27 mit eigenem Code gebaut (`begleitchat-f27-bau.py`). Die Zusatzpunkte stimmen mit Fables Handrechnung überein: a′ = (1,1,10), b′ = (1,3,0), c′ = (1,9,7). Alle 27 Tripel sind kollinear.

```text
Kern (GF(11))          rank N  m   dim W  dim U  x   Abstand  Rang-3-Schnitte mit x > 0
Koordinatenbasen       29      25  48     75     0   8        –
Zufallsbasen, Seed 1   29      25  48     75     0   14       0 von 484
Zufallsbasen, Seed 2   29      25  48     75     0
Zufallsbasen, Seed 3   29      25  48     75     0
Positivkontrolle 64er  15      13  25     39     0
```

Zusätzlich gelten B1 an allen zwölf Punkten (`begleitchat-pruefung-b1.py`; sechs Punkte vom Rang 3 mit Grad 7, drei vom Rang 4 mit Grad 11, drei Zusatzpunkte vom Rang 1 mit Grad 2), D = 33, e = 4 und σ_f = 0. Der Stabilisator ist eindimensional (wie beim 64er), die Anordnung zerfällt also nicht. Die Kerne liegen als `begleitchat-f27-kern-gf11.json` und `…-zufall.json` vor.

**hergeleitet (Prosa)**, vorbehaltlich:

- Nach dem Bilanzrahmen (m = 2ℓ − D + e = 25, r = 6m − ℓ = 123) ergäbe F27 ein Verfahren für ⟨3,2,25⟩ mit **123 Produkten über GF(11)**. Die bisherige Schranke dort ist 124 = 5 · 25 − 1, die Untergrenze nach Claim A ist 122. Die Steigung wäre **123/25 = 4,92 < 64/13 ≈ 4,9231** (123 · 13 = 1599 < 1600 = 64 · 25).
- Das ist **nur ein Kern**. Ein Verfahren liegt erst mit einem expliziten Zertifikat und geprüften Brent-Identitäten vor, wie beim 64er. Nicht nachgerechnet sind H über alle Teilmengen und die Nebenbedingungen N ∩ F_t = 0 und direkte Farben. Die prüft das Zertifikat mit.
- Über GF(11) allein sagt das noch nichts über andere Körper; Lifts wären der nächste Schritt.
- T14 (§17) hatte F27 nicht gefunden: Seine Erzeuger setzten Zusatzpunkte nicht gezielt als Umleitungen ein.

**offen** — Zertifikat (Auftrag `auftrag-chatgpt-f27-zertifikat.md`); danach Gegenlesung der Sätze R, J, N, 7e durch ein Nicht-Claude-Modell; Lifts; Fables Tests T-B und T-C.

## 19. Nachtrag: Zertifikat für ⟨3,2,25⟩ mit 123 Produkten über GF(11) (ChatGPT)

**übernommen (Quelle)** — `chatgpt-f27-zertifikat.md` und `3x2x25-r123-gf11-f27.json` (SHA-256 `1f4037fb…`). Gelesen wurde Commit d76db74. Der Lauf erfolgte in der App von Justus, ohne Bridge-Anfrage. Die Eingabe war `begleitchat-f27-kern-gf11.json`; Blob-SHA `b2647bee…` und SHA-256 `fe3e23b8…` stimmen mit dem Repo überein.

**gerechnet (Programm, Begleitchat)** — mit dem eigenen Prüfer `begleitchat-pruefung-json.py` (Aufruf mit p = 11), ohne ChatGPT-Code:

```text
3x2x25-r123-gf11-f27.json   r 123, keine Nullterme, 300 Einheitenpaare, 0 Fehler; 200 Zufallsproben, 0 Fehler
                            Typen 96 × (1,1), 27 × (2,2); Δ_A = Δ_B = 0; 5m − r = 2
Kontrolle 64er (GF(11))     156 Paare, 0 Fehler; 50 × (1,1), 14 × (2,2)
Mutationstest               ein Eintrag geändert: 2 Paare und 166 von 200 Proben fehlerhaft
```

Das stimmt mit dem Bericht überein (ChatGPTs Prüfer: 22 500 Brent-Gleichungen, 0 Fehler). Beim ersten Aufruf hatte ich p nicht angegeben, und der Prüfer rechnete mit seinem Standardwert p = 3. Das ergab Fehler. Es war ein Bedienfehler, kein Befund.

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- **R_K(⟨3,2,25⟩) ≤ 123 für jeden Körper K der Charakteristik 11.** Das Zertifikat hat Einträge in GF(11) und bleibt unter jeder Körpererweiterung gültig. Mit Claim A (24 · 25 + 7 = 607 ≤ 5R, also R ≥ 122) folgt dort 122 ≤ R_K(⟨3,2,25⟩) ≤ 123.
- Die obere Steigung in Charakteristik 11 ist damit höchstens **123/25 = 4,92**, unter 64/13. In anderen Charakteristiken gilt das noch nicht; dafür braucht es Lifts (ℤ[1/k], F₂(t)) wie beim 64er.
- Fables Vermutung ℓ ≥ 7e für 𝔐 ist damit durch ein Beispiel widerlegt, vorbehaltlich einer Prüfung nach Abschnitt 5. Bei e = 4 genügt ℓ = 27 < 28.
- Für die Einreichung am 13.12. ist das nicht vorgesehen: Es ist neu, nicht in Lean und nur in Charakteristik 11 belegt.

**offen** — Lean (Auftrag `steigung-150-31/auftrag-lean-pappus-f27.md`); Lifts in andere Charakteristiken; Gegenlesung von Fables Sätzen R, J, N und 7e durch ein Nicht-Claude-Modell; ob ℓ = 26 bei e = 4 oder ein größeres e weiter trägt (Fable §8).

## 20. Nachtrag: F27 in weiteren Charakteristiken, Test und Gegenlesung von Satz R

**übernommen (Quelle)** — Vier ChatGPT-Läufe auf Stand 3c85855, alle in der App von Justus, ohne Bridge-Anfrage:

- `chatgpt-f27-q.md` mit `3x2x25-r123-q-f27.json` (SHA-256 `be13184f…`): eine rationale Realisierung des F27-Netzes mit Parametern b = t = 2; Einträge von u und v ganzzahlig, w in (1/6)ℤ.
- `chatgpt-f27-char2.md` mit `3x2x25-r123-gf4-f27.json` (SHA-256 `b8c8ab3e…`) und `3x2x25-r123-f2t-f27.json` (SHA-256 `90605014…`): Realisierung über GF(4) und symbolischer Lift über F₂(t), gemeinsamer Nenner t²(t+1)².
- `chatgpt-satz-r-test.md`: Satz R numerisch an F27 (beide Basen), GKS27 und 64er.
- `chatgpt-gegenlesung-fable-e4.md`: Gegenlesung der Sätze R, J, N und 7e durch ein Nicht-Claude-Modell.

**gerechnet (Programm, Begleitchat)** — eigene Prüfer, ohne ChatGPT-Code:

```text
3x2x25-r123-q-f27.json    exakt über ℚ (Fractions): 300 Paare, 22 500 Gleichungen, 0 Fehler; kgV aller Nenner 6
3x2x25-r123-gf4-f27.json  exakt über GF(4): 300 Paare, 22 500 Gleichungen, 0 Fehler
3x2x25-r123-f2t-f27.json  begleitchat-pruefung-f2t-allgemein.py: gemeinsamer Nenner t⁴ + t² = t²(t+1)², 22 500 Identitäten, 0 Fehler
Kontrollen                64er über ℚ und GF(4): 0 Fehler; je ein veränderter Eintrag: 28 bzw. 64 Fehler
```

Neuer Prüfer: `begleitchat-pruefung-q-gf4.py`. Alle SHA-256-Werte stimmen mit den Berichten überein.

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- **R_K(⟨3,2,25⟩) ≤ 123 für jeden Körper mit 6 ≠ 0** (aus ℤ[1/6]) **und für jeden Körper der Charakteristik 2 mit mehr als zwei Elementen** (aus F₂(t), Spezialisierung bei t ∉ {0, 1}). Mit Claim A gilt dort 122 ≤ R ≤ 123.
- **Offen sind Charakteristik 3 und F₂.** Die obere Steigung 123/25 < 64/13 gilt damit über allen Körpern außer diesen.
- **Satz R** (Test, gerechnet): An allen vier Kernen stimmen komprimierte und volle Schlupfdimension überein (0, 0, 3, 0). Buchhaltung und Verlustregel gelten an F27 und am 64er punktweise mit Gleichheit. Am GKS27-Kern (x = 3, ohne Zusatzpunkte) wäre die unqualifizierte punktweise Verlustregel falsch; sie gilt also nicht schon allein aus B1 und Netzgeometrie.
- **Gegenlesung:** R trägt. J, N und 7e tragen mit lokalen Reparaturen: lineare Sektionen bei J; dim U statt des Faktors 3 bei N, die Fallliste ist vollständig; die ausgeschriebene Rangbilanz der B-Punkte bei 7e. Die Verlustregel bleibt offen. Nebenbefund: rank C = 6 und s₁ = 3 im L9-Netz, für jede Charakteristik.

**offen** — Charakteristik 3 (Realisierung über GF(3)/GF(9) oder Lift über F₃(t)); Lean für ℤ[1/6] und F₂(t) nach dem Muster des 64ers; die Verlustregel; Fables laufender Batch zu Umleitungsblöcken.

## 21. Nachtrag: F27 in Charakteristik 3, Literatur zu 123 und 89, zweiter Fable-Lauf ohne Text

**übernommen (Quelle)** — `chatgpt-f27-char3.md` (Stand 9e5a750) mit `3x2x25-r123-gf3-f27.json` (SHA-256 `fbf63db2…`), `3x2x25-r123-gf9-f27.json` (`4d50bae1…`) und `3x2x25-r123-f3t-f27.json` (`1dc87791…`, Nenner t³ − t). Die GF(3)-Realisierung hat drei zusätzliche geometrische Inzidenzen, die kein Termtripel benutzt. Dazu `chatgpt-literatur-123-89.md`: Die Datei ist nach Angabe von ChatGPT eine Rekonstruktion aus dem Aktivitätsbericht eines Deep-Research-Laufs, nicht der Originaltext.

**gerechnet (Programm, Begleitchat)** — eigene Prüfer:

```text
3x2x25-r123-gf3-f27.json  begleitchat-pruefung-json.py, p = 3: 300 Paare, 0 Fehler; 96 × (1,1), 27 × (2,2); Δ_A = Δ_B = 0
3x2x25-r123-gf9-f27.json  begleitchat-pruefung-gf9.py: 300 Paare, 0 Fehler
Mutationstest             ein u-Eintrag geändert: 7 Paare und 79 von 200 Proben fehlerhaft
```

Das F₃(t)-Zertifikat habe ich nicht selbst nachgerechnet. Es ist für die Abdeckung nicht nötig, weil das GF(3)-Verfahren über jede Einbettung des Primkörpers in jeden Körper der Charakteristik 3 gilt.

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- Zusammen mit §20: **R_K(⟨3,2,25⟩) ≤ 123 über jedem Körper K ≠ F₂.** Charakteristik 0 und p ≥ 5 folgen aus ℤ[1/6], Charakteristik 2 mit |K| > 2 aus F₂(t), Charakteristik 3 aus GF(3). Mit Claim A gilt dort 122 ≤ R ≤ 123. Die obere Steigung ist höchstens 123/25 für jeden Körper ≠ F₂.
- Familienschranke, gerechnet per Programm für m bis 600, nicht bewiesen: Aus HK und den Blöcken 64, 69, 74, 79 bei m = 13 bis 16 sowie 123 bei m = 25 folgt R ≤ 5m − ⌊2m/25⌋ für jedes m ≥ 3 über jedem Körper ≠ F₂.
- Literatur: Gefunden wurde nichts, was 123 bei m = 25 oder 89 bei m = 18 erreicht. Sedoglavic nennt 125 bzw. 90. Der Lauf ist aber unvollständig dokumentiert. Neu bemerkt habe ich formatnahe Quellen: Eriksson (AIRR, 10.12.2026, „Primal-Dual Moving-Frame Barriers … Constructive Upper Bounds for ⟨3,2,m⟩“) sowie arXiv:2609.14393 und arXiv:2609.22054 (Untergrenzen). Sie sind noch nicht mit unseren Aussagen abgeglichen.
- Fable-Batch `claude:msgbatch_013krYeWAYQwmMt2P6eGzqab` (Umleitungsblöcke): endete ohne Text, 128 000 Tokens nur Denken, etwa 2,85 US-$. Die Fortsetzung wartet auf die Freigabe.

**offen** — Abgleich mit den drei formatnahen Quellen vor der Einreichung; Lean für ℤ[1/6], F₂(t) und GF(3); die Familienschranke mit ⌊2m/25⌋ in Lean; die Fable-Fortsetzung.

## 22. Nachtrag: Fable zu Umleitungsblöcken – F40 und F108 tragen rechnerisch

**übernommen (Quelle)** — `claude/fable-umleitung.md`, Fortsetzung `claude:msgbatch_013jPXZ4KHWSqKBvXDUbu8Ee` (Kosten zusammen etwa 3,89 US-$: 2,85 für den Lauf ohne Text, 1,04 für die Fortsetzung). Inhalt, von Hand hergeleitet:

- **Satz R′:** Satz R für Punkte mit beliebig vielen Geraden.
- **Kriterium T** für s = 0 auf dem Netz.
- **Koordinatenmodell 𝔎 mit „Atomen“:** Jede Koordinatenrichtung des Gewichtsraums ist ein Baustein. Bilanz und s = 0 entkoppeln je Atom. Ein Abschneidelemma sagt: |Cov_v| ≤ 5 ⇒ s_v = 0.
- **Atomtypen:** Punktatom S (Kosten 7), Dreiecksatom T (6) und weitere.
- **Zerlegungen:** Der 64er ist S + S, F27 ist T + 3S.
- **Neue Baupläne:** F40 = 2T + 4S (e = 6, ℓ = 40) und F108 = alle 18 Dreiecksatome mit Flip-Paarung (e = 18, ℓ = 108).
- **Spannregel:** schließt nach Fable die Additivitätslücke der Verlustregel.
- **Grenze ℓ ≥ 6e** im Modell 𝔎 mit einfachen Umleitungen; F108 erreicht sie.
- **Offen:** (4, 26), doppelte Umleitungen, alles außerhalb von 𝔎.

**gerechnet (Programm, Begleitchat)** — F40 nach Fables Tabelle (§4) und F108 nach der Flip-Regel (§5) mit eigenem Code gebaut (`begleitchat-f40-f108-bau.py`) über GF(11), auf dem Netz von F27:

- Die Zusatzpunkte b″ = (0,1,5) und c″ = (1,10,4) stimmen mit Fables Handrechnung überein.
- Alle Tripel sind kollinear. In keiner Parallelklasse gehen die drei Geraden durch einen Punkt.

```text
Kern      ℓ    e   D    σ_f  B1    rank N  m   dim W  dim U  x   Abstand  Stabilisator
F40       40   6   49   0    alle  43      37  71     111    0   8        1
F108      108  18  135  0    alle  117     99  189    297    0   –        1
```

Den Abstand von F108 habe ich nicht gerechnet: Bei e = 18 lassen sich die Hyperebenen über GF(11) nicht aufzählen. Die Kerne liegen als `begleitchat-f40-kern-gf11.json` und `begleitchat-f108-kern-gf11.json` vor.

Korrektur an `begleitchat-pruefung-b1.py`: Der Prüfer las bisher fest vier Gewichtszeilen. Jetzt liest er alle; die F27-Werte bleiben unverändert.

**hergeleitet (Prosa)**, vorbehaltlich Zertifikat und Prüfung nach Abschnitt 5:

- **F40** ergäbe ⟨3,2,37⟩ mit 182 = 5 · 37 − 3 Produkten in Charakteristik 11. Steigung 182/37 ≈ 4,9189, unter 123/25.
- **F108** ergäbe ⟨3,2,99⟩ mit 486 = 5 · 99 − 9 Produkten. Steigung **54/11 ≈ 4,9091**.
- Die Lücke zur Untergrenze 1626/335 ≈ 4,8537 (Charakteristik ≠ 2) würde damit von etwa 0,069 auf etwa 0,055 schrumpfen.
- Beides sind bisher nur Kerne. Ein Verfahren liegt erst mit einem Zertifikat vor.
- Fables Theorie (R′, T, Atome, Spannregel, ℓ ≥ 6e in 𝔎) ist nicht gegengelesen.

**übernommen (Quelle)** — außerdem abgelegt:

- **`chatgpt-familienschranke-25.md`:** Beweis von R ≤ 5m − ⌊2m/25⌋ für |K| ≥ 3 aus HK, den Blöcken 13 bis 16 und dem 25er. Starke Induktion mit Schritt 25, Basisfälle 3 bis 27, dazu eine Lean-Skizze. Der Beweis ist nicht nachgerechnet; meine frühere Rechnung per Programm bis m = 600 stimmt mit ihm überein.
- **`chatgpt-abgleich-formatnahe-quellen.md`:**
  - **Eriksson (AIRR, 10.12.2026)** baut ausdrücklich auf unserem Repo auf: Er nennt Commit f7252d9a, MovingFrameState und `SlopeQuadraticBound.lean`. Er übernimmt 63/13 und Claim A und meldet eigene Paritätssprünge, etwa r ≥ 126t + 64 bei m = 13(2t + 1), sowie die Untergrenzen 223/46 bzw. bedingt 606/125, beide schwächer als 1626/335. Unter 5m konstruiert er nichts.
  - **Yang und Tsyganov u. a.** zeigen Steigung 24/5, also früher und schwächer.
  - **MMC** listet für m = 9 bis 32 nur 5m. Seine kleineren Werte gehören zum kommutativen Modell und sind keine Tensorzerlegungen. Im Eintrag muss es deshalb ausdrücklich „bilinear“ heißen.

**offen** — Zertifikate für F40 und F108; Lifts; Gegenlesung von Fables §1 bis §6 durch ein Nicht-Claude-Modell; Test T-3, also (4, 26) im Atommodell; Volltext Eriksson.

## 23. Nachtrag: Zertifikate F40 und F108, Gegenlesung der Atomtheorie, T-3

**übernommen (Quelle)** — vier ChatGPT-Läufe auf Stand d0303f6, in der App von Justus:

- **`chatgpt-f40-zertifikat.md`** mit `3x2x37-r182-gf11-f40.json` (SHA-256 `c95963f0…`).
- **`chatgpt-f108-zertifikat.md`** mit `3x2x99-r486-gf11-f108.json` (SHA-256 `8959a98d…`). Die Ergänzung ist dieselbe wie bei F27.
- **`chatgpt-gegenlesung-fable-umleitung.md`** (Gegenlesung von `claude/fable-umleitung.md` §1 bis §6):
  - R′ trägt, und s = 0 je Atom trägt.
  - T, Atom-B1, Bilanz je Atom, Abschneidelemma, Flip-Paarung, F108 und Verlustrechnung tragen mit Reparatur. Die Bilanz je Atom wird über den vollen Rang von G neu begründet. Beim Abschneidelemma kommt der Fünferfall dazu. Kosten 3 sind lokal möglich, scheitern aber an der Paarung; Kosten 4 und 5 sind durch kurze Inzidenzargumente ausgeschlossen.
  - **ℓ ≥ 6e im einfachen Koordinatenmodell trägt mit Reparatur**, ohne die allgemeine Spannregel.
  - Die Spannregel in ganz 𝔐 trägt nicht: Der punktweise Schritt fehlt. Ob sie wahr ist, bleibt offen.
  - Fables „Baum“-Grenzwert 59/12 ist auf dem endlichen Netz nicht realisierbar.
- **`chatgpt-t3-e4-26.md`:** Die Aufzählung der Atomprofile auf dem beschrifteten Netz ist vollständig, mit 8004 Typen. Es gibt kein paarbares System aus vier Atomen mit Kosten ≤ 26 und keine Kosten-5-Atome, die die Partnergeradenbedingung überleben. Positivkontrolle F27 mit x = 0. Damit ist (4, 26) **im Modell 𝔎** ausgeschlossen, nicht in ganz 𝔐.

**gerechnet (Programm, Begleitchat)** — eigener Prüfer `begleitchat-pruefung-json.py`, p = 11:

```text
3x2x37-r182-gf11-f40.json   444 Paare, 0 Fehler; 200 Zufallsproben, 0 Fehler; 142 × (1,1), 40 × (2,2); Δ_A = Δ_B = 0; 5m − r = 3
3x2x99-r486-gf11-f108.json  1188 Paare, 0 Fehler; 200 Zufallsproben, 0 Fehler; 378 × (1,1), 108 × (2,2); Δ_A = Δ_B = 0; 5m − r = 9
Mutationstest F108          ein w-Eintrag geändert: 2 Paare und 168 von 200 Proben fehlerhaft
```

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5:

- In Charakteristik 11 gelten R(⟨3,2,37⟩) ≤ 182 und **R(⟨3,2,99⟩) ≤ 486**. Die obere Steigung dort ist höchstens **54/11 ≈ 4,9091**.
- Für andere Körper fehlen die Lifts, wie bei F27 (ℚ bzw. ℤ[1/k], F₂(t), Charakteristik 3).
- In der Bauklasse 𝔎 ist 54/11 nach der gegengelesenen Grenze ℓ ≥ 6e das Beste. Darunter käme man nur außerhalb von 𝔎: andere lokale Codes, mehrere fehlende Inzidenzen je Gerade, Zusatzpunkte höheren Rangs, andere Netze.

**offen** — Lifts für F40 und F108; Lean; Fragen außerhalb von 𝔎; Geminis Deep Research zu Querverbindungen.

## 24. Nachtrag: F108 in allen Charakteristiken, Geminis Einordnung in Nachbargebiete

**gerechnet (Programm)** — F108 (⟨3,2,99⟩ mit 486 Produkten) ist mit eigenem Prüfer nachgerechnet über ℚ (Nenner 6), GF(9), F₃(t) (Nenner t²(t−1)(t+1)²), GF(4) und F₂(t) (Nenner t³(t+1)³), je 1188 Paare, 0 Fehler (LOG-Teile 457, 458). Neuer Prüfer `begleitchat-pruefung-fpt.py` für F_p(t); damit ist auch der F27-Lift über F₃(t) nachgerechnet (Nenner t(t−1)(t+1)).

**hergeleitet (Prosa)**, vorbehaltlich einer Prüfung nach Abschnitt 5: R(⟨3,2,99⟩) ≤ 486 über jedem Körper außer F₂ und GF(3); dort obere Steigung 54/11. Über GF(3) fehlen F108 die Punkte (18 nötig, 13 vorhanden); dort bleibt 123/25.

**übernommen** — Geminis Deep-Research-Bericht `gemini-deep-research-querbezuege.pdf` ordnet den Mechanismus in Nachbargebiete ein. Lesenotiz dazu:

- Tragfähig und prüfbar: (a) Die Fächerbilanz s = σ_f + x als Euler-Poincaré-Formel einer zellulären Kogarbe auf dem Inzidenzgraphen (Cooperband–Ghrist); x ist dann die Dimension nichttrivialer Parallelzeichnungen. (b) Abgeschlossene Trägermengen sind Stopping Sets der LDPC-Theorie, das Abschneidelemma ist ein Peeling-Schritt. (c) Das Netz ist kombinatorisch die Pappus-Konfiguration, dual ein 3-Netz zu ℤ₃. (d) Kriterium T als Erzeugungsfrage in einem Tensorprodukt-Matroid (Brakensiek u. a.) und als Shrunk-Subspace-Frage mit Wong-Folgen-Algorithmus. (e) Pans Aggregieren und Kürzen als nächster klassischer Vorläufer.
- Überholt oder falsch: Der Bericht meint, F27, F40 und F108 bräuchten „freie“ Netze ab GF(7) bzw. GF(16), und erklärt damit, warum Flip-Graph-Suchen über kleinen Körpern sie nicht fänden. Die Zertifikate liegen aber über GF(3) (F27) und GF(4) vor. Über GF(4) sind im benutzten Netz alle drei Farbklassen kollinear (Hesse-Fall; eigene Rechnung: alle drei Determinanten 0), und x = 0 hält trotzdem. Die Freiheit der Farbklassen wird also nicht gebraucht.
- Die Folgerung ℓ/e ≥ 3,75 aus 63/13 ist richtig gerechnet, aber schwach; mit 1626/335 (2 ≠ 0) folgt ℓ/e ≥ 192/49 ≈ 3,92 für jeden Block, der über die Formel r/m = 5 − e/(2ℓ − e) ein Verfahren liefert.
- Neuer Bauvorschlag: Atom mit Doppelumleitung der Kosten 5 auf dem Pappus-Netz (|P_v| = 5, |A_v| = 3, drei einfach und zwei doppelt umgeleitete Geraden). Das betrifft dieselbe Frage wie der laufende Fable-Auftrag `claude/auftrag-fable-jenseits-k.md`; erst Fables Antwort abwarten.
- Literaturangaben nicht nachgeprüft. Mehrere Zitate sind Sekundärzitate oder Preprints mit Nummern, die ich nicht kenne (u. a. Tyomkyn 2026, hexagonmath 2612.00509). Vor jeder Verwendung einzeln prüfen.

**offen** — Doppelumleitung; Fables Antwort; Lean für F108.

## 25. Nachtrag (13.12.2026): Binäre Schranke (ChatGPT), Fernpunkte über GF(3) (Codex), Eriksson

**übernommen (Quelle)** — `chatgpt-f2-schranke.md` (ChatGPT, Lesestand `bd36f6c`). Behauptung: Für Blöcke in 𝔐 über F₂, deren Geradenräume W_τ und Punkträume V_c in **einer gemeinsamen** Basis Koordinatenräume sind (Klasse 𝔎*), gilt D ≥ 10e, also ℓ ≥ 17e/2, θ ≥ 11/2 und r/m ≥ 79/16. Abhängige Spalten je Gerade sind dabei erlaubt. Kern des Arguments: Je Richtung braucht man mindestens 10 gefärbte Punkte. Begründet wird das mit zwei Regeln, S+ (jede sichtbare Farbe auf zwei Trägergeraden) und E+ (projizierte Sternrelationen nur an farbig gemeinsam sichtbaren Dreifachorten). Der binäre 79er liegt in 𝔎* und erreicht die Schranke mit Gleichheit. Für ganz 𝔐 bleibt θ ≥ 11/2 offen. Dazu nennt der Bericht zwei Kandidatengerüste: sechs Geraden mit drei Punktrichtungen (§5.2) und ein Q11-artiges System auf allen sieben Geraden (§5.3).

**gerechnet (Programm)** — Beide Skripte aus den Anhängen laufen und reproduzieren die angegebenen Ausgaben.

- Anhang A, Farbmasken-Minima: 6/9, 6/10, 7/12, 7/12.
- Anhang B, Rangkontrolle am 79er: G 6, D 20, dep sum 11, dep rank 11, sigma 0; p = 6 und n = 10 in beiden Richtungen.
- Die Termliste T in Anhang B stimmt mit den 17 (2,2)-Termen von `3x2x16-r79-gf2.json` auf `main` überein.
- Das ist eine Reproduktion, keine unabhängige Prüfung der Argumente in §3.

**offen** — Gegenlesung von §3 (Fall sechs Geraden, Fall sieben Geraden) durch ein Nicht-OpenAI-Modell. Ob das Ergebnis für den Eintrag zählt, entscheidet Justus. Es sagt nur etwas über die Klasse 𝔎* aus.

**übernommen (Quelle)** — PR #1045 (Codex, `codex-gf3-moonshot.md`): F40 und F108 über GF(3) auf der affinen Ebene. Der Bericht setzt A_i = (1,0,i), B_j = (1,1,j), C_k = (1,2,−k). Die drei Geraden einer Parallelklasse schneiden sich im Fernpunkt H_d = (0,1,d). Jede Umleitung ersetzt die betroffene Ecke durch H_d. Zusammenfallende Orte verschiedener Farben und mehrere Paare am selben Fernpunkt sind erlaubt, weil jede Farbe eigene Gleichungen hat. Codex vergleicht die Zeilenstufenformen von N vor und nach dem Zusammenlegen.

**gerechnet (Programm)** — Mit dem eigenen Prüfer `begleitchat-pruefung-json.py`, p = 3:

- `3x2x37-r182-gf3-codex.json` (SHA-256 `47c57c5b…e729`): 444 Einheitspaare und 200 Zufallsproben, kein Fehler; 5m − r = 3.
- `3x2x99-r486-gf3-codex.json` (SHA-256 `6b14c27c…a392`): 1188 Einheitspaare und 200 Zufallsproben, kein Fehler; 5m − r = 9.
- Die Prüfung aller Einheitspaare deckt die bilineare Identität vollständig ab.
- Alle Koeffizienten liegen im Primkörper. Damit gilt 486 für ⟨3,2,99⟩ in jeder Charakteristik 3.

**hergeleitet (Prosa)** — Zusammen mit ℚ (Nenner 6) und dem Lift über F₂(t) trägt F108 über jedem Körper ≠ F₂. Die Steigung 54/11 hat damit dieselbe Körperbedingung wie die übrigen Pappus-Sätze. Die Lean-Fassung in PR #1046 setzt noch ∃ a ∉ {0, 1, −1} voraus und schließt so GF(3) aus. Mit einem Prüfer über `ZMod 3` wie bei F27 (`PappusThree.lean`) ließe sich die Bedingung auf ∃ a ∉ {0, 1} senken.

**Korrektur des Begleitchats:** Am Morgen habe ich behauptet, GF(3) sei für F40 und F108 aus Platzgründen ausgeschlossen (14 bzw. 18 Punkte, PG(2,3) hat 13). Das war falsch. Die Zählung setzte paarweise verschiedene Punkte voraus. Codex zeigt, dass zusammenfallende Fernpunkte genügen.

**übernommen (Quelle)** — L. Eriksson, „Primal–Dual Moving-Frame Barriers, Parity Jumps, and Constructive Upper Bounds for the Tensor Rank of ⟨3,2,m⟩“, Dezember 2026, ARR-2026-2RB6E9VZMG86RT9Z-v1. Das PDF hat Justus im Chat hochgeladen; es liegt wegen des Urheberrechts nicht im Repo. Inhalt:

- LP-Grenzen des Moving-Frame-Systems auf unserem Stand `f7252d9a`: 63/13 für alle Körper, 223/46 bei D′ = 0 (Charakteristik ≠ 2), bedingt 606/125.
- Paritätssprünge an ungeraden Vielfachen von 13 und bei m = 26, 46, 79.
- Hopcroft–Kerr 5m in Lean ohne Mathlib.
- Kein Verfahren unter 5m. Im Abstract steht „D′ = 0 (char K = 2)“, im Text richtig char ≠ 2.

**gerechnet (Programm)** — Seine Tabelle 4 (m = 13 bis 92) habe ich mit max(⌈626m/129⌉, ⌈(24m+7)/5⌉) für alle Körper und zusätzlich ⌈1626m/335⌉ bei 2 ≠ 0 verglichen. Unsere Schranken liegen bei jedem m gleich hoch oder höher, auch gegenüber seinem bedingten Wert 447 bei m = 92. Sein „No-go über 63/13“ gilt für sein festes System aus 30 Ungleichungen. 626/129 nutzt weitere Ungleichungen (reine Rückkehrfehler, Liftquotienten) und widerspricht ihm nicht.

## 26. Nachtrag (13.12.2026, Vormittag): F₂-Ergebnisse, Radar, Fable-Lauf

**gerechnet (Programm)** — PR #1049 (Codex, `codex-f2-moonshot.md`): `3x2x16-r79-gf2-codex.json` (SHA-256 `41a7772b…e428`) besteht den eigenen Prüfer bei p = 2: 192 Einheitspaare, 200 Zufallsproben, kein Fehler, 5m − r = 1. Das ist ein zweiter binärer 79er, laut Codex aus dem Q11-Gerüst und damit außerhalb von 𝔎*. Besser als 79/16 ist er nicht.

**übernommen (Quelle)** — PR #1049: Bei e = 2 gilt laut vollständiger Raumrechnung unter B1 und B2 D ≥ 20, also kein Block unter 79/16. Bei e = 4 bleibt die Frage offen. PR #1051 (Claude Code, Flip-Graph): kein Verfahren unter der Startlänge. Die Suche findet nicht einmal den bekannten 79er, ihr Fehlschlag sagt also nichts darüber, ob bessere Verfahren existieren. Beide nicht gegengelesen.

**übernommen (Quelle)** — Forschungsradar (ChatGPT), zwei Arbeiten, beide ohne Bezug zur Neuheitsaussage für ⟨3,2,m⟩:

- H. Fu, M. S. Mortazavi, „Applying Reinforcement Learning to Fast Matrix Multiplication via Flip Graphs“, arXiv:2612.14593 (ACML 2026). Ein Decision Transformer steuert die Flip-Graph-Suche, nur die Formate 2×2×2, 2×3×3, 2×3×4 und 3×3×3 mit Koeffizienten in {−1, 0, 1}. Sie verweist auf Perminovs Open-Source-Werkzeug (arXiv:2603.02398, 2606.02480). Die Literaturwache sollte prüfen, ob Perminovs Tabellen ⟨2,3,m⟩ oder eine Permutation mit großem m führen.
- S. Fan, Z. Wang, „Exact Rank of the One-Layer Boundary of Matrix Multiplication“, arXiv:2612.09548 (6.12.2026; Surd AI, mit GPT-6.2 Astra). Exakter Rang des Randtensors beim Erweitern aller drei Indexmengen um eins, über jedem Körper. Kein Verfahren für ⟨3,2,m⟩. Gelesen über alphaXiv, weil arXiv für den Abrufdienst gerade gesperrt war.

**übernommen (Quelle)** — Fable-Lauf zum Konstruktionssatz abgeschickt (Batch `claude:msgbatch_01LMjUXV1GKCYgWdSmXvWcv8`, effort high, 128.000 Tokens, Grundlage `main` bei `451bf5a`, 11 Dateien). Freigegeben von Justus am 13.12.2026 um 9:37 Uhr.

**übernommen (Quelle)** — ChatGPTs Palomar-Entwurf liegt als `erkundung/chatgpt-palomar-pappus-v2.md`. Er ist ungeprüft und muss vor der Verwendung korrigiert werden:

- Die Lean-Arbeit in #1043, #1046, #1047 und #1050 stammt von Claude Code (Opus 5.5), nicht von Codex.
- Der Begleitchat ist Claude Opus 5.5.
- Der Titel „over every field“ führt in die Irre.
- Der Zuschnitt folgt noch Teil A ohne B, das ist durch den Stufe-16-Entwurf (zweite Fassung) überholt.
- Die URL zu Eriksson ist ungeprüft.

## 27. Nachtrag (13.12.2026, 10:30 Uhr): Fables Kernsatz

**übernommen (Quelle)** — `claude/fable-kernsatz.md` (Claude Fable, Batch `claude:msgbatch_01LMjUXV1GKCYgWdSmXvWcv8`, rund 2,34 US-$, vollständig).

- **Satz A** (Ergänzung mit ausdrücklicher Identität je Basisvektor, ohne Brent-Rechnung).
- **Satz B** (rk Ψ + D ≤ 3·rk R; bei x = 0 ein Verfahren mit m = 2ℓ − rk R, r = 6m − ℓ).
- **Satz C** (Abschälkriterium für rk Ψ = 2ℓ, skalierungsfest).
- **Satz F** (Netzfamilie): Jedes gepaarte System aus n_T Dreiecks- und n_S Punktatomen mit treuer Realisierung liefert m = (11n_T + 13n_S)/2 und r = 27n_T + 32n_S, über jedem Körper mit mindestens drei Elementen. Das deckt S + S (64 bei 13), F27, F40 und F108 mit einer einzigen Zweiparameter-Realisierung ab, ohne Lifts. Sterne werden nach Marken gebildet, und das erklärt Codex' Befund über GF(3).
- Am Ende steht ein Plan für Lean in vier Stufen.

**gerechnet (Programm)** — `begleitchat-pruefung-fable-realisierung.py` (sympy) prüft die Tabelle in §5.3:

- Die 27 Netzinzidenzen verschwinden identisch in b und t.
- Die 54 übrigen Werte haben nur die Faktoren b, b − 1, t und t + 1. Die Realisierung ist also genau für b ∉ {0, 1}, t ∉ {0, −1} treu.
- Die Netzstruktur j ≡ k − i + 1 (mod 3) stimmt.
- Probe mit (b, t) = (2, 1) über GF(3) sowie (2, 2) über GF(5) und GF(7): treu.
- Die Zahlen (m, r) in §5.4 folgen aus den Formeln von Satz F.
- Nicht nachgerechnet: die Sätze A bis C selbst, die Vorzeichen in §1 und die Ränge rk R und rk Ψ am konkreten Kern.

**offen** — Gegenlesung durch ein Nicht-Claude-Modell (Regel: nach Fable liest ein Nicht-Claude-Modell). Eine Gegenprobe der Ränge an F27, F40 und F108 über GF(3) und ℚ, gebaut aus dem Kern nach §5.1. Danach entscheidet Justus, ob der Konstruktionssatz in Lean angegangen wird (Plan am Ende des Berichts).

## 28. Nachtrag (13.12.2026, 11 Uhr): Gegenlesung und Rang-Gegenprobe zu Fables Kernsatz

**übernommen (Quelle)** — `chatgpt-gegenlesung-fable-kernsatz.md` (ChatGPT, Lesestand `03dc7bf`). Gesamturteil „trägt“ für Satz A, A′, B (i) bis (iii), B′, Satz C und Satz F §5.2. Dazu drei Präzisierungen für Lean:

- In A′ wird die gemeinsame Familie aus Q_t und den Eckbasen ergänzt.
- Im Gleichheitsfall von B wird die Injektivität von K^T ⊕ P₁ ⊕ P₂ ⊕ P₃ → U ausdrücklich benutzt.
- Für Cov_v genügt die Inklusion.

Nicht geprüft hat ChatGPT die Realisierungstabelle (vom Begleitchat gerechnet, §27) und die Paarlisten.

**gerechnet (Programm)** — `begleitchat-kernsatz-gegenprobe.py` baut den Netzkern nach `claude/fable-kernsatz.md` §5.1 aus Atomen und Paarung. Es prüft dabei die Paarbedingungen, rechnet e, ℓ, D, rk R, rk Ψ und x und erzeugt das Verfahren nach Satz A. Das Verfahren wird auf allen Paaren von Matrixeinheiten geprüft. Bei F108 sind die Flip-Paare selbst berechnet, nicht übernommen.

| Kern | Körper (b, t) | ℓ | e | D | rk R | rk Ψ | x | m | r | Fehler |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| S + S | GF(3) (2,1) | 14 | 2 | 17 | 15 | 28 | 0 | 13 | 64 | 0 |
| F27 | GF(3) (2,1), GF(5) (2,2), GF(4) (ω,ω) | 27 | 4 | 33 | 29 | 54 | 0 | 25 | 123 | 0 |
| F40 | GF(3) (2,1), GF(4) (ω,ω) | 40 | 6 | 49 | 43 | 80 | 0 | 37 | 182 | 0 |
| F108 | GF(3) (2,1), GF(4) (ω,ω), GF(7) (2,2) | 108 | 18 | 135 | 117 | 216 | 0 | 99 | 486 | 0 |

**gerechnet (Programm)** — Das so erzeugte F108-Verfahren über GF(3) besteht auch `begleitchat-pruefung-json.py` (1188 Einheitspaare, 200 Zufallsproben, kein Fehler). Die JSON-Datei ist reproduzierbar und liegt deshalb nicht im Repo.

**hergeleitet (Prosa)** — Damit stimmen die Kenngrößen aus Satz F an allen vier Kernen. Die Konstruktion nach Satz A liefert in den Charakteristiken 2, 3, 5 und 7 korrekte Verfahren, und zwar aus einer einzigen Realisierung ohne Lifts. Für Körper mit mindestens drei Elementen gibt es immer eine zulässige Wahl: Für a ∉ {0, 1} nimm b = a, und t = a, falls a ≠ −1, sonst t = 1.

**offen** — Lean-Fassung (Auftrag an Claude Code). Kerne außerhalb der Netzfamilie (GF(3)-Blöcke bei m = 15 und 16, binäre Blöcke) deckt Satz F nicht ab.

## 29. Nachtrag (13.12.2026, Mittag): Astras Durchsicht, Lean-Kernsatz, 74er über GF(3), Deep Research

**gerechnet (Programm)** — Astras Durchsicht (`erkundung/codex-durchsicht-einreichungsplan.md`, PR #1059): Die Kombination

5·`brent_row_seven` + 20·`brent_row_eleven_pure` + 5·`quadratic_row_pure` − 40·(erste) − 12·(zweite Gleichung aus `slope_dimension_identities`), mit x = 5r − 24m,

habe ich symbolisch nachgerechnet. Sie ergibt exakt 30g + 15v + 260e + 100h + 15a + 30T + 35p ≤ 680r − 3300m, also 165m ≤ 34r in Charakteristik 2. Die Satzköpfe der fünf Lean-Lemmata habe ich aus den Paketen abgeschrieben. Der Punkt mit Gleichheit in allen fünf Zeilen, (m, r, d, s, B, q) = (68, 330, 9, 39, 30, 6), stimmt. Lean-Lauf: offen (Auftrag `paket-165-34`).

**übernommen (Quelle)** — Lean-Kernsatz (Claude Code, `paket-kernsatz`, PRs #1057, #1061, #1063):

- Etappe 1: Satz A als allgemeiner Satz.
- Etappe 2: Satz B für beliebige Kerne (`satzB_general`, `satzB_injective` ohne die Bedingung von B′).
- Etappe 3: Netz, Satz F und die Endpunkte `tensorRank_3_2_25_le`, `tensorRank_3_2_37_le`, `tensorRank_3_2_99_le` unter ∃ a ∉ {0, 1}. Ohne Zertifikatsdaten, `decide` nur für endliche Netzaussagen. Rund 2.400 Zeilen.
- Lokal gebaut, Actions für Etappe 3 bei Abfassung offen.
- Satz C ist nicht allgemein formalisiert, nur sein Einsatz im Netz. Ob die Lean-Kerne dieselben Termlisten liefern wie die gespeicherten Verfahren, ist nicht geprüft.

**gerechnet (Programm)** — `chatgpt-pappus-gf3-m15-sternrelationen.md` (ChatGPT). Beide Skripte aus dem Anhang laufen und reproduzieren die Angaben:

- Ränge 16, 16, 17, 15; D = 18, D_sat = 19;
- rk Ψ steigt von 30 auf 32;
- Eckränge 9, 10, 10, Summe 29, U = 45;
- die A1-Basis hat Rang 45;
- die Zusatzrelation v = s₅ + s₁₄ hat vor der Identifikation das Bild e₂ + e₁₂, danach 0;
- Brent-Prüfung des 74ers modulo 3 ohne Fehler.

Inhalt: Der 74er liegt außerhalb der Netzfamilie und braucht eine zusätzlich gesetzte Sternrelation. Dafür gibt es das hinreichende Kriterium (*) rk Ψ(R) + D_sat = 3·rk R. Fables „genaue Bedingung“ in §6 des Kernsatzberichts ist nicht als notwendig und hinreichend zu lesen.

**übernommen (Quelle)** — Gemini Deep Research zur Literaturlage (`erkundung/literatur/gemini-deep-research-3-2-m-2026-12-13.pdf`, SHA-256 beginnt mit `441c170a36282ee7`). Ergebnisse:

- Kein exaktes bilineares Verfahren für ⟨3,2,m⟩ oder eine Permutation unter 5m gefunden.
  - Sedoglavic bis m = 32: 5m.
  - Perminovs `docs/ranks.md` bis m = 16 über ℤ_T, ℤ, ℚ: 5m.
  - Ebenso AlphaEvolve, Kauers–Moosbauer, Kauers–Wood, Arai et al. und Moosbauer–Poole.
- Abzugrenzen:
  - Grenzrang ⟨2,3,5;24⟩ und ⟨2,3,6;29⟩ bei Dumitriu et al. (arXiv:2610.13905);
  - kommutatives Modell 4m + 2 bei Rosowski (arXiv:1904.07683).
- Keine Konstruktion mit Pappus-Konfiguration, Fano-Ebene oder 3-Netzen. Nächstverwandt: die Hesse-Konfiguration bei Conner (arXiv:1711.05796), nur für den symmetrisierten Tensor 3×3.
- Eriksson (ARR-2026-2RB6E9VZMG86RT9Z) war für Deep Research nicht öffentlich auffindbar.
- Unsere Palomar-Einträge und ein MathWorld-Eintrag werden als vorhanden genannt.

Die Angaben sind nicht einzeln nachgeprüft. Der Bericht trennt „in der Quelle gelesen“ von „erschlossen“.

**offen** — Für den Eintrag:

- Dumitriu et al. (Grenzrang) und Rosowski (kommutativ) in die Abgrenzung aufnehmen.
- Eriksson nur mit einer überprüfbaren Fundstelle zitieren.
- Die Literaturwache am Einreichungstag wiederholen.

## 30. Nachtrag (13.12.2026, 12:45 Uhr): Paket M, Kernsatz auf main, Gegenlesung zu SQ, Palomar-Entwurf v3

**übernommen (Quelle)** — Kernsatz Etappe 3 (PR #1063, Claude Code) ist gemergt, beide Läufe grün. Endpunkte `tensorRank_3_2_25_le`, `tensorRank_3_2_37_le` und `tensorRank_3_2_99_le` (123, 182, 486) unter ∃ a ∉ {0, 1}. Laut Bericht nur Standardaxiome, kein `native_decide`. Einschränkungen laut Bericht:

- Formalisiert ist nur die Richtung „b ∉ {0, 1}, t ∉ {0, −1} ⇒ treu“, nicht Fables „genau dann“.
- Satz C ist nicht allgemein formalisiert, nur sein Einsatz im Netz (für rk Ψ = 2ℓ).
- Die 27 Paare von F108 hat ein Skript erzeugt; Lean prüft alle Bedingungen selbst mit `decide`.
- Ob die Lean-Kerne dieselben Termlisten liefern wie die gespeicherten Verfahren, ist offen.

Damit liegt der Kernsatz-Weg für 486 grün auf `main`, wie es Protokoll 0.20 für den Stufenstart verlangt.

**übernommen (Quelle)** — Paket M der A₉-Kette (PR #1060, Claude Code) ist gemergt, beide Läufe grün. Schnittstelle für N: `outer_cubics_independent`, `outer_cubics_independent_exists`, `CubicData` mit `def_val`, `crd_ne_zero`, `rootCrd_normal_nonprop`, `card_dfc`. Der Auftrag für Paket N liegt als `erkundung/char2-allgemein/claude/auftrag-claude-code-a9-paket-n.md` vor (Weg ohne Bézout nach `chatgpt-a9-nr31-ohne-bezout.md`).

**übernommen (Quelle)** — Antigravity (Gemini) hat Abschnitt 2.2 von `chatgpt-kernsatz-sternquotient.md` gegengelesen (`antigravity-gegenlesung-sternquotient.md`, PR #1068, gemergt). Alle vier Schritte tragen, über jedem Körper einschließlich Charakteristik 2. Vermerk: Die Schlitzidentität aus Satz A ist im SQ-Bericht nur zitiert, nicht ausgeschrieben; Antigravity hat sie direkt über drei Rang-eins-Projektoren bestätigt. Damit ist SQ außerhalb von OpenAI gegengelesen. SQ gehört nicht in die laufende Einreichung (Etappe 4 in Lean später).

**übernommen (Quelle)** — PR #1066 (165/34): Nach den Merges von #1063 und #1060 gab es wieder einen Konflikt in der Modulliste. Ich habe ihn durch einen Merge von `main` gelöst (Commit `055bf4d`), beide Blöcke behalten, kein Force-Push. Die Läufe stehen neu an.

**übernommen (Quelle)** — Palomar-Entwurf v3 von ChatGPT, unverändert abgelegt als `erkundung/chatgpt-palomar-pappus-v3.md` (SHA-256 beginnt mit `451ece87418ddf84`). Er folgt Stufe 16 (neun Aussagen, Variante A 165/34 oder B 626/129, Kernsatz-Weg oder drei Zertifikate).

**hergeleitet (Prosa)** — Korrekturen für die Endfassung:

1. Die Fundstelle des früheren Eintrags (I.8, II.2) ist `https://palomar-registry.org/entry?id=PALOMAR-2026-12-10-000009`, nicht die Seite unter open-research-index.vercel.app.
2. Bei Variante A fehlt die Lean-Arbeit zu 165/34 (PR #1066, Claude Code) in den Credits und PR-Listen (II.2, II.3).
3. Frühere Lean-Arbeit von Codex (zum Beispiel #1042 zu 626/129) fehlt. v3 lässt die Formalisierer der Untergrenzen selbst offen. Vor dem Endtext eine Herkunftstabelle aus dem LOG bauen: welcher PR von welchem Modell.
4. Release-Wahl: Der Kernsatz-Weg ist grün auf `main`. 165/34 hängt am Lauf von #1066 auf dem gemergten Stand.
5. Die Angabe zu Gemini („SAT investigations“) vor Übernahme im LOG belegen oder streichen.

**offen** — Wortlaut der Endfassung, Abgleich der neun Signaturen mit der Solution, Literaturwache am Einreichungstag.

## Nachtrag 17.12.2026, 19:50: Pappus bei p ≥ 3: ⟨4,2,14⟩ mit 89 Produkten (Fable, Pull Request 1516)

**Bericht:** `claude/fable-pappus-p3.md` mit dem Ordner `claude/fable-pappus-p3/`, Lesestand `c5a0c96`. Fable hat ⟨4,2,m⟩ gewählt, ⟨3,3,m⟩ nicht bearbeitet.
- **Konstruktionssatz für ⟨n,2,m⟩:** Die Sätze A und B gelten wörtlich. Im ausgeglichenen Fall ist r = (3n+1)m/2 − e/2.
- **Katalogverfahren:** ⟨4,2,5⟩ mit 32, ⟨4,2,8⟩ mit 51 und ⟨4,2,11⟩ mit 70 haben genau diese Kernform. Das Verfahren mit 32 liegt auf der Reye-Konfiguration (12 Punkte, 16 Geraden in P³), dem räumlichen Gegenstück zum Pappus-Netz.
- **Neu:** Ein Reye-Kern mit ℓ = 23 und e = 4 gibt **⟨4,2,14⟩ mit 89 Produkten**. Der Katalog hat 90, in jeder Körperklasse. Daraus folgen die Steigung 89/14 ≈ 6,357 statt 70/11 ≈ 6,364 und mit Blocksummen ⟨4,2,25⟩ ≤ 159 und ⟨4,2,28⟩ ≤ 178.
- Ob das Muster weiterläuft (e = 5, 6), ist offen.

**Nachgerechnet vom Begleitchat** (eigener Prüfer, exakte Brüche, alle 12 544 Brent-Gleichungen):
- `reye_4x2x14_r89_q.json` über ℚ: 0 Abweichungen;
- die Dateien für GF(5), GF(7) und GF(13) jeweils modulo p: 0 Abweichungen;
- `reye_4x2x11_r70.json`: 0 Abweichungen;
- Kontrolle des Prüfers: Ein geänderter Koeffizient gibt 104 Abweichungen, ein weggelassenes Produkt 1 548.

Die Nenner der ℚ-Datei haben nur die Primteiler 2, 3, 5, 7 und 13. Damit gilt R(⟨4,2,14⟩) ≤ 89 über jedem Körper der Charakteristik ≠ 2, 3: in Charakteristik 0 und p ∉ {2, 3, 5, 7, 13} über die ℚ-Datei, für p = 5, 7, 13 über die eigenen Dateien. Zusammen mit der Untergrenze 6m + 3 = 87 (`n4-familie-6m3`) gilt 87 ≤ R(⟨4,2,14⟩) ≤ 89 bei 2, 3 ≠ 0.

**Einschätzung:** Das ist eine neue Obergrenze unter dem Katalogstand, wie bei ⟨3,2,m⟩ aus einer Inzidenzkonfiguration, diesmal der Reye-Konfiguration statt des Pappus-Netzes. Neu ist sie nur, wenn sie nicht schon anderswo steht. Fable hat außerhalb des Benchmarks nicht nachgesehen, eine kurze Literaturwache ist also nötig. Charakteristik 3 ist offen (über F₃ nichts gefunden, F₉ nicht versucht), Charakteristik 2 fällt aus.
