Außerhalb der Stufen, ungeprüft, kein Status.

# Werkzeugregister: wo welches Werkzeug sonst noch trägt

Angelegt vom Begleitchat am 15.12.2026 auf Wunsch von Justus. Das Register sammelt, ob ein Werkzeug, das für ein Format entwickelt wurde, auch in einem anderen Format trägt: anderes n, Charakteristik 2, andere kleinste Dimension. Es ist ein Wegweiser zu den Berichten, keine eigene Quelle. Maßgeblich ist immer die genannte Datei.

## Regeln

- Der Begleitchat führt das Register bei jeder Ablage nach, in der ein Bericht eine Übertragung prüft. Andere Agenten ändern es nicht. Sie liefern ihre Befunde im eigenen Bericht, am besten schon als Tabellenzeile im Format unten.
- Jede Zeile nennt eine Quelle. Ohne Quelle gibt es keine Zeile.
- Ein negativer Befund („greift nicht“, „kein Ausschluss“) ist ebenso eine Zeile wie ein positiver. Er erspart den nächsten Versuch.
- Marken wie in der Landkarte: **nur Prosa**, **vom Begleitchat nachgerechnet**, **gegengelesen durch …**, **Lean in der Erkundung**, **geprüft**, dazu **offen** für eine noch nicht untersuchte Übertragung.
- Ein Werkzeug, das in einer Zeile „trägt“, ist damit nicht bewiesen. Die Zeile sagt nur, was der genannte Bericht behauptet.

## A. Innerhalb von ⟨n,2,m⟩

