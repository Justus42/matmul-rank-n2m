Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: A₁₀ mit neuen Werkzeugen, Defektträger, Moonshot ⟨4,2,10⟩ (ChatGPT, 15.12.2026)

Gelesen: `erkundung/char2-allgemein/chatgpt-a10-neue-werkzeuge.md`, `erkundung/char2-allgemein/chatgpt-a10-defekttraeger.md`, `erkundung/n2n/chatgpt-moonshot-4210.md` (alle Lesestand `82d2ea04…`). Die beiden Aufträge waren im Chat als Blöcke weitergegeben und liegen jetzt unter `erkundung/char2-allgemein/auftrag-chatgpt-a10-neue-werkzeuge.md` und `erkundung/n2n/auftrag-chatgpt-moonshot-4210.md`; der Bericht zum Defektträger ist eine Fortsetzung in derselben ChatGPT-Sitzung.

## 1. A₁₀ mit den neuen Werkzeugen

**übernommen (ChatGPT):** Kein Ausschluss. Übersetzung in die neue Sprache: σ = 1, s = 3, l = 9, h = 7, λ = υ = 0, p_* = 6, Rückkehr frei, innerer Rückkehrkern D₀ = 0 (schon aus der alten Normalform). Astras Dualisierung ist bei A₁₀ sogar mit Dualspalt null gesättigt, gibt aber nur die schon bekannte Punktblockzerlegung; (V) ist nicht verfügbar. Keiner der offenen Charts fällt.

**Einordnung:** Nützlich als Übersetzung zwischen Fables Kernbuchführung und der alten A₁₀-Normalform; die Brücke von ⟨4,2,10⟩ trägt bei ⟨3,2,10⟩ nicht, weil der rechte Raum (Dimension 10) nicht der Quadrikenraum in drei Variablen (Dimension 6) ist.

## 2. A₁₀, Defektträger (Fortsetzung)

**übernommen (ChatGPT):** Neuer Teilausschluss im Chart F (Haushalt U8, Nichtinzidenz): Jede nichtinzidente Ω-Stelle hat mindestens fünf Trägerpunkte, ohne Annahmen an Regularität, Reinheit, Sondergeraden oder Primitivität von κ. Fünfpunktträger erzwingen einen kollinearen Dreierdefekt, eine gemeinsame Eigenlinie von T und N und höchstens zwei solche Stellen (bei k_D ≠ 0). Ein Austauschlemma verschiebt den Dreierdefekt auf beliebige drei Punkte der Defektgeraden.

**Nicht nachgerechnet.** Der Kern ist die Kontraktion der symmetrischen Quadrate mit der Rohgeradennormalen in §3.1; die Rechnung dort ist kurz und sieht schlüssig aus. §§3.3–4 nicht gelesen. Gegenlesung nötig.

**Einordnung:** Erster neuer Ausschluss bei A₁₀ seit Tagen, aber ein Teil eines Charts; R(⟨3,2,10⟩) = 50 bleibt offen.

## 3. Moonshot ⟨4,2,10⟩

**übernommen (ChatGPT):** Kein Ausschluss, keine Zerlegung. Neue allgemeine Ungleichung für jede Zerlegung von ⟨4,2,m⟩ der Länge 6m + e, ohne Veronese-Annahme: Der Dualspalt Δ = dim H^∨ − dim D^∨ ist höchstens der Yang-Schlupf υ = 3e + l − h (DS), genauer υ = Δ + η₁ + η₂ (SB). Bei Schlupf null sind Produktsyzygien, gemeinsamer Kern und Rückkehr über dem Konstantenkörper definiert (ZS). Von 238 Profilen bei Länge 62 haben 139 Schlupf 0, 75 Schlupf 1, 24 Schlupf 2. Obergrenze laut Literatur: R(⟨4,2,10⟩) ≤ 64 bei 2 ≠ 0 (Lille, zwei 32er-Blöcke), 65 in Charakteristik 2.

**Nachgerechnet:** (KW) und (AK) Schritt für Schritt: Θ ist wohldefiniert, Θ ∘ H = 0 folgt aus der Kommutativität (die sechs Terme heben sich paarweise auf), dim P = m + l, dim 𝒦/P = m + e − l, also dim A𝒦 ≤ 5m + 4e − h und Δ ≤ 3e + l − h. Keine Lücke gesehen. Zählcode aus §5 ausgeführt: 238 Profile, Schlupf 0/1/2 mit 139/75/24. §4 (Zweitschnitt) nicht nachgerechnet.

