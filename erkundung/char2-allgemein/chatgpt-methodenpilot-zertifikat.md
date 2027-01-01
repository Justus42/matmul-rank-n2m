Außerhalb der Stufen, ungeprüft, kein Status.
(Hinweis des Begleitchats, 01.01.2027: Wörter wie „geprüft“ bezeichnen in diesem Bericht Rechen- oder Kernelprüfungen, keinen Status nach Abschnitt 5.)

# Methodenpilot: kernelgeprüfte endliche Zertifikate für den H6-Skalartest

OpenAI ChatGPT (Dot, genaue Modellversion nicht verifiziert), 01.01.2027.

| Ergebnis | Belegart | Geltungsbereich |
|---|---|---|
| Gemeinsamer endlicher Regelraum, Übersetzung tatsächlicher affiner Formen und beliebiger Parameterbelegungen | Lean geprüft | H6-SΩ-Skalarmodell bei k=0, eindimensionalem Quotenraum |
| Alle 362 negativen Karten des tatsächlichen 370-Karten-Registers | Lean geprüft | relativ zum übergebenen Kartenregister und den mathematischen Eingängen |
| Acht übrige Karten haben explizite positive Modellbelegungen | Lean geprüft | Rest des Skalarfilters, **kein** echtes Brent-Verfahren |
| XOR-Span-Checker zählt genau die verschiedenen Teilmengensummen; Quotientenreduktion und Masken-Decodierung stimmen | Lean geprüft | allgemeiner Span-Checker; Quotient über F₂³ |
| Gegenproben: ohne SΩ.2 sind alle 362 negativen Karten möglich; zwei echte Modellzeugen für den schwächeren Test | nachgerechnet / Lean geprüft | 370er Skalarregister |
| H6-Endbäume oder ganzer Rang 70 in Lean | offen | nicht durch dieses Paket behauptet |

**Urteil zuerst.** Der kleine Pilot ist positiv. Ich habe nicht bloß die bisherige Python-Ausgabe in eine Lean-Konstante geschrieben. 362 konkrete Karten sind mit einem einzigen allgemeinen Finite-Model-Prinzip ausgeschlossen. Lean rechnet die aus den affinen Vektorformen abgeleiteten skalaren Bedingungen nach, nicht nur eine extern erzeugte Liste von Ergebnissen. Ein allgemeiner Brückensatz quantifiziert über beliebige Parameterbelegungen und alle 512 Stützmengen-Kombinationen. Die ursprüngliche Elimination der drei Farbbedingungen ist als Gegenprobe falsch: Sie lässt alle bisher 362 negativen Karten passieren. Das ist formale Arbeit an einem benannten Blatt (B41), nicht nur eine Demonstration an einem erfundenen kleinen Problem.

## 0. Quellen und Integrationsgrenze

