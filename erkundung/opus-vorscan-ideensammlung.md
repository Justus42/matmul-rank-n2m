Außerhalb der Stufen, ungeprüft, kein Status.

# Vor-Scan der Ideensammlung

Auftrag: `erkundung/auftrag-opus-vorscan-ideensammlung.md`. Grundlage: Stand `main`, Commit `4c7a1d5` (17.12.2026). Gelesen habe ich `CLAUDE.md`, `erkundung/ideensammlung.md` ganz, `erkundung/LANDKARTE.md`, die Abschnitte `ergebnisse`, `straenge` und `auftraege` von `erkundung/stand.yml` und die Dateiliste von `versuche/`. Einzelne Berichte und Lesenotizen habe ich nur gezielt per Suche geöffnet, wenn eine Idee anders nicht einzuordnen war. Welche das waren, steht in der Tabelle. Es gibt keine neue Mathematik und keine Beweisversuche. Alle Einordnungen sind meine Lesart der Fundstellen. Wo eine Fundstelle abweicht, gilt die Fundstelle.

Lage laut Auftrag: Hauptbereich ist B+, also (n+p)m + n über jedem Körper. Nebenher läuft Bündel A (A₉, A₁₀, A₁₁). Die Steigung über endlichen Körpern und binäres ⟨3,3,4⟩ sind geparkt. Das alte Ziel „Steigung fünf“ ist durch die Obergrenzen in B-043 hinfällig (LANDKARTE §1). Damit sind mehrere Ideen aus den Abschnitten 1 bis 4 überholt.

## Die drei besten Ideen nach Nutzen zu Aufwand

1. **Shrunk subspaces am Schwellenrand (Gemini-App, 17.12.), dient B+.** Der Schwellenrand L5/L6 mit Restprofil (u, q, l, s) = (0, 0, d, 0) ist die einzige Lücke von „plus zwei überall“, die mit den vorhandenen Werkzeugen nicht schließt (`format-npm/opus-plus-zwei-ueberall.md` §3). Für diesen Rand gibt es in `stand.yml` keinen laufenden Auftrag. Alle Restprofile haben dieselbe Gestalt. Ein einziges Argument könnte den ganzen Rand gleichmäßig schließen. Die Ideensammlung schneidet die Probe schon eng zu („Erzwingt (0, 0, d, 0) einen shrunk subspace, und widerspricht das der (SN)?“). Erster Schritt: diese Probe am kleinsten Beispiel ⟨7,3,7⟩ (Profil aus §3 des Berichts), mit Abbruch bei der ersten Stelle ohne Werkzeug. Modell: Fable, weil das Werkzeug neu ist. Aufwand: mittel. Größter Nutzen der Liste, weil die Probe den Hauptbereich trifft und dort die letzte strukturelle Lücke ist.
2. **Gegenlesung der Geradenträgerformel Q12 und von Q13 (Abschnitt 4), dient Bündel A.** Opus führt Q12 (S_η = 0, auch für η = L₀) und Q13 in `char2-allgemein/opus-a10-g1.md` §10 als nicht gegengelesene Eingänge von Satz 4 (A₁₀, L = 17). Hält Q12/Q13, steht die A₁₀-Kette auf festerem Grund. Kippt es, erfährt man es, bevor weitere Runden darauf bauen. Erster Schritt: Gegenlesung von Q12 und Q13 in `char2-allgemein/claude/chatgpt-globale-operatorstarrheit.md` (Autor ChatGPT). Modell: Opus. Aufwand: klein. Nutzen mittel, Aufwand am kleinsten, Ergebnis in jedem Fall verwertbar.
3. **Tangentensatz A11-3 als Hebel für A₁₀ bei L = 17 (Abschnitt 5, erster Punkt), dient Bündel A.** Der Tangentensatz ist für A₁₁ gegengelesen (`neon-gegenlesung-a11-tangentensatz.md`: trägt). In den A₁₀-Berichten vom 17.12. kommt er nicht vor. Dort gibt es aber κ_ω und den Kubikrang 10 (`opus-a10-g1.md` §§4, 7). Offen ist dort (G1*). Erster Schritt: ein Lesecheck ohne Beweisversuch, ob die Voraussetzung „reine Kubik κ aus einer linearen Ergänzungssyzygie“ in A₁₀ bei L = 17 vorliegt und ob der Satz an (G1*) ansetzt. Modell: Opus. Aufwand: klein. Fällt der Lesecheck negativ aus, ist die Idee mit geringem Aufwand erledigt.