**Einordnung:** (DS) ist kurz, allgemein und verbindet Astras Dualisierung mit Yangs Budget: Je weniger Schlupf im Budget, desto starrer die Struktur. Für Länge 62 ist das ein Werkzeug, noch kein Ausschluss. Nächster Schritt laut ChatGPT: die 139 gesättigten Profile gegen die vierte Brent-Gleichung.

## Aufträge

- `erkundung/n2n/auftrag-opus-gegenlesung-ds.md` (Gegenlesung von (KW), (DS), (ZS) durch Opus).
- `erkundung/char2-allgemein/auftrag-opus-gegenlesung-a10-defekttraeger.md` (Gegenlesung durch Opus).
- `erkundung/n2n/auftrag-chatgpt-4210-gesaettigt.md` (die 139 gesättigten Profile und die vierte Gleichung).

## Nachtrag 15.12.2026, 12:15 Uhr: die 139 gesättigten Profile (ChatGPT)

**übernommen (ChatGPT, `erkundung/n2n/chatgpt-4210-gesaettigt.md`, Lesestand `49c7ea5e…`):** Bei ⟨4,2,10⟩ gibt es über keinem Körper eine Zerlegung der Länge 62 mit Yang-Schlupf υ = 0; alle 139 gesättigten Profile fallen. Ansatz 1: Sättigung gibt D^∨ = H^∨ = A H^∨, daraus ist die Produktsyzygie konstant und wird von den Ausgabefaktoren der bewegten Zeilen aufgespannt (KON); Wurzelauswertung (ROOT), freie Rückkehr (FR, s ≤ 2), Sternkernvariation (SV) und die strikte Dimensionsschranke 30 − l < 3(ρ − δ) (STR) lassen nur (8, 12, 18, 0, 2). Ansatz 2: Für dieses Profil ist die gemeinsame quadratische Auswertung auf Sym² X ⊗ D injektiv (Q20, auch in Charakteristik 2), und ein vektorwertiges Polynomlemma (PL) widerspricht h = 18 in beiden Fällen a = 0, 1. Kein R ≥ 63: 99 Profile mit υ = 1 (75) und υ = 2 (24) bleiben offen.

**Nachgerechnet:** die Sättigung (dim A𝒦 ≤ 52 − l gegen dim D^∨ ≥ 10 + l); (KON) in beide Richtungen (an statischen Zeilen ist c_x = (u̇/u) q_x, also C_z ζ dort null; an bewegten Zeilen verschwinden alle Zeilen von MŴ, also M(O_t) = 0); dim 𝓛 = 30 − l; die Arithmetik in §2.4 (δ ≤ 1, δ = 1 unmöglich, dann (8, 12, 18, 0, 2)); den Zählcode (139 → 3 → 1). Nicht nachgerechnet: (ROOT), (SV), die Gleichheitsklassifikation in (STR), (Q20) in Charakteristik 2, §§3.2–3.5.

**Einordnung:** Der erste Ausschluss einer ganzen Profilgruppe bei Länge 6m + 2, also ein echter Schritt zu Yang + 2. Die Kette ist lang und neu; vor jeder Verwendung braucht sie eine Gegenlesung. Bemerkenswert: Der Beweis benutzt die zweite Familie wesentlich (konstante Syzygie aus den bewegten Zeilen), genau die Stelle, an der Fables Barriere für die erste Familie lag.

Aufträge: `erkundung/n2n/auftrag-opus-gegenlesung-4210-gesaettigt.md`, `erkundung/n2n/auftrag-chatgpt-4210-schlupf-eins.md`.

## Nachtrag 15.12.2026 mittags: Gegenlesung gesättigt, Schlupf eins