| Werkzeug | Herkunft | Übertragen auf | Befund | Marke | Quelle |
|---|---|---|---|---|---|
| Quadratische Relationen, Relationsrang, quadratische Rückkehr | ⟨3,2,m⟩ | ⟨4,2,5⟩, alte Restfälle | Fall 5‑6: Zweig dim D = 1 fällt; Fall 5‑7: greift nicht (Diagonalmodell über GF(17)) | nur Prosa | `erkundung/chatgpt-transfer-32m-auf-425.md` |
| Kette über den gemeinsamen Kern (Yang + 1) | ⟨n,2,m⟩, n ≥ 5 | ⟨4,2,m⟩ | greift nicht: l-Koeffizient bei n = 4 negativ; n = 4 brauchte eigene Kette | vom Begleitchat nachgerechnet | `erkundung/n2n/begleitchat-lesenotiz-allgemein.md` |
| Kernbuchführung, modellfreie Dualisierung | ⟨4,2,m⟩ | A₁₀ (⟨3,2,10⟩, Länge 49, 2 ≠ 0) | kein vollständiger Ausschluss; Buchführung im A₁₀-Profil exakt | nur Prosa | `erkundung/char2-allgemein/chatgpt-a10-neue-werkzeuge.md` |
| Defektträger | aus derselben Linie | A₁₀ | Teilausschluss in Chart F | gegengelesen durch Opus (#1225) | `erkundung/char2-allgemein/chatgpt-a10-defekttraeger.md`, `…/opus-gegenlesung-a10-defekttraeger.md` |
| Dualspalt (DS) Δ ≤ υ | ⟨4,2,10⟩, Länge 62 | ⟨4,2,m⟩, jede Länge 6m + e | trägt | gegengelesen durch Opus (#1226) | `erkundung/n2n/chatgpt-moonshot-4210.md`, `erkundung/n2n/opus-gegenlesung-ds.md` |
| Dualspalt (DS) | ⟨4,2,m⟩ | ⟨n,2,m⟩, n ≥ 5 | nicht untersucht | offen | — |
| (KON), (ROOT), (FR), (SV), (STR) | ⟨4,2,10⟩, Länge 62, Schlupf 0 | Schlupf 1 | tragen, sobald der Produktdualraum konstant ist; sonst nur auf konstanten linken Scheiben, ergänzt um (FR-V), (VAR), (PZ), (FR-lokal); 73 von 75 Profilen fallen | Schlupf 0 gegengelesen durch Opus (#1229); Schlupf 1 nur Prosa | `erkundung/n2n/chatgpt-4210-gesaettigt.md`, `erkundung/n2n/opus-gegenlesung-4210-gesaettigt.md`, `erkundung/n2n/chatgpt-4210-schlupf-eins.md` §4 |
| (PZ) auf konstanter Hülle: (PZ+), (RH), Blockzerlegung (BLOCK) über den linearen Kneser-Satz | ⟨4,2,10⟩, Schlupf 1 | Schlupf 2 | Verlust höchstens 4ε in (PZ); Δ ≤ 1 und γ = 2 fallen ganz; 10 von 24 Profilen fallen, 14 bleiben mit Δ = 2 | nur Prosa; Zahlenfilter vom Begleitchat nachgefahren; Kneser-Satz übernommen (Mirandola–Zémor, arXiv:1501.06419, Thm. 3.3) | `erkundung/n2n/chatgpt-4210-schlupf-zwei.md` |
| (PZ+), (RH) mit Striktheit, (BLOCK), Scheibenwahl (Lemma 2: ε ≤ Δ − γ) | ⟨4,2,10⟩, Schlupf 2 | ⟨4,2,m⟩ für jedes m, ohne D₀ = 0 | trägt in m-Form; mit Schlupf υ ≤ 2 ab m = 15 folgt 2m ≤ 32 − 5δ + υ, also R ≥ 6m + 3 für m ≥ 16; m = 11–15 offen | gegengelesen durch Opus (#1295) | `erkundung/n2n/chatgpt-familie-4m-einheitlich.md` |
| Mehrkernschranke auf dem inneren Kern: d₀ ≥ 2 ⟹ d₀ + 5 ≤ s, zusammen mit (HK) s − d₀ ≤ 3k − h | ⟨4,2,m⟩, Beweisfassung §§3.4–3.5 | ⟨4,2,m⟩, m = 11–15, ohne D₀ = 0 | m = 15: letztes Profil fällt; Restlisten m = 11–14: 24, 13, 4, 2 | gegengelesen durch Opus (#1301); Zählung vom Begleitchat, von Opus nachprogrammiert | `erkundung/n2n/chatgpt-4215-letztes-profil.md`, `erkundung/n2n/begleitchat-hk-teilraum/` |
| Konduktorkette (DM), (PW\*), (KR)/(KQ), W2, K7 aus Rest 6 | ⟨4,2,10⟩, Schlupf 2 | ⟨4,2,13⟩, ⟨4,2,14⟩ | trägt in m-Form, eine Stufe tiefer bis E₄; Profile mit δ = 1, j = 2 fallen | nur Prosa | `erkundung/n2n/chatgpt-4213-rest.md`, `erkundung/n2n/chatgpt-4214-rest.md` |
| Determinantieller Mehrschnitt (DG), äußerer quadratischer Preis (Q-out) | neu, ⟨n,p,m⟩ | ⟨n,p,m⟩, p groß | gibt (n + p)m + n in einer Teilfamilie; bei p = 3 und n = p = 4 kein Ausschluss | nur Prosa; Arithmetik vom Begleitchat nachgerechnet | `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md` |
| Höherer Abschluss (AS), (R_k) | ⟨4,2,m⟩, Charakteristik 0 oder groß | jeder Körper | Frobenius-Abstieg schließt die Charakteristiklücke; daraus bedingter Aufpreis (K1) | gegengelesen durch Opus (#1232) | `erkundung/fable-grundfragen.md` §3.3; `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §4.1 |
| Zweitschnitt (ZS) als Bewegungsmaß (ZW) | ⟨4,2,10⟩, stabile Dualfälle | ⟨4,2,m⟩ ohne Stabilitätsannahme | 2m ≤ 67e + 72·b_mov | gegengelesen durch Opus (#1232) | `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §2, `erkundung/n2n/opus-gegenlesung-steigung-n4.md` |
| Zweitschnitt-Bewegung (ZW) | ⟨4,2,m⟩ | ⟨n,2,m⟩, n ≥ 5 | dieselbe Route, bedingt, Formel (23) | nur Prosa | `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §2.3 |
| Produkt- und Spektralschranke über 𝔽_q | ⟨n,2,m⟩, n ≥ 5 | ⟨4,2,m⟩ | Steigung über 6 über festem 𝔽_q, keine körperunabhängige Konstante | gegengelesen durch Opus (n ≥ 5); n = 4 vom Begleitchat nicht eigens geprüft | `erkundung/n2n/chatgpt-produktvariante.md`; Moonshot Steigung §5 |

**Nachtrag 16.12.2026 (Begleitchat): Werkzeuge aus den Paketen und Restrunden für ⟨4,2,8⟩ und ⟨4,2,9⟩.**

| Werkzeug | Herkunft | Übertragen auf | Befund | Marke | Quelle |
|---|---|---|---|---|---|
| Wurzel-Starrheit (WS1–WS3): dim T + 3(m − ρ) ≤ m, also 4ρ ≥ 3m + δ + [j > 0] | ⟨4,2,9⟩, A9-1 §3 | ⟨4,2,m⟩, jedes m | trägt bei konstantem R_z (Δ = 0); Zahlentest | gegengelesen durch Opus (#1317, #1318) | `erkundung/n2n/chatgpt-4m-paket-a9-1.md`, `erkundung/n2n/chatgpt-4m-paket-a8-1.md` §3.2 |
| Quadratische Injektivität Q20/Q10 ohne Sättigung, WEDGE in Charakteristik 2 | ⟨4,2,10⟩ gesättigt, A9-1 §4.1 | ⟨4,2,m⟩, konstantes R_z | 10s ≤ m + l | gegengelesen durch Opus (#1317, #1318) | `erkundung/n2n/chatgpt-4m-paket-a9-1.md`, `erkundung/n2n/chatgpt-4m-paket-a8-1.md` §4 |
| Kommutationsdimension dim 𝒞 = 3m + h (CDIM), Kern ohne zerlegbaren Bivektor (Klein-Quadrik) | A9-1 §4.2 | ⟨4,2,m⟩, auch bewegtes R_z | trägt; Randfall m + l = 20 verlangt h ≥ 18; Klein-Quadrik ist n = 4-spezifisch | gegengelesen durch Opus (#1317) | `erkundung/n2n/chatgpt-4m-paket-a9-1.md` §4.2, `erkundung/n2n/opus-gegenlesung-4m-m9.md` §2 |
| Zeilenzählung (SC), (ROW): n_S ≥ 2(m + l), Überschuss = λ | ⟨4,2,8⟩, A8-1 §6 | ⟨4,2,m⟩, Δ = 0 | nur notwendige Zahlen, kein Ausschluss allein | gegengelesen durch Opus (#1318) | `erkundung/n2n/chatgpt-4m-paket-a8-1.md` §6 |
| Konstante Hülle (HH, HH9), Gleichheitsfall (GL), kein konstanter Zweikern (KZ) | A8-2 §5.1, Opus-Rest m = 9 | ⟨4,2,8⟩, ⟨4,2,9⟩ | trägt; Hülle mit Rang ρ⁺ und Zuwachs e | gegengelesen durch Opus (#1318), Antigravity Neon (#1340) | `erkundung/n2n/chatgpt-4m-paket-a8-2.md` §5.1, `erkundung/n2n/opus-rest-4m-m9.md` §§2–4 |
| Quadratische Injektivität auf konstanter Scheibe (QZ) unter (AZ) | A8-2 §5.2 | ⟨4,2,8⟩ | trägt; Zweierscheibe gibt q ≥ 6 | gegengelesen durch Opus (#1318) | `erkundung/n2n/chatgpt-4m-paket-a8-2.md` §5.2 |
| Ankertransport (TR) bei j = 0, Q20-hull | A9-2 §§5.2–5.3 | ⟨4,2,8⟩ (Antigravity Lemma 2), ⟨4,2,9⟩ | trägt | gegengelesen durch Opus (#1317, #1333) | `erkundung/n2n/chatgpt-4m-paket-a9-2.md`, `erkundung/n2n/antigravity-rest-4m-m8.md` §1 |
| Teilkern-Träger (SPEC-t): dim(R_z ∩ W ⊗ K) ≥ l − ρ für jede Ebene W; Gleichheitsfall W ⊗ K ⊆ R_z | Antigravity, ⟨4,2,8⟩ | ⟨4,2,m⟩, jedes m | trägt | von Opus nachgerechnet (#1324), Antigravity Neon (#1329), gegengelesen durch Opus (#1333) | `erkundung/n2n/antigravity-rest-4m-m8.md` §1 |
| Scheibenlemma (SJ) t ≤ 2q − m; Folgerung (PR) 2 dim J ≤ l − ρ | Opus, Runde 2 | ⟨4,2,m⟩, Gleichheitsfall l − ρ = 2t | trägt | Antigravity Neon (#1329, #1340), Hydrogen (#1332) | `erkundung/n2n/opus-rest-4m-runde2.md` §3 |
| Eigenwerttechnik: vertauschbare Sterne, Faser an gemeinsamen Eigenwerten, Wurzelzählung (WZ) | Antigravity, ⟨4,2,8⟩ konstant | ⟨4,2,m⟩, Δ = 0, s = 1, l − ρ = 2t | trägt bei konstantem R; auf der Hülle nicht übertragbar (`versuche/V-R4M-runde3-eigenwert.md`) | gegengelesen durch Opus (#1328, #1333), Antigravity Neon (#1340) | `erkundung/n2n/antigravity-rest-4m-m8-konstant.md` §2, `erkundung/n2n/opus-rest-4m-runde3.md` §2 |
| Bewegte Zusatzzeile: jede Zeile ist mod R^c konstantes Vielfaches, dim ker E ≤ 2; Zähllemma g ≤ d bzw. 2d; generische Faser vom Grad ≤ 1 | Astra, ⟨4,2,8⟩, ⟨4,2,9⟩ | ⟨4,2,8⟩, ⟨4,2,9⟩ | trägt mit Reparatur (Zähllemma bei Kerndimension 1) | gegengelesen durch Opus (#1336), Antigravity Neon (#1337) | `erkundung/n2n/codex-astra-rest-4m.md` §§2, 4, 5 |
| alle Werkzeuge dieses Blocks | ⟨4,2,8⟩, ⟨4,2,9⟩ | ⟨4,2,6⟩, ⟨4,2,7⟩ | Zahlentests: 58 bzw. 42 Zustände fallen; Tabelle wörtlich/angepasst/nicht je Werkzeug | nur Prosa, Programm | `erkundung/n2n/opus-vorsortierung-4m-m6-m7.md` §2 |
| alle Werkzeuge dieses Blocks | ⟨4,2,m⟩ | ⟨n,2,m⟩ mit n ≠ 4, besonders ⟨5,2,5⟩ (Länge 38) und A₁₀ | untersucht, siehe Nachtrag 12 Uhr | erledigt | `erkundung/n2n/auftrag-opus-werkzeuge-n2m-allgemein.md` |

**Nachtrag 16.12.2026, 12 Uhr (Begleitchat): m = 6, 7 und allgemeines n.**

| Werkzeug | Herkunft | Übertragen auf | Befund | Marke | Quelle |
|---|---|---|---|---|---|
| Kegelschnittschluss bei zwei Kerndimensionen; Projektion entlang eines linearen Faserbilds ohne Rückkehrkern; e ≤ l − q − 2 am Ausnahmeblock (γ = 1, dim S = 2) | Astra, ⟨4,2,6⟩, ⟨4,2,7⟩ Paket A | ⟨4,2,6⟩, ⟨4,2,7⟩ | 16/27 bzw. 8/11 Zustände fallen; die allgemeine Schranke e ≤ 1 bei γ = 1, dim S = 2 aus der Vorsortierung ist unbegründet | nur Prosa | `erkundung/n2n/codex-astra-4m-m6-m7-paket-a.md` §§3–5 |
| Verschärfte Wurzelzählung bei einer Kerndimension (Auswertung am Annullator des Dreiraums); Hyperebene mit bewegter Faser | Astra, Paket B | ⟨4,2,6⟩, ⟨4,2,7⟩ | je 24/29 Zustände fallen | nur Prosa | `erkundung/n2n/codex-astra-4m-m6-m7-paket-b.md` §§3, 5 |
| Sättigungsmuster (Kette/K7, KL, SL, Bildebene) mit angepasstem Kettenende und n = 4, s = 0 | A8, A9 | ⟨4,2,6⟩, ⟨4,2,7⟩ (SAT2) | alle 34 Zustände fallen | nur Prosa | `erkundung/n2n/opus-4m-m6-m7-sat2.md` |
| alle Werkzeuge des Nachtrags vom 16.12. | ⟨4,2,m⟩ | ⟨n,2,m⟩, n = 3 und n = 5 (Form für allgemeines n) | Tabelle W/A/– je Werkzeug; Klein-Quadrik nur n = 4; SPEC-t bei n = 3 leer | nur Prosa, Programm | `erkundung/n2n/opus-werkzeuge-n2m-allgemein.md` §1 |
| SPEC-t mit Gleichheit und Faserschluss (ZF) | Opus, neu | ⟨5,2,5⟩, Länge 38 | Zahlentests streichen nichts (s = 0 überall); ZF schließt 80/Δ0, 81/Δ0; 10 Zustände Klasse (b), 12 bzw. 15 Klasse (c) | nur Prosa, nicht gegengelesen | `erkundung/n2n/opus-werkzeuge-n2m-allgemein.md` §3 |
| alle Werkzeuge des Nachtrags vom 16.12. | ⟨4,2,m⟩ | A₁₀ (⟨3,2,10⟩, Länge 49) | Übersetzung in die Normalform trägt (l = 9, s = 3, h = 7, ρ = 7 übrig); kein Ausschluss, nur bekannte Zahlen | nur Prosa, Programm | `erkundung/n2n/opus-werkzeuge-n2m-allgemein.md` §4 |

**Nachtrag 16.12.2026, 16:45 (Begleitchat): Fables Methodenradar und die letzten Zustände bei ⟨5,2,5⟩.** Alle Zeilen sind nur Prosa und noch nicht gegengelesen.

| Werkzeug | Herkunft | Übertragen auf | Befund | Marke | Quelle |
|---|---|---|---|---|---|
| Kettenlemma K∞: dim AʲB′ ≥ 3j + dim B′ (dim E₀/B = 1) | Fable, Kneser blockweise unter SN | ⟨4,2,m⟩, Kurzketten | fasst W, K7 und das K7-Ende zusammen; die offenen Ketten [7,4,2], [8,5,3], [8,4,2] erfüllen es mit Gleichheit oder Abstand eins | nur Prosa | `erkundung/radar/fable-schur-stabilitaet.md` §7.1 |
| Macaulay am Kettenende (MAC-K): m + l ≤ h₂^⟨2⟩ + 4(m + 1 − h₂) | Fable, Hilbertfunktion der Punktmenge von A | ⟨4,2,6⟩, ⟨4,2,7⟩ | widerspricht [7,4,2] und [8,4,2]; l ≤ 3m − 13, also nur m ≤ 7 | nur Prosa, Zahlen vom Begleitchat nachgerechnet | ebd. §6.1 |
| Vosper für W (VOS-W): W scharf auf einem Zweiraum ⟹ A|_S = Pol≤3(τ)/p | Fable, Vosper (Mirandola–Zémor), direkter Beweis | ⟨4,2,7⟩ | widerspricht [8,5,3]; allgemein l ≤ 3m − 9k + 1 | nur Prosa | ebd. §6.2 |
| W⁺, V-B4, (SYM) | Fable, Rechtecklemma als Vosper plus B4-Ableitung | lange Ketten bei κ = 2 | Einordnung; berührt die offenen Kurzketten nicht | nur Prosa | ebd. §§7.3–7.4 |
| Dualseite (BLOCK, K-DG) gegen Stabilitätssätze | Fable | m = 6, 7 bei Δ ≥ 3; Stapleton p = 3; Steigung > 6 | greift nicht: ohne SN kein MDS; Freiman reicht bei dim A = 4 nur bis p_* ≤ 4 | nur Prosa | ebd. §5 |
| Polynomwachstum (Lemma A), Tangentialraum-Lemmata B1/B2, Koszul-Alternative (A)/(B′) | Antigravity (Neon), ⟨5,2,5⟩ | ⟨5,2,5⟩, Länge 38, Zustände 75 und 82/κ2 | schließt beide aus, jeder Körper | nur Prosa | `erkundung/n2n/antigravity-rest-525.md` §§1–3 |
| Kommutierende Büschel, Rang-1-Kurve vom Grad ≤ 5, Fläche minimalen Grades durch R^c | Antigravity (Neon), ⟨5,2,5⟩ | ⟨5,2,5⟩, Länge 38, Zustand 71 | schließt 71 aus, jeder Körper | nur Prosa | ebd. §4 |

**Nachtrag 16.12.2026, 17:35:** Opus hat K∞, MAC-K und VOS-W gegengelesen (#1379), alle drei tragen. Bei m = 6 und m = 7 sind danach 62 bzw. 25 Zustände offen. Ebenfalls gegengelesen (#1381) sind Lemma A, B1, B2 und C sowie der Schluss über die Fläche minimalen Grades bei ⟨5,2,5⟩: 75 und 82/κ2 tragen, 71 trägt mit Reparatur. Lemma B1 braucht keine Separabilität. Die Marken der Zeilen im Nachtrag von 16:45 gelten damit als „gegengelesen durch Opus“.

## B. Andere kleinste Dimension (⟨n,3,m⟩ und darüber)

Das Format ⟨n,p,m⟩ hat denselben Rang für jede Vertauschung von n, p und m. „Innere Dimension 3“ heißt also: Die kleinste der drei Dimensionen ist 3, das kleinste neue Format ist ⟨3,3,m⟩.

Erste Fassung aus Fables Erkundung (#1234), Zeilen unverändert übernommen, Quelle als Dateipfad ergänzt. „nur Prosa“ heißt dort: von Fable hergeleitet, nicht gegengelesen. Gegenlesung der Punkte 3 bis 6 aus Fable §8 ist beauftragt. Literatur: Zenodo 24732045 (Stapleton) beansprucht 6m + 1 und (n+l)m + n − 2 über jedem Körper; von σ_R oder (H) ist in der Zusammenfassung des Eintrags nichts zu sehen (`erkundung/begleitchat-lesenotiz-innere-dimension-drei.md`). Zum Vergleich: Einschätzung der Gemini-App, `erkundung/gemini-app-uebertragbarkeit.md` (ungeprüft).

| Werkzeug | Herkunft | Gegenstück bei kleinster Dimension 3 | Bruchstelle | Marke | Quelle |
|---|---|---|---|---|---|
| Generischer Schnitt, (SN) | ⟨n,2,m⟩ | Punktschnitt an p ∈ P², U = T ⊗ Y mit dim U = 2m, dim Q = m + e bei r = (n+3)m + e; (SN) wörtlich | keine; zwei Ableitungen ∂₁, ∂₂ statt einer | nur Prosa; Gleichungen an 38 Schnitten gerechnet | `erkundung/fable-innere-dimension-drei.md` §2.1, §2.2 |
| Sternabbildungen F_x, ρ, l, h, δ; Yangs Lemma 11, 13, 14 | ⟨n,2,m⟩ | wörtlich mit U statt Y; ρ ≥ n − 1, wenn 2m ≥ n − 1 | keine (lineare Algebra) | nur Prosa; Formel (4) übernommen | `erkundung/fable-innere-dimension-drei.md` §2.2, §2.6 |
| Yangs Gleichung (1) | ⟨n,2,m⟩ | (n−1)e = h + m − σ_R + υ, υ ≥ 0 | σ_R ist bei k = 2 gleich m + l, bei k = 3 nur durch 0 ≤ σ_R ≤ m + l/2 gebunden | nur Prosa; an 38 Schnitten gerechnet; gegengelesen durch Opus (#1237) | `erkundung/fable-innere-dimension-drei.md` §2.3 |
| Dualspalt: (N), Koszul-Budgets, Δ ≤ υ | ⟨4,2,m⟩ | wörtlich mit σ_R an der Stelle von m + l; (N) folgt ohne Ableitung aus drei Gleichungen | wie die Zeile darüber | nur Prosa; an 38 Schnitten gerechnet; gegengelesen durch Opus (#1237) | `erkundung/fable-innere-dimension-drei.md` §2.3 |
| Gemeinsamer Kern D, Rückkehr E, Kette D_j, Yangs Lemma 12 | ⟨3,2,m⟩, ⟨n,2,m⟩ | wörtlich in U; bei n = 3: h = 2m − s und dim D₁ ≥ s − (2h − l) | keine | nur Prosa; gegengelesen durch Opus (#1237) | `erkundung/fable-innere-dimension-drei.md` §2.2 |
| Kernbuchführung s = 3σ + λ + υ | ⟨3,2,m⟩ | s + ϑ = 2σ + υ mit σ = 7m − r, ϑ = σ_R − m | ϑ liegt zwischen −m und l/2 und ist sonst frei; ein Kern ist ohne Zusatz erst unter e = 3m/5 erzwungen | nur Prosa; an 12 Schnitten gerechnet | `erkundung/fable-innere-dimension-drei.md` §2.4 |
| Höherer Abschluss (AS), (R_k), (QS) | ⟨4,2,m⟩ | wörtlich: 0 ≠ η ∈ D_j ⟹ C(n+j, n−1) ≤ 2m | braucht beide Ableitungsrichtungen; Charakteristik 0 oder groß; Frobenius-Abstieg nicht übertragen | nur Prosa | `erkundung/fable-innere-dimension-drei.md` §2.2 |
| Kette über den gemeinsamen Kern (Yang + 1) | ⟨n,2,m⟩ | n = 3: e = 0 fällt, also 6m + 1; n ≥ 4: (n+3)m + n − 2 schon aus Stern und Gleichung (1) | mehr als eine Konstante habe ich aus der Kette nicht gezogen | nur Prosa; dieselben Zahlen im Titel von Zenodo 24732045 (nicht geprüft) | `erkundung/fable-innere-dimension-drei.md` §2.5, §2.6 |
| Schiefaugmentierung, mehrzeilig (Shitov, Yang; Stapleton) | ⟨n,2,m⟩ | ⟨3,3,m⟩: 6m + 1; ⟨n,l,m⟩, n ≥ 4, l ≥ 3: (n+l)m + n − 2, jeder Körper; Lemma 12 für n = 3 über Lemma 8 charakteristikfrei | bei l = 2 nur Yang (Ganzzahligkeit braucht l − 1 ≥ 2); Steigung über 6 bräuchte 2·rk H − rk L ≥ c·m | übernommen (Zenodo 24732045, laut Papier in Lean); vom Begleitchat gelesen, Schlussidentitäten nachgerechnet, nicht gebaut | `erkundung/literatur/begleitchat-pruefung-stapleton-24732045.md` |
| Schwellen kernfrei, freie Rückkehr, kettenfrei | ⟨3,2,m⟩ | freie Rückkehr verlangt 3s ≤ 2m; daraus r ≥ 19m/3, mit (H) r ≥ 20m/3 | bedingt; (H) offen, Freiheit der Rückkehr nicht erzwungen | nur Prosa | `erkundung/fable-innere-dimension-drei.md` §2.5 |
| Ungleichung (H): (n−1)e ≥ h | neu, hier | in 31 Schnitten mit n ≥ 3 erfüllt, dreimal mit Gleichheit | für n ≥ 3 weder hergeleitet noch verletzt; ChatGPT: kein Beweis, kein Gegenmodell; zwei kleine Auswertungsmodelle bei m = 3 nicht komplettierbar | offen; Strang beendet (15.12.) | `erkundung/fable-innere-dimension-drei.md` §5, §6, `erkundung/chatgpt-dimension-drei-h.md` |
| Zeilenraumbarriere (Z): t ≤ 1 ⟹ σ_R ≥ m + 2; bei t = 0 ist s gerade | neu (ChatGPT) | ⟨3,3,m⟩: (H) gilt bei l ≤ 3, also für m ≤ 2; e ≥ 1 charakteristikfrei ohne (AS) | erster offener Ort m = 3, r = 19 | nur Prosa; kleine Rechnung vom Begleitchat nachgefahren | `erkundung/chatgpt-dimension-drei-h.md` §2 |
| Zweikernaussagen (I1), (P7) | ⟨4,2,m⟩ | nicht übertragen; Paarsummen in den Beispielen stets 2n | — | offen | `erkundung/fable-innere-dimension-drei.md` §6 |
| Zweikernbarriere mit gewichteter Quadrikeninjektivität; Dualinklusion für alle inneren Richtungen (5); Segre-Restbudget (7) | ⟨4,2,m⟩, ⟨4,2,10⟩ | ⟨n,p,m⟩, n ≥ 4, p ≥ 3: s ≥ 2 ⟹ k ≥ 2n − 3; daraus mit (5) und (7) R ≥ (n+p)m + n − 1 | — | nur Prosa; Arithmetik vom Begleitchat nachgerechnet | `erkundung/format-npm/chatgpt-stapleton-plus-eins.md` |
| Quadratische Relationen, Relationsrang, quadratische Rückkehr | ⟨3,2,m⟩ | nicht untersucht | — | offen | — |
| Zweitschnitt (ZS), Zweitschnitt-Bewegung (ZW) | ⟨4,2,m⟩ | erste Familie lebt auf der Fahnenvarietät {(p, v) : pv = 0}; es gibt zwei Arten zweiter Schnitte | zwei Punktschnitte teilen genau b(v₀ ⊗ Y); nicht ausgearbeitet | offen | `erkundung/fable-innere-dimension-drei.md` §4 |
| Einschränkung auf Geraden, Substitution | allgemein | R(⟨n,3,m⟩) ≥ R(⟨n,2,m⟩) + m bei gleichem Überschuss e | reine Einschränkung hat Überschuss e + m, die Ungleichungen aus ⟨n,2,m⟩ werden leer; Substitution gibt bei n = 3 nur 5,853m | nur Prosa | `erkundung/fable-innere-dimension-drei.md` §3 |
| Büschel-Lesart (ein Parameter, Kronecker-Form) | ⟨n,2,m⟩ | Netz in zwei Parametern; jede Gerade in T gibt ein Büschel zurück | für Netze kenne ich keine Normalform dieser Art | nur Prosa | `erkundung/fable-innere-dimension-drei.md` §4 |
| Polynommodell, lokales Auswertungsmodell | ⟨4,2,m⟩ | nicht untersucht | — | offen | — |
| Produkt- und Spektralschranke über 𝔽_q | ⟨n,2,m⟩ | Satz F: R_{𝔽_q}(⟨3,3,m⟩) ≥ (6 + 3/(8L_q − 11))m, über 𝔽₂ Steigung 2097/349 | L_q = q + 1 + (q³−1)(q³−q)/(q−1) Richtungen statt q² + q | gegengelesen durch Opus (#1257: trägt); Arithmetik vom Begleitchat nachgerechnet | `erkundung/chatgpt-dimension-drei-gesamtbericht.md` III.3 |
| Frobenius-Abstieg, Defektträger | ⟨4,2,m⟩, A₁₀ | nicht untersucht | — | offen | — |
| Pappus-Verfahren | ⟨3,2,m⟩ | in der Lage ⟨2,3,m⟩ sind sie Punktschnitte mit e = −σ, λ = υ = 0 und dim D₁ = 2σ; für n ≥ 3 ist kein Gegenstück bekannt | „Pappus-artig“ lässt sich als (n−1)e < h fassen; kein gerechnetes Verfahren mit n ≥ 3 hat das | nur Prosa; an drei Verfahren gerechnet | `erkundung/fable-innere-dimension-drei.md` §5 |
| Graph-Buchführung m = 7V − E, gemeinsame Umleitungen | ⟨3,2,m⟩ | nicht untersucht | die Katalogsteigung 20/3 stammt aus einem einzigen Verfahren, ⟨3,3,6⟩ Länge 40 | offen | `erkundung/fable-innere-dimension-drei.md` §5 |

## C. Prüfsteine (Modelle, an denen Werkzeuge scheitern sollen)

| Modell | erfüllt | verletzt | Quelle |
|---|---|---|---|
| Polynommodell | erste Familie, Büschelbedingungen; bei Grad 1 echte Zerlegung ⟨4,2,4⟩ mit 26 | bei Grad 2 keine echte Zerlegung (Astra) | `erkundung/fable-grundfragen.md` §3.6, `erkundung/n2n/chatgpt-zweite-familie.md`, `erkundung/n2n/opus-polynommodell-abgleich.md` |
| Lokales Auswertungsmodell mit DS | erste Familie mit höherem Abschluss, beide gemischten Gleichungen an einem Schnitt, (N), (DS), (SB), Koszul-Budgets; e = O(m^(2/3)) | vierte Brent-Gleichung | `erkundung/n2n/chatgpt-moonshot-steigung-n4.md` §4.3 |