Übernommen: [OpenAI/math, Update #12, a2bbc6fd](https://github.com/openai/math/commit/a2bbc6fd79ca59f967fa6599169d1e688ca75185); [FiniteModel/Certificate.lean](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/Tactic/FiniteModel/Certificate.lean); [FiniteModel/Basic.lean](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/OAI/Tactic/FiniteModel/Basic.lean); [Hadwiger-Nelson-Prüferarchitektur](https://github.com/openai/math/blob/a2bbc6fd79ca59f967fa6599169d1e688ca75185/lean/scripts/plane-coloring/README.md). Gelesen: taktische Architektur mit einer mathematischen Frontend-Semantik, Grounding, externem SAT-/Relationserzeuger und nachprüfbaren Teilmodulen. Das ist die Anregung. **Die OpenAI-Taktikbibliothek selbst wurde nicht importiert oder ausgeführt**: Für den sehr kleinen booleschen Raum der Karten ist direktes kernelgeprüftes Entscheiden einfacher als eine zusätzliche SAT-Kodierung. Den Unterschied nicht verwischen.

N2M [3478d298](https://github.com/Justus42/matmul-rank-n2m/commit/3478d298585b53f9388b9715a6c1394cf87db686) (#2245): `erkundung/char2-allgemein/chatgpt-f2-h6-u-eins.md` §4 SΩ, Prüferordner `chatgpt-f2-h6-u-eins` mit `scalar.py`, `audit_scalar.py`, `ref/scalars.txt`, `ref/cards.sha256`. Opus-Gegenlese #2235 §(d): SΩ.2 trägt und ist entscheidend; SΩ.3 entbehrlich. `opus-gegenlesung-weg-siebzig.md` #2244 liefert inzwischen eine Monotonieprüfung von E49 und Gegenproben für alle kleineren Auswahlen; die Satz-P-Reparatur ist darin nachgerechnet, nicht unabhängig neu hergeleitet. Unser Pilot ersetzt E49 nicht.

Wir verwenden die **exakten lokalen Originalkarten aus meiner Lieferung vom 31.12.**, über SHA256 gegen die dortige Referenz abgesichert. 378 Karten sind nach dem vorhergehenden Wurzeltest vorhanden; 8 gehören nicht zum Rang-eins-Skalartest und bleiben außen vor; 370 gehören dazu. Davon 362 negativ, 8 positiv. Die 828 Eingangsmasken B41 und vollständige Kette mit ihren Normalformtransfers werden nicht in diesem Pilot neu erzeugt. Die Vollständigkeit des Kartenregisters, der früheren Wurzeltests und der Formeln SΩ.2 aus der ursprünglichen Geometrie muss beim Einbau getrennt formalisiert werden.

## 1. Was der Prüfer formal tatsächlich sagt

Hergeleitet: Aus einer Karte werden drei Farben, drei Punkte L₀, die affinen Werte der aktiven Slotformen, der μ-Formen und der EC-Vektoren sowie Zusatzbits und σ-Schranken extrahiert. Der Parser folgt dem Originalformat. In `generate.py` werden identische **ursprüngliche** 5-Komponenten-Vektorformen innerhalb der Karte zusammengefasst. Die 5 Koeffizienten von insgesamt 8955 verschiedenen Vektorformen bleiben erhalten. Es wird nicht lediglich das Ergebnis der alten skalaren Projektion als wahr vorausgesetzt. Die Python-Batchdateien enthalten die Formvektoren, zugehörige Indizes, η, die L₀-Punkte, Zusatzbits, Schwellen. In Lean:

- `proj eta r` führt die XOR-Projektion aus den fünf Komponenten aus.
- `words c` ist die daraus berechnete Liste der tatsächlichen affinen Masken.
- `repr` prüft, dass jede Maske 0,1,λ oder λ xor 1 ist. Bei diesen Karten ist der variable Teil tatsächlich höchstens eindimensional. Die 36–49 bzw. teils 53 alten Parameter werden also nicht einzeln enumeriert.
- `interpret` wertet eine solche Maske aus der einzigen Booleschen Größe s=ev(λ) aus.
- `IsEvaluation ev` fordert ev(0)=false, ev(1)=true und Additivität für XOR. `interpret_correct` und `table_correct` prüfen nicht nur eine finite Tabelle: Sie sind allgemeine Lean-Theoreme für **jede** solche Auswertung. `Affine.lean` leitet die Eigenschaft konkret für jede Liste der auf eins gesetzten positiven Parameterkoordinaten her.

Der Leser kann die Aussage `pilot_affine` in `Meta.lean` direkt verwenden:
```lean
theorem pilot_affine (c : Card) (hc : c ∈ negativeCards) (is : List Nat)
    (hi : ∀ i ∈ is, i ≠ 0) (e : Nat) (he : e < 512) :
    feasible c (values c (evalAt is)) e = false
```
`negativeCards` wird als Liste der wirklich geprüften Karten erzeugt. Jedes Element trägt schon einen Lean-Beweis `check c = true`. Das ist deutlich stärker als die Feststellung, dass eine bestimmte Liste negativer Ausgaben reproduziert wurde.

**Grenze des Frontends:** Das originale Vektorkartenformat, Auswahl von η aus MP, Wahl von L₀, b/g/t, Bildung der Zusatzbits und Rangschwellen stammen aus dem externen Parser/Generator. Diese Verbindung ist hier durch die unveränderten Originalkarten (Hashes) und zwei unabhängige Python-Auswertungen geprüft, nicht als Lean-Theorem über den gesamten vorgelagerten H6-Mathematikrahmen. `Shape.lean` prüft im Kernel die Dimensions-/Indexbedingungen der erzeugten negativen Karten, einschließlich aller Formindizes, Fano-Dreierrelation und Ein-Bit-Zusatzkanäle. Die vollständige mathematische Übersetzung vom ursprünglichen hypothetischen 69er in genau diese Karten ist nicht hier geleistet.

## 2. Der endliche Regelraum

Hergeleitet/Lean geprüft: Die drei Stützmengen sind drei 3-Bit-Masken. Jede ihrer Kombinationen wird durch e∈[0,512) eindeutig repräsentiert. `Quotient.lean` enthält den kernelgeprüften Decodier-Satz für alle 512 Kombinationen. Keine verdeckte Suchkappe, keine Fallunterdrückung unter der Symmetrie. Da es höchstens zwei skalare Auswertungen gibt, sind es höchstens 1024 Fälle pro Karte. `forced` fordert, dass alle aus F und μ erzwungenen Stützen enthalten sind.

Pro Farbe k sei Ec die gewählte Stütze ohne die μ-aktiven Stellen. `cols` baut die Spalten aus den aktiven Kartenvektoren und den tatsächlich gemeinsam möglichen inaktiven Fano-Rahmen. Es rechnet im Quotienten A/<P> mittels `modPoint`: wähle das höchste nichtnullige Bit von P und reduziere an dieser Stelle. Die resultierenden 3-Bit-Repräsentanten besitzen eine redundante Koordinate, aber dieselbe Dimension wie die 2-Bit-Koordinaten des ursprünglichen unabhängigen Audits. `modPoint_add` und `modPoint_equal` sind Lean-Theoreme über alle P,v,w∈F₂³, P≠0; die Gleichheit der Bilder ist genau v=w oder v+w=P. Die verschiedenen Punktquotienten stehen in getrennten Blöcken. `need` ist die nichtnegative Version von 2|Ec|+j_c−σ_c.

Dann verlangt `feasible`:
1. die erzwungenen Stützen sind enthalten;
2. für jede Farbe spanCard(cols)≥2^need (SΩ.2);
3. der gemeinsame Tensor-/EC-Spann hat mindestens 64 Elemente (Rang≥6), mit den gewählten inaktiven Rahmen.

Es sind genau die notwendigen Bedingungen des alten Skalarfilters, nicht das vollständige Brent-System. SΩ.3, LPΩ, C13 oder ein zusätzlicher numerischer Preisfilter werden hier nicht benutzt. `check` durchläuft die beiden möglichen Werte der gemeinsamen skalaren Form und alle e, verwirft alle mit mindestens einer verletzten Bedingung. `sound` leitet aus check=true, dem Auswertungssatz und der Vollständigkeit von List.range den universellen Ausschluss ab; der Rest sind konkrete Kernelberechnungen.

## 3. Warum die binäre Rangrechnung kein ungesichertes Orakel ist

Hergeleitet/Lean geprüft: `spanCard` beginnt beim Span {0} und fügt zu jeder Zeile a alle x+a hinzu, solange a noch nicht im Span liegt. Falls a darin liegt, ändert sich der Span nicht. Das vermeidet wiederholte Dubletten. In `Span.lean` ist `allSums` die mathematische Definition aller XOR-Teilmengensummen (mit möglichen Wiederholungen). Die Theoreme `mem_step`, `closed_step`, `nodup_step`, `fold_mem` zeigen:
- die erzeugte Liste ist abgeschlossen unter XOR,
- jeder Schritt entspricht genau dem Hinzufügen der neuen Teilmengensummen,
- die Liste bleibt duplikatfrei,
- die endgültige Liste enthält genau die Elemente des mathematischen Spanns.

Das zusammengefasste Theorem `exactSpan` liefert eine duplikatfreie Liste der Länge spanCard(rs), die genau allSums(rs) repräsentiert. Der allgemein bekannte Übergang von der Elementzahl eines endlichdimensionalen F₂-Vektorraums zur Zweierpotenz seiner Dimension ist im tatsächlichen Repo-LinearAlgebra-Modell noch anzubinden; hier ist das exakte finite Zählmodell bereits geprüft. Die Kernrechnung braucht keine Mathlib-Importe und keine numerische Gaußroutine.

## 4. Ergebnis der Rechnung und Gegenproben

- 378 Originalkarten: SHA256 aller Dateien gegen die Referenz der alten Lieferung; 8 fallen außerhalb der Skalarvoraussetzung.
- 370 Skalarfälle mit insgesamt 8955 deduplizierten, noch nicht projizierten 5-Komponenten-Affinformen.
- 362 Lean-Theoreme `checked_ID`; in 25 unabhängig kompilierbare Module mit bis zu 15 Karten aufgeteilt.
- 8 positive Karten: 104_76, 104_77, 105_76, 105_77, 110_0, 110_74, 111_0, 111_74. Neben check=false werden ihre **tatsächlich erfüllten** Modellbelegungen in `Controls.lean` als Theoreme geprüft (kein falsches Positiv wegen kaputter Eingabe).
- Zwei Gegenproben im Kernel: Karte 40_0 mit e=127 und 43_0 mit e=463, s=false. Erzwungene Stützen und Zielspannbedingung gelten, der volle Farbtest scheitert. Diese sind echte Modellzeugen für das Weglassen von SΩ.2. Unabhängige Python-Gegenrechnung für alle 370 Karten: ohne diese Farbtests überstehen alle 362 vorher negativen Karten den schwächeren Test.
- Der alte Literalspann-Audit, die unabhängige 2-Bit-Quotienten-/Gaußrechnung, die neue deduplizierte Lean-Spannzählung stimmen am gesamten Skalarregister überein. Das ist besonders wichtig für die falsche-vollständige-Regel-Gefahr.

**Prüfstatus:** ausgeführt mit Lean 4.36.0 (611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9), exakt der Toolchain des N2M-Repos. `by decide` (Kernelreduktion), **kein native_decide**, kein `sorry`. Für `pilot`, `pilot_affine`, `exactSpan`, `sound_affine` meldet `#print axioms` nur propext, Classical.choice, Quot.sound. Die kleinen Quotienten-/Decodier-Theoreme hängen allein von propext ab. Kompilation aller 25 Module sowie Aggregate, Formate und Kontrollen durchgeführt. Comparator und nanoda habe ich nicht ausgeführt; das ist keine fertig geprüfte Palomar-Einreichung.

## 5. Aufwand und Vorschlag für die Formalisierung der 70

Hergeleitet: Der Handcode der gemeinsamen mathematischen Checker (`Check.lean`, `Span.lean`, `Affine.lean`, `Quotient.lean`) hat 321 Zeilen; dazu kurze Shape-/Meta-Module. 731068 Bytes automatisch erzeugte Batchquellen für 370 Karten, rund 43 MB OLean-Ausgabe. Diese Zahlen sind Speicher- und Strukturmaß, nicht die Behauptung, dass 321 Zeilen den gesamten B41-Schluss abdecken. Der Python-Prüfer ist als reiner Rechenlauf schneller; Zweck der neuen Architektur ist Kernelvertrauen und Reduktion der manuell zu formalierenden Fälle.

**Nächster sinnvoller Schritt [vermutet]:** Auf den tatsächlichen 28 Endbäumen von H6 den Baumchecker als eigenes allgemeines Regelsystem formulieren, analog zum Satz `sound`. Pro Knoten exportiert der bisherige Sucher ausschließlich belegte Verzweigungen und ein kurzes Rang-/Hall-/Spannzertifikat. Lean sollte aus den ursprünglichen Kandidaten und den Entscheidungen der Vorfahren prüfen, dass jede mögliche Auswahl in einem Kind liegt und dass jedes Blatt einen geprüften Widerspruch liefert. Keine CAP als Widerspruch. Nicht wieder die entbehrlichen LPΩ-/SΩ.3-Teile mitformalisieren. Die separate Vollständigkeitsbrücke der Eingangskarten (E49 und restliche Register) bleibt ebenso wichtig. Ein SAT/RUP-Backend aus OpenAI/math lohnt sich erst, wenn der konkrete Baum nicht mehr mit einer kompakten direkten Reflexionsrechnung zu prüfen ist.

Nach dem 14.8-Hermite-Piloten gibt es nun zwei verschiedene Arten der Formalisierungsersparnis: binäre anstelle generischer Erweiterungskörperarithmetik und ein gemeinsamer kernelgeprüfter Fallcheck anstelle manuell geschriebener Card-by-Card-Argumente. Keine neue Untergrenze und kein Repo-Eingriff.

## Reproduktion

ZIP enthält die Originalkarten der 378 Wurzelrestfälle, ihre Referenz-Hashes, die generierenden Python-Programme, eigenen Lean-Quellcode (keine Toolchain oder Binärdateien) und `expected.txt`. POSIX `run.sh` verlangt Lean **4.36.0** auf PATH oder den absoluten Pfad über `LEAN=/pfad/zu/lean`. Es braucht kein Mathlib, kein Lake, keine GPU und kein Netzwerk nach Installation dieser Toolchain. Es prüft die Hashes, erzeugt die Batchmodule frisch, rechnet auf höchstens zwei parallelen Lean-Prozessen, kompiliert die Theoreme im Kernel und vergleicht mit der Referenzausgabe. Auch bei `PYTHONSAFEPATH=1 sh run.sh`. Keine Repo-Änderung, keine unabhängige neue Gegenlese dieser Lieferung.

Die frische Ausführung aus der entpackten Liefer-ZIP mit `PYTHONSAFEPATH=1` und der genannten Toolchain endete mit Rückgabecode 0; die komplette Referenzausgabe war bytegleich.