- **Gesättigte Profile:** Opus liest den Ausschluss mit „trägt“ (`n2n/opus-gegenlesung-4210-gesaettigt.md`, #1229). Sieben Präzisierungen, keine Reparatur. Der Schluss in §2.4 braucht die Liste der 139 Profile nicht. Er gilt für jede Zerlegung mit υ = 0. Opus' Kontrollrechnung (über F₂ erschöpfend, Zerlegung ⟨4,2,4⟩ mit 26) liefert dieselbe Zählung 139 → 3 → 1. Die beiden Prüfskripte nennt der Bericht, sie liegen nicht im Repo.
- **Schlupf eins** (`n2n/chatgpt-4210-schlupf-eins.md`, ChatGPT, Lesestand `75bf4720…`): η₁ = 1 und η₂ = 1 vollständig ausgeschlossen. Bei Δ = 1 fallen 71 von 73 Profilen über (PZ) und (FR-lokal). Offen bleiben (7, 11, 16, 0, 3) und (7, 12, 17, 0, 3). Vom Begleitchat nachgefahren: der Profilfilter (75 → 13 → 6 → 2, Ausgabe gleich) und die Arithmetik des Falls η₁ = 1. Die neuen Lemmata (FR-V), (CS), (VAR), (FR-lokal) und (BG) sind nicht nachgerechnet. Gegenlesung durch Opus und ChatGPT-Auftrag für die zwei Reste abgelegt.
- **Stand Länge 62:** von 238 Profilen mit D₀ = 0 sind noch 26 offen (2 mit Schlupf 1, 24 mit Schlupf 2), gezählt unter Annahme beider Ausschlüsse.

## Nachtrag 15.12.2026, 13:45 Uhr: Schlupf eins geschlossen

- **Gegenlesung Schlupf eins** (#1238, Opus): trägt an allen fünf Stellen, dazu η₁ = 1, η₂ = 1 und die bewegte Ausnahmegerade.
- **Die letzten zwei Profile** (`n2n/chatgpt-4210-rho7.md`, ChatGPT, Lesestand `6119200d…`): beide ausgeschlossen. Fall 2b über Lemma (RP) (konstanter rechter Träger) und (FR-proj). Fall 2a über die Trägerbilanz (EVAL), (B4dim), (EXT), (K-B), bis nur (q, l) = (6, 11) mit einem einzelnen bewegten rechten Pencil bleibt. Rang eins gibt einen konstanten Rückkehrkern, Rang zwei faktorisiert die gemischte Ausgabe auf dem Kern K_v (dim ≥ 6) über X/Z (dim 2). Vom Begleitchat nachgerechnet: alle Dimensionsschranken in §§3.1 bis 3.3 (b ≤ p + dim E₀ ≤ 4, die Schnittzählungen 5 > 4 und 4 > 2, G^c = S ⊗ E₀), (K6) und der Schluss in (FACT2). Nicht nachgerechnet: (RP), (DC), §3.4. Gegenlesung beauftragt.
- **Stand Länge 62:** Unter Annahme beider Berichte sind alle 214 Profile mit Schlupf ≤ 1 ausgeschlossen; offen sind 24 mit Schlupf 2 (Liste im Auftrag `n2n/auftrag-chatgpt-4210-schlupf-zwei.md`). Das ist noch kein R ≥ 63.

## Nachtrag 15.12.2026, 14:10 Uhr: Schlupf zwei

- **Gegenlesung der letzten zwei Profile mit Schlupf eins** (#1244, Opus): trägt, ohne Reparatur. Alle Profile mit Schlupf 0 und 1 sind damit von Opus gegengelesen ausgeschlossen.
- **Schlupf zwei** (`n2n/chatgpt-4210-schlupf-zwei.md`, ChatGPT, Lesestand `fe875779…`): Teilausschluss. Δ = 0 und Δ = 1 fallen ganz, weil ein konstanter Produktdualraum oder eine konstante Zweierscheibe bei diesen Profilen schon mit (FR-V)/(STR) bzw. (PZ) unvereinbar ist. Bei Δ = 2 ersetzt eine Scheibe mit kleiner konstanter Hülle die konstante Scheibe: (PZ+) mit Verlust höchstens 4ε, ε ≤ Δ − γ, gestützt auf eine Blockzerlegung von AD^∨ über den linearen Kneser-Satz (Mirandola–Zémor, Thm. 3.3, neuer externer Eingang). Ergebnis: Alle sieben Profile mit ρ = 3 und drei mit ρ = 4, l ≥ 9 fallen; 14 bleiben, alle mit Δ = 2, η₁ = η₂ = 0, meist γ = 0.
- **Vom Begleitchat:** Zahlenfilter aus §4 unverändert ausgeführt, Ausgabe zeichengleich (238; 139/75/24; 14 übrig, 10 ausgeschlossen). Die Arbeit von Mirandola–Zémor existiert (arXiv:1501.06419v2), den Wortlaut von Theorem 3.3 hat der Begleitchat nicht gelesen. (PZ+), (RH), (BLOCK) und (ENV) sind nicht nachgerechnet. Gegenlesung beauftragt.
- **Stand Länge 62:** von 238 Profilen 224 ausgeschlossen (210 gegengelesen), 14 offen. Kein R ≥ 63.

## Nachtrag 15.12.2026, 15 Uhr: von 14 auf sechs, Profilfilter

- **Gegenlesung Schlupf zwei** (#1251, Opus): trägt. Hinweis: Die Restliste hängt am 238er-Filter.
- **Filter** (#1256, Antigravity): Bedingung 2 (h ≤ min(3k, 4k − 10)) trägt über jedem Körper. Für Bedingung 1 (k ≥ 5) und Bedingung 3 bei s ≥ 3 fehlt im Lesebereich die Herkunft der Mehrkernschranke p_* ≥ 5. Sie steht vermutlich in der n4-Beweisfassung §§3.1–3.5 und als (P_s), (P5) in Lean; Nachauftrag an Antigravity.
- **14 → 6** (`n2n/chatgpt-4210-rest14.md`, ChatGPT, Lesestand `ebc281ef…`): acht Profile fallen über gekreuzte Scheiben, die Kreuzkernschranke (KT) l ≤ 3ρ − 4 und deren Gleichheitsfall, dazu der Zweig γ = 1 bei (5,9,13,1,3). Offen: (4,6,10,1,4), (4,7,11,1,4), (5,9,13,1,3), (5,10,14,1,3), (5,10,14,1,4), (6,12,16,1,2). Vom Begleitchat nachgerechnet: (KT) bei ρ = 4, 5 (l ≤ 8 bzw. 11) und die Fallzuordnung der Tabelle in §4. Nicht nachgerechnet: (PURE), (CROSS), (RATIO). Gegenlesung beauftragt.
- **Stand Länge 62:** von 238 Profilen 232 ausgeschlossen (224 gegengelesen), 6 offen, vorbehaltlich der Filterbedingungen 1 und 3.
- **Nachtrag 15.12., 15:20:** Filterbedingungen 1 und 3 tragen (#1260, Antigravity): Die Mehrkernschranke folgt aus (Gdim) und (P_s) der n4-Beweisfassung §§3.3–3.4 und als `n4_kernel_bound`, `n4_P5` in Lean, ohne Annahme an Länge, m oder Körper. Damit ist der 238er-Filter ganz gegengelesen, und der Vorbehalt entfällt.

## Nachtrag 15.12.2026, 15:30: Gegenlesung 14 → 6

`n2n/opus-gegenlesung-4210-rest14.md` (#1261, Opus): **trägt** an allen sechs Prüfpunkten, über jedem Körper. Es gibt neun Präzisierungen und keine Reparatur. Damit sind bei Länge 62 alle 232 Ausschlüsse von 238 Profilen gegengelesen, der Filter eingeschlossen; 6 Profile sind offen. Zusatz außerhalb des Auftrags: Die neuen Gründe hängen nur von (ρ, l, γ) ab und nicht vom Filter. Ohne Filter blieben 21 statt 42 Profile.

## Nachtrag 15.12.2026, 16 Uhr: die letzten sechs

`n2n/chatgpt-4210-rest6-kopplung.md` (ChatGPT, Lesestand `9933ab9`): **Alle sechs Restprofile fallen**, über jedem Körper und ohne Annahme über γ. Das neue Werkzeug ist eine Konduktorkette E₀ ⊇ E₁ ⊇ E₂ ⊇ … mit E_{i+1} = (E_i : A). Ihr Anfang ist exakt festgelegt: (DM) bestimmt den Dreiebenen-Konduktor aus beiden Sättigungen, dazu kommen die Zwei-Konduktor-Ungleichung nach Peng–Wu (PW\*) und E₀ = B + Fg mit dim 11. Danach erzwingen die Rückkehrabbildungen und das Wachstum dim AB′ ≥ 3 + dim B′ aus (SN) in jedem Schritt Gleichheit, (W2). Bei κ = 3ρ − h = 1 ist das sofort ein Widerspruch. Bei κ = 2 endet die Kette in einem Raum A²b ⊆ E_i, der nach dem linearen Kneser-Satz Dimension ≥ 7 haben muss, (K7). Das Einkernprofil (5,10,14,1,4) führt der Bericht auf denselben Fall zurück oder schließt es über einen Eigenvektor aus.

Vom Begleitchat nachgerechnet: h = l + 4 bei allen sechs (aus υ = 2); in (R3) fallen Unter- und Obergrenze für d₀ bei allen sechs zusammen; d_M = 20 + l − ρ − d₀ = 17 + ρ; die Herleitung von d_M aus den Quotienten AK/AP und AP/MP; (PW\*) als Rangsumme ≤ 2 dim J mit dim J = 22 − dim B_*, also d_M + z_M ≥ 26 + 3c_*, mit z_M ≤ 10 − ρ + 2c_* folgt c_* ≤ 1; die Tabelle in §2.6 (n = 12 − ρ, κ); der Ausschluss bei κ = 1 aus (R2) und (W2); die Kettenlängen 11, 8, 6, 4, 2 bei (4,6,10,1,4). Nicht nachgerechnet: (KL), (K7), §3.

Der Bericht hält die Filterbedingungen 1 und 3 und die Reduktion 14 → 6 für ungeprüft. Beides ist inzwischen gegengelesen (#1260, #1261); er kannte nur einen älteren Stand.

**Bedeutung:** Trägt der Bericht und hält die ganze Kette, dann gilt R(⟨4,2,10⟩) ≥ 63 über jedem Körper, also Yang + 2. Die bekannte Obergrenze ist 64 bei 2 ≠ 0. Zwei Aufträge an Opus laufen getrennt: eine Gegenlesung des Berichts und eine Prüfung der Kette mit ihren Schnittstellen und ungelesenen Gliedern. Laut Landkarte gelten (Vel) und Lemma 1 als ungelesen.

## Nachtrag 15.12.2026, 16:15: Gegenlesung der letzten sechs

`n2n/opus-gegenlesung-4210-rest6.md` (#1267, Opus): **trägt** an allen sieben Prüfpunkten, über jedem Körper und für jedes γ. Es gibt zehn Präzisierungen und keine Reparatur. Opus hat (PW\*) direkt hergeleitet, ohne Peng–Wu. (SN) wird nur für Paare aus A × B benutzt. §3.2 kommt ohne algebraischen Abschluss aus, weil q_{w₀} diagonal wirkt. Die Tabelle, (R3) und (DM) hat Opus nachgerechnet.

Damit sind alle 238 Profile bei Länge 62 gegengelesen ausgeschlossen. Offen sind die Kettenprüfung (Opus, mit (Vel) und Lemma 1) und eine unabhängige Lesung der drei Kernschritte durch ein Nicht-Claude-Modell (Astra).

## Nachtrag 15.12.2026, 16:30: Kettenprüfung

`n2n/opus-kette-4210-63.md` (#1269, Opus, Lesestand `b833d16`): **Die Kette schließt.** Wenn das Schlussglied trägt, folgt R_K(⟨4,2,10⟩) ≥ 63 über jedem Körper, und laut #1267 trägt es. Opus hat 22 Glieder aufgestellt, G1 (Lean, R ≥ 6m + 2) bis G22 (sechs Restprofile). Bei keinem passt eine Ausgabe nicht zum nächsten Eingang, und kein Fall bleibt unbehandelt: kürzere Längen, Nullterme, D₀ ≠ 0, Profile außerhalb des Filters, Schlupf über 2.

Die Landkarte hatte als ungelesene Glieder (Vel) und Lemma 1 genannt. Das war falsch: Beide stehen in `chatgpt-grad-zwei.md` und sind keine Glieder der Kette. Wirklich nur vom Autor gelesen waren die Filterglieder in `chatgpt-laenge-6m2-m10.md` §2, nämlich δ ≤ 3, (B+), die Bildgeradeninvarianz und die zweite Ungleichung von (C+). Davon braucht die Kette (B+) und die Bildgeradeninvarianz, ohne sie blieben 15 Fünftupel offen. Opus hat alle fünf gegengelesen; sie tragen, als lineare Algebra ohne Bedingung an die Charakteristik.

**Stand:** R(⟨4,2,10⟩) ≥ 63 gilt über jedem Körper und ist gegengelesen. Es gibt keine Prüfung nach Abschnitt 5 und kein Lean. Außerhalb von ChatGPT und Claude haben die Glieder ab Moonshot 4210 (G15–G22) keinen Leser; Astra liest die Kernschritte von G22.

## Nachtrag 15.12.2026, 16:45: Astra liest die Kernschritte

`n2n/codex-astra-gegenlesung-4210-rest6.md` (#1271, Astra 6.3 medium, Lesestand `17d8913`). Die Lesung war ohne Zugriff auf die Opus-Gegenlesung. Urteil: **(DM), (PW\*)/(E0)/(E1) und (K7) tragen**, auch in Charakteristik 2. Astra hat jeden Schritt selbst hergeleitet und nicht nur bestätigt: (DM) über eine exakte Folge, (PW\*) als Rangvergleich mit einer Zange 9 − ρ + 3c_* ≤ z_M ≤ 10 − ρ + 2c_*, die Kernidentifikation E₀/E₁ ≅ U′ ausdrücklich, und die Blockzerlegung in (K7) ohne ein generisches Trennelement. Damit hat das Schlussglied einen Leser außerhalb von ChatGPT und Claude. Bei G15–G21 fehlt ein solcher Leser noch.

## Nachtrag 15.12.2026, 17:40: Antigravity liest die Kette, Länge 63

**Kettenlesung** (#1278, #1279, Antigravity, Gemini 4 Neon hoch, Lesestand `127e4ea`, ohne Zugriff auf die Lesungen von Opus, Astra und Begleitchat): Alle neun Teile tragen, also G7, G8 und G15–G21, jeweils über jedem Körper und ohne Lücke. Die Lesungen sind knapp, je ein Urteil und vier bis fünf Präzisierungen. Diese Präzisierungen gehen aber auf die Einzelheiten ein: Charakteristik 2, die Unendlichkeit von F, Polstellen ohne algebraischen Abschluss. Mit G1 (Lean), G2–G6 und G9–G13 (früher Antigravity bzw. Neon), G14 (Skript) und G22 (Astra) hat damit jedes nötige Glied von R ≥ 63 einen Leser außerhalb von ChatGPT und Claude oder ist maschinell geprüft.

**Länge 63** (`n2n/chatgpt-4210-laenge63.md`, ChatGPT, nur Prosa): Grundfilter 1.133 Profile (Schlupf 0–5), nach den übertragbaren Werkzeugen 576. Die Konduktorkette überträgt sich exakt: Bei Länge 63 ist d_M = 15 + ρ, und die Peng–Wu-Bilanz verliert ebenfalls zwei. Das Kriterium K63 schließt 13 Fünftupel im reinen Dualdefektzweig aus. Offen sind der voll gesättigte Zweig (25 Profile, der alte Q20-Schluss trägt nicht mehr) und alles mit Δ ≥ 3, wo die Scheibenklassifikation fehlt. Vom Begleitchat neu laufen lassen: Das Zählprogramm ergibt dieselbe Ausgabe, auch die Reproduktion der 238 bei Länge 62. Die Herleitungen der übertragenen Bedingungen hat der Begleitchat nicht geprüft.

## Nachtrag 15.12.2026, 18:10: Länge 63, Filterprüfung und Schlupf 0

**Filterprüfung** (`n2n/opus-laenge63-filter.md`, #1283, Opus mit eigenen Programmen): Die unabhängige Neuzählung ergibt dieselben Zahlen, 238, 1.133, 576 Profile und 4.077 Zustände, und dieselben 13 Konduktorprofile. Die Rückwärtsprobe bei Länge 62 reproduziert die Zwischenstände der Kette exakt. Kein Test ist also schärfer als die Kette. Eine Korrektur: K63 streicht 75 Zustände, aber kein ganzes Profil; alle 13 bleiben im Rest. Die Schranke δ ≤ 5 ist für die 1.133 nötig, für die 576 nicht. Offen: 17 Profile fallen allein durch die Rechteckanalyse (KT) aus rest14, darunter solche mit δ = 3, 4. Bei Länge 62 lief diese Analyse nur für δ ≤ 2. Der Begleitchat hat `filter63.py` laufen lassen; die Ausgabe stimmt mit dem Bericht überein.

**Schlupf 0** (`n2n/chatgpt-4210-laenge63-schlupf0.md`, ChatGPT, nur Prosa): **25 → 15.** Das Werkzeug ist neu. Die Produktauswertung ist injektiv auf X ⊗ Y_N, wobei Y_N der Spann der vollen generischen Sternkerne ist (KNF). Daraus folgt (K9): Ist der Produktdualraum konstant und j > 0, dann ist ρ ≥ 9, unabhängig von der Länge. Es fallen die zehn Profile mit ρ = 8 und δ > 0. Der alte Q20/Koszulschluss scheitert, weil h = l + 9 zu viel Zusatzrang lässt; ChatGPT gibt dazu genaue Budgets an. Vom Begleitchat neu laufen lassen: gleiche Ausgabe.

**Einschätzung:** Länge 63 wird zur Kleinarbeit mit offenem Ausgang. Bei Schlupf 0 bleiben 15 Profile, insgesamt rund 566, und für Δ ≥ 3 fehlen die Werkzeuge. Der Strang ist pausiert. (K9) ist aber längenunabhängig und könnte anderswo nützen.