Begründung der Reihenfolge: Platz 1 hat den größten Nutzen, weil er den Hauptbereich trifft. Sein Aufwand ist höher, aber die Probe ist eng geschnitten. Platz 2 und 3 sind klein und dienen dem Nebenbündel. Platz 2 sichert Vorhandenes und liefert deshalb sicher ein Ergebnis. Platz 3 kann neuen Fortschritt bringen, ist aber unsicherer.

Knapp dahinter liegt der SDP-Schnelltest (Gemini-App). Er ist klein, Strang 1.1 hat aber keinen Vorrang.

## Tabelle

Klassen: **E** = erledigt oder überholt, **V** = jetzt verfolgbar, **G** = geparkt, **N** = nicht verfolgen, **O** = offen (nicht einzuordnen). Pfade ohne Präfix liegen unter `erkundung/`.

| Abschnitt | Idee (Stichwort) | Klasse | Begründung | erster Schritt (bei V) |
|---|---|---|---|---|
| 1 | Globaler Rangverlust, quantitatives Korang-Lemma f(m, Defekt) | E | Gedacht als skalierender Hebel für die Steigung fünf. Dieses Ziel ist durch B-043 hinfällig (LANDKARTE §1), und die Steigung ist geparkt. Ein verwandtes Maß ist gescheitert: `versuche/V-N1-netzkorang.md`. | – |
| 1 | Verbot von Geradenträgern (G5), Verallgemeinerung auf A₁₀/A₁₁ | E | Ist in Q12 aufgegangen (höchstens drei schlechte Geraden bei A₁₀) und in Astra Runde 1 („A₁₀ bei L = 17 ohne Geradenlage-Fälle“, `char2-allgemein/codex-astra-a10-a11.md`). Offen ist nur die Gegenlesung von Q12, siehe Abschnitt 4. | – |
| 1 | Singularität als Strukturzwang (G3), höhere Blockdimension | E | Die Operatorsicht steckt in den A₁₀-Werkzeugen (Lemma A und E, gemeinsame Eigenvektoren von T und N, `char2-allgemein/opus-a10-g1.md` §4). Eine eigene Aufgabe ist daraus nicht übrig. | – |
| 1 | Brücke A₁₀/A₁₁ → A₉, δ_H ≥ 1 | E | Geklärt: Bei 2 ≠ 0 ist L = 18, die Brücke gibt dort kein δ_H ≥ 1 (`pruefung-chatgpt-a10-bruecke.md`). In Charakteristik 2 steht sie als Chart-Zeile „δ_H = 0 ⇒ Reduktion auf A₉“ in `char2-allgemein/chatgpt-a10-chart-landkarte.md`. A₉ ist über jedem Körper in Lean in der Erkundung (Paket O). | – |
| 1 | ChatGPTs Prioritätenliste | E | Überholt: A₉ ist in Lean in der Erkundung, ⟨n,2,m⟩ allgemein ist durch B-044 abgedeckt, die Steigung fünf ist hinfällig. | – |
| 1 | Vorsicht beim Übertragen (gemischte Relationen, Charakteristik ≠ 2) | E | Bestätigt durch die Brücken-Prüfung (L = 18 bei 2 ≠ 0). Ist eine Warnung, keine Aufgabe. | – |
| 2 | Kanonische Quartik κ(n), dim span κ ≤ 6 für A₁₀/A₁₁ | G | Hängt am Stand von A₁₀: Die laufende Kette bei L = 17 arbeitet mit Kubiken und Kubikrang (`opus-a10-g1.md`), nicht mit der Quartikzählung. Für A₁₀ gibt es eine eigene notwendige Quartik (`char2-allgemein/chatgpt-a-familie-9-11.md` §6.1). Wiederaufnahme, falls die Kubikroute an (G1*) endet. | – |
| 2 | Gale-/Cayley–Bacharach-Form, Betti-Zahlen des Blockmoduls | G | War für A₉ gedacht, und A₉ ist erledigt. Für A₁₀ fehlt eine Stelle, an der die Syzygien gebraucht werden. Hängt an einem konkreten Bedarf in der A₁₀-Kette. | – |
| 2 | Kodimensionsleiter (Rangschichten über zwei Körpern zählen) | G | Ist ein Messwerkzeug für überbestimmte Systeme. Derzeit läuft keine Stichprobenrechnung in Bündel A oder B+, an der es ansetzen könnte. Hängt an einem solchen Rechenlauf. Zu beachten ist die Sperre gegen allgemeine Suchen (LANDKARTE §10). | – |
| 2 | Methodische Warnung zu Endkörperstichproben | E | Gilt als Arbeitsregel weiter. Keine Aufgabe. | – |
| 2 | Diagnose: globale Abbildungen der Normalen nie benutzt | E | Ist seither benutzt worden: globale Quintik und Tangentensatz bei A₁₁ (`char2-allgemein/claude/chatgpt-a11-operatorstarrheit.md`), Kubikrang bei A₁₀. | – |
| 3 | Fasern rationaler Abbildungen (Bastianelli–Picoco, Chardin–Hassanzadeh–Simis, Busé–Chardin) | G | Hängt wie Gale/CB an einem konkreten Faserproblem in der A₁₀-Kette. Bisher gibt es keins. | – |
| 3 | Gruppen B und C als Momentenprobleme (Laurent–Mourrain, Kimsey–Trachana) | E | Bezog sich auf die Gruppen von A₉. A₉ ist in Lean in der Erkundung. | – |
| 3 | Loewner-Interpolation entlang von Büscheln | E | Ebenfalls für A₉ gedacht und durch A₉ überholt. Für A₁₀ ist kein Ansatzpunkt benannt. | – |
| 3 | Charakteristik-2-Geometrie (Nukleus-Ebene, Gale-Dualität, quadratische Hülle) | G | Die Nukleus-Sicht wurde in der A₁₁-Rang-zwei-Gegenlesung benutzt (`char2-allgemein/claude/fable-gegenlesung-a11-rang2.md`). A₁₁ ruht (LOG, Zeile 5835). Wiederaufnahme mit A₁₁. | – |
| 3 | Barrieren (Grenzrang/Flattening, endliche Geometrie, Alexander–Hirschowitz) | E | Ist als Wissen übernommen (LANDKARTE §1.1: grenzrangfeste Werkzeuge reichen nicht, 14/3). Keine Aufgabe. | – |
| 3 | Literaturstand: m = 9 kleinster offener Fall, 44 ≤ R ≤ 45 | E | Überholt durch R(⟨3,2,9⟩) = 45 über jedem Körper (Lean in der Erkundung, Paket O). | – |
| 3 | Tsyganov et al.: Lemma zu gemeinsamen invarianten Unterräumen als Vorbild für die Steigung fünf | E | Die Steigung fünf ist hinfällig. Die Quelle wird in der Literatur zu B-043 geführt (`stufe16/eintragstext-pappus.md`). | – |
| 4 | Q2: u ≥ ⌈2(m+1)/3⌉ als Kandidat für den Lean-Bauplan A₉ | E | Der Lean-Bau von A₉ ist abgeschlossen (Paket O, `steigung-150-31/lean/paket-a9-o/bericht-a9-o.md`). | – |
| 4 | Q7: Quotientenoperator L_U, Intertwiner | E | Ist als Werkzeug in GO verbaut und in der A₁₁-Rang-zwei-Arbeit benutzt (Fable-Gegenlesung: W_vert ∩ G = 0 braucht nur Q1, Q2). Keine eigene Aufgabe. | – |
| 4 | Q11: Mischrang-Quantisierung, A10-Q, \|supp k\| ≥ 3 | E | Für A₁₀ übernommen (Chart-Landkarte, Zeilen zu u = 8). \|supp k\| ≥ 3 steht in der gelesenen Kette (Gemini Teilschritt 1, gegengelesen durch Opus #1452). Der A11-Q-Teil ruht mit A₁₁. | – |
| 4 | Q12: Geradenträgerformel S_η | V | Ist Eingang von Satz 4 bei A₁₀ und laut `opus-a10-g1.md` §10 nicht gegengelesen. Dient Bündel A. | Gegenlesung Q12 und Q13 (GO), Opus, klein |
| 4 | Q14: Skalierungsziel dim D ≥ m/3 für 5m | E | Ist eine Zielgröße für die Steigung fünf, und dieses Ziel ist hinfällig (LANDKARTE §1). | – |
| 4 | Nächster Angriff A₁₁, L = 17, u = 8 (Q4 als 12×12-Test, Q9, A11-Q) | G | A₁₁ ruht (LOG, Zeile 5835). Zudem ist der Q4-Ansatz bei A₁₀ gescheitert (`versuche/V-A10-Q4-wurzelwerte.md`), was den Q4-Test für A₁₁ fraglich macht. Wiederaufnahme nach A₁₀. | – |
| 5 | Tangentensatz A11-3 als Hebel für A₁₀ bei L = 17 | V | Ist für A₁₁ gegengelesen (Neon: trägt) und in den A₁₀-Berichten nicht benutzt. Offen bleibt dort (G1*). Dient Bündel A. | Lesecheck, ob die Voraussetzung (reine Kubik κ aus linearer Ergänzungssyzygie) bei A₁₀, L = 17 vorliegt und an (G1*) ansetzt; Opus, klein |
| 5 | A₁₁ Rang zwei: Kopplung auf der Determinantenkurve, Testfall det ℓ irreduzibel (A11-7) | G | Der Testfall ist bearbeitet: Globale Operatorstarrheit IV (R2.2 bis R2.5) behandelt den irreduziblen Fall, Fable sagt „trägt“. Hauptlücke bleibt d_q = 8 im glatten Fall (`char2-allgemein/claude/pruefung-fable-gegenlesung-a11-rang2.md`). Der reduzible Typ hat eine Bruchstelle (`chatgpt-a11-rang2-reduzibel.md`). Hängt an der Wiederaufnahme von A₁₁. | – |
| 6 | Green 69, Dreiergeraden ⇒ kubische Kurve | N | Die drei Hürden des Begleitchats gelten weiter. Besonders gilt der Satz nur über ℝ, während B+ und Bündel A über jedem Körper gelten sollen. Wiederaufnahme nur auf Entscheidung von Justus. | – |
| 6 | Morse, Boolesche Komplexität über 𝔽₂ | N | Betrifft keinen Tensorrang (so schon in der Ideensammlung). | – |
| MMC #7 | Virtuelle Zeile für festgefahrene Pappus-Kopplungsblöcke | G | Betrifft die obere Seite (Strang 1.3), weder B+ noch Bündel A. Die Quelle ist vom Begleitchat nicht nachgesehen. Hängt an einer Wiederaufnahme der Konstruktionsseite, die frühestens nach dem Benchmark Obergrenzen kommt (`stand.yml`: `benchmark-obergrenzen`, vergeben). | – |
| MMC #7 | Unimodulare Fenster gegen Nenner in Pappus-Blöcken | G | Betrifft Körperabdeckung und Leaps-Format (Strang 9), nicht die Schranke. Das Meldepaket B-043 ist abschickfertig (#1479), Abschicken entscheidet Justus. Wird erst relevant, wenn bei der Meldung Nenner bemängelt werden. | – |
| MMC #7 | Keine Konkurrenz zu B-043 (MMC „solved“ = 80 bei ⟨2,3,16⟩) | E | Ist eine Feststellung, keine Aufgabe. | – |
| Gemini-App | Nicht-kommutativer Rang, shrunk subspaces für p ≥ 3 | V | Trifft den offenen Schwellenrand L5/L6 mit (0, 0, d, 0) und s = 0 (`format-npm/opus-plus-zwei-ueberall.md` §3). Dafür läuft kein Auftrag. Dient B+. | Enge Probe an ⟨7,3,7⟩: erzwingt (0, 0, d, 0) einen shrunk subspace, Widerspruch zur (SN)?; Fable, mittel |
| Gemini-App | SDP/Flag-Algebren gegen die LP-Decke (Strang 1.1) | G | Der Schnelltest vorab (ist das LP-Optimum ein Gemisch ganzzahlig realisierbarer Profile?) wäre klein. Strang 1.1 hat aber keinen Vorrang, und die LP-Methode gilt dort als ausgereizt (LANDKARTE §1.1). Hängt an der Wiederaufnahme der unteren Steigung. | – |
| Gemini-App | Matroide und Galois-Geometrie für eine Trennung über 𝔽₂ | N | Schon in der Ideensammlung verworfen: Darstellbarkeit sagt nur etwas über die eigene Konstruktionsklasse. | – |
| Gemini-App | Slice-Rank, Polynommethode, MRD-Codes | N | Schon verworfen: Der Slice-Rank ist voll. MRD betrifft Konstruktionen über endlichen Körpern, und dieser Bereich ist geparkt. | – |
| Obere p ≥ 3 | Pappus-artige Blöcke für p ≥ 3 oder n ≥ 4 unter den bekannten Obergrenzen | G | Ist laut Ideensammlung zurückgestellt bis nach Stufe 17. Hängt außerdem am Benchmark Obergrenzen (vergeben). Betrifft die obere Seite, nicht B+. | – |
| Obere p ≥ 3 | Gegenprobe ⟨4,2,m⟩ aus ⟨3,2,m⟩ plus Zeile | E | Schon beantwortet: etwa 7m − ⌊m/16⌋, schlechter als 6,4m. Keine Aufgabe. | – |
| Obere p ≥ 3 | Stand 17.12.: erst Benchmark, dann ggf. Fable | G | Ist dieselbe Idee wie oben. Hängt am Benchmark (`format-npm/auftrag-chatgpt-benchmark-obergrenzen.md`, vergeben). | – |

Zählung: E 19, V 3, G 12, N 4, O 0 (38 Punkte).

## Offen gelegt

- Gezielt geöffnet habe ich außer den Pflichtdateien: `pruefung-chatgpt-a10-bruecke.md` (Kopf), `char2-allgemein/pruefung-a-familie-9-11.md` (Treffer zu δ_H), `char2-allgemein/chatgpt-a10-chart-landkarte.md` (Zeilen 198, 240 bis 245), `char2-allgemein/opus-a10-g1.md` (Treffer zu κ, Kubik, offen), die beiden Neon-Gegenlesungen zu A₁₁, die Lesenotizen zu A₁₁ Rang zwei, `versuche/V-A10-A11-parameterbueschel.md`, `format-npm/opus-plus-zwei-ueberall.md` (Treffer zum Schwellenrand) und `erkundung/begleitchat-uebergabe.md` (Einträge vom 17.12.). Weitere Volltexte habe ich nicht gelesen.
- Die Einordnungen G3 → E, Q7 → E und „Diagnose“ → E stützen sich nur auf Stichworttreffer in den genannten Dateien, nicht auf eine Lesung. Wer eine dieser Ideen wieder aufgreifen will, sollte zuerst die Fundstelle selbst lesen.
- Was „(SN)“ in der shrunk-subspace-Probe genau bezeichnet, habe ich in den geöffneten Dateien nicht gefunden. Die Probe übernehme ich so, wie die Ideensammlung sie formuliert.
- Im Projektgedächtnis war nichts eingeblendet. Keine Fremdmodelle, keine Subagenten.
