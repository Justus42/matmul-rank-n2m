Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Nachbau des Sondergeraden-Modells und A₁₀-Landkarte (14.12.2026)

## Nachbau durch Claude Code (PR #1112)

Bericht `erkundung/char2-allgemein/claude/a10-zwei-sondergeraden-modell-bericht.md`, Programme daneben. Auftrag aus dem Begleitchat; die Sitzung las vor dem eigenen Lauf nur §2 und §5.2 von `chatgpt-a10-zwei-sondergeraden-global.md`.

übernommen (Claude Code, ungeprüft).

- Unter der eigenen Lesart von §5.2: 25 Profile erfüllen (B), je drei Fälle (keine, doppelte 3-Menge, doppelte 2-Menge). Nichtleer nach dem Dreierklassenfilter sind genau die vier Profile aus §6; kein Muster hat ein zulässiges Matching.
- Auf die Halbnormierung von §6 umgezählt ergeben sich genau 6, 10, 12, 180. Die Profilmenge stimmt maschinell mit Anhang B überein.
- Brute-Force-Kontrolle auf kleinen Profilen: 30 von 30 Vergleichen gleich. Ein erster Kontrolllauf mit (9,7,3) brach an der Zeitgrenze ab und zählt nicht.
- Ohne Klassenschranke sind 51 der 75 Fälle nichtleer; die Schranke M−6 trägt den Ausschluss.

hergeleitet (Prosa). Zwei unabhängige Programme in verschiedenen Sprachen kommen auf dieselben Zahlen bis in die Halbnormierung, auch in den Profilen mit H = 7 und 8, die die Brute-Force-Kontrolle nicht abdeckt. Das ist ein starker Beleg für die Rechnung im Modell. Unabhängig ist der Nachbau nur im Code: Ob das Modell aus §5.2 aus der Geometrie in §2 folgt (D1–D3, §4, §5.1), ist damit nicht geprüft.

## Landkarte (ChatGPT)

`erkundung/char2-allgemein/chatgpt-a10-chart-landkarte.md`, Lesestand `050952b`; „NEU“ dort ist `chatgpt-a10-zwei-sondergeraden-global.md`.

übernommen (ChatGPT, ungeprüft). Disjunkter Entscheidungsbaum für A₁₀ mit Ausschlussregister. Bei 2 ≠ 0 im Erkundungssinn gegengelesen: der reguläre Dreipunktbereich ohne Sondergerade in beiden Haushalten (R3-0). Eine einfache Sondergerade: Prosa (E), nur (9,0). Zwei: NEU. Neu vorgeschlagen: eine konditionale Brücke von (9,0) auf (8,1) ohne neuen Rechnerlauf (§5) und die Ausdehnung auf beliebig viele einfache Sondergeraden (§5.1). Offen: mehrfach belegte Sondergeraden, K₀ ≠ 0 mit Sondergeraden, größere oder unreine Träger, singuläre Punkte, Nichtinzidenz, ganz Charakteristik 2.

hergeleitet (Prosa). Die Landkarte ist als Arbeitsgrundlage brauchbar, weil sie Annahmen je Zweig ausdrücklich führt und Lokalmodelle, Zahlenprofile und Ausschlüsse trennt. Ihre Zuordnungen sind aus Repo-Texten rekonstruiert, nicht einzeln nachgeprüft.

## Nächster Schritt

offen. Prosa-Gegenlesung durch ein Nicht-Claude-Modell (der Nachbau war Claude): zuerst NEU §3 (D1–D3), dann §4 (aktive Doppelpaarung) und die Herleitung des Modells in §5.1–5.2, danach die Brücke in Landkarte §5. Erst wenn das trägt, R3 mit allen einfachen Sondergeraden in beiden Haushalten als eine Aussage formulieren (Landkarte §7, P0).

## Nachtrag 16.12.2026, 22:15: Astra, Runde 1 (#1418)

**Codex, GPT 6.3 Astra, high** (`codex-astra-a10-a11.md`, **nur Prosa, nicht gegengelesen**).

Behauptet ist:
- **B₁₀ fällt in Charakteristik 2.** Drei Koszul-Fehler erzwingen zwei unabhängige Relationen, die Polynomdarstellung erlaubt nur eine.
- **A₁₀:** Reine Träger haben genau drei Punkte. Bei L = 17 fällt die ganze Geradenlage. Bei L = 18 fällt ein Teil.
- **B₁₁** ist eingeengt auf u = 1, k = 8, dim HP₂ = 12.

**Offen:**
- A₁₀ bei L = 18 (Ausnahmen, echte Nichtinzidenz);
- A₁₀ bei L = 17 mit echter Nichtinzidenz;
- A₁₁, E₁₁, C₁₁ und der Rest von B₁₁.

Ein Zwischenschluss über Parameterbüschel ist widerlegt (`versuche/V-A10-A11-parameterbueschel.md`).

**Astras Schätzung:** drei bis fünf weitere Runden für m = 10 und mindestens drei weitere für m = 11, ohne Gegenlesung und Lean.

**Einschätzung Begleitchat:** Das ist mehr als „ein paar Runden“. Runde 2 auf A₁₀ ist vergeben (`auftrag-codex-astra-a10-runde2.md`). Gegengelesen wird gebündelt, wenn m = 10 steht oder aufgegeben ist.

## Nachtrag 17.12.2026, 0:00: Nebenanalysen von Sol und Gemini zu m = 10, 11, 12

**Quellen, beide nur Prosa und nicht gegengelesen:**
- `chatgpt-m10-12-quotientenangriff.md` (GPT 6.2 Sol über ChatGPT, Lesestand `97b002c`);
- `gemini-m10-12-nebenanalyse.md` (Gemini-App, zwei Antworten).

**Nachgerechnet durch den Begleitchat:**
- **Sol, Lemma 1 und (Q9):** Bei r = 5m − 1 sind die Zeilen unabhängig, denn die Untergrenze 5m − 1 ist geprüft (B-043). Deshalb gilt dim B = r − 3m = 2m − 1. Aus d_G ≥ 2j folgt R(9) ≤ 5m − 1 − 5j = 44. Die Tabelle zu (K) stimmt arithmetisch, zum Beispiel bei B₁₁: 40 ≤ 24 + 12 + δ, also δ ≥ 4.
- **Gemini, Teil 1:** Die Tabelle ⌈(24m + 8)/5⌉ stimmt. Die Werte sind 40, 45, 50, 55 und 60 für m = 8 bis 12, sowie 64, 69, 74 und 79 für m = 13 bis 16. Bei m = 7 schlägt die Schranke fehl, denn 36 > 35. Gemini zeigt außerdem: Eine reine Steigungsschranke kann R(11) = 55 und R(12) = 60 nicht liefern, weil L_K ≤ 54/11 gilt (B-043).

**Einschätzung:**
- **Kein Abschluss.** Sol hält sich an die Abbruchregel und behauptet keinen Widerspruch.
- **Nutzen 1, Sol:** Bei A₁₀ mit L = 18 kann kein einspaltiger Quotient unter 45 führen. Damit ist ein ganzer Weg verbaut, und Astras Runde 2 sollte ihn nicht versuchen.
- **Nutzen 2, Sol:** Erzwungene Kopplungsbudgets für B₁₁, C₁₁ und die m = 12-Typen, teils nur aus geprüften Werten (R(8) = 40). Ein oberes Mischrang-Lemma würde mehrere Profile zugleich treffen. Das wäre genau Dots Kriterium für weiteres Budget.
- **Nutzen 3, Gemini und Sol:** das „Röntgenbild“ der echten Pappus-Verfahren, 64 bei m = 13 und 79 bei m = 16, nämlich:
  - In welchem Profil leben sie?
  - Wie groß ist d_G über alle Linien G? Gilt d_G ≥ 2 für eine Linie, ergibt sich sofort ein Verfahren mit 59 Produkten bei m = 12, weil 64 − 3 − 2 = 59.
  
  Das ist eine Rechnung, kein Beweis, und billig. Ihr Ergebnis entscheidet mit, ob es sich lohnt, R(12) = 60 zu jagen.
- **Gemini, Teil 2:** Die Kollisionen dort sind Prosa auf vielen ungeprüften Eingängen, darunter Astra #1418. Erst nach einer Gegenlesung von Astras Runde 1 als Hinweis verwenden.

**Folge:** Für den zweiten Eintrag wird ein Rechenauftrag „Röntgenbild Pappus-64“ (Claude Code) vorgeschlagen, nach dem Start von Stufe 17. Astra Runde 2 bleibt abgelegt; der Auftrag wird beim Start um den Hinweis auf Sol §4.1 ergänzt.

## Nachtrag 17.12.2026, 0:30: Folgeangriff B₁₁ (Sol) und Gemini Teil 3

**Sol, `chatgpt-b11-mischrang-folgeangriff.md`** (nur Prosa, nicht gegengelesen, auf Astra #1418 aufbauend). Den Schluss δ ≤ 3 hat Sol nicht bewiesen, und die Abbruchregel ist eingehalten. Ein lineares Gegenmodell zeigt, dass das bloße Rangargument nicht reicht.

Neu sind notwendige Bedingungen im B₁₁-Rest:
- f, v liegen in HP₂;
- Q₂ ist eine konstante Konik, C₂ bewegt sich;
- es gilt |supp v| ≥ 12.

Dazu kommt ein Kanal-Lemma (β_H ≤ 3 dim D′ + dim D″) für B₁₁, C₁₁, F₁₂ und J₁₂. Für B₁₁ heißt der offene Test dim D_Ω ≤ 1. Ein einzelner Ω-Ergänzungskanal würde den Zweig schließen.

**Gemini, Teil 3, nachgerechnet:**
- 5R ≥ 24m + 8 gibt nur bei m ≡ 2 (mod 5) eine echt höhere Ganzzahl als B-040: 24m + 7 ≡ 0 (mod 5) ⇔ m ≡ 2.
- 34R ≥ 165m (B-043) überholt (24m + 7)/5 ab m = 27, denn 9m > 238.
- Zusätzlich schärfere Breiten sind also m = 10, 11, 12, 17 und 22.

**Eigener Befund:** Bei **m = 17** ergäbe +8 genau 84. Über jedem Körper gilt heute 83 ≤ R(17) ≤ 84 (unten Yang + 1, oben B-043). m = 17 ist also ebenfalls eine Lücke von eins und gehört in die Geschichte vom Knick. Bei m = 22 bliebe 108 ≤ R ≤ 109.

Geminis Profilaussagen (4m ≤ 9x und so weiter) sind nicht nachgerechnet.

**Folge:** Die drei Zusatzmessungen aus Teil 3 hängt der Begleitchat als optionales Ziel 5 an den Röntgen-Auftrag:
- Profil;
- Rangverteilung (rk α, rk β, rk γ);
- dim JP_k.

Das wirkt nur, wenn der Lauf noch nicht begonnen hat.

## Nachtrag 17.12.2026, 6:15: Röntgenbild (#1433) und m = 17 (#1434)

**Röntgenbild der Pappus-Verfahren** (Claude Code, Opus 5.5, `opus-roentgen-pappus.md`; exakte Rechnung, nur Prosa für die Deutung):
- **Lemma 1 aus Sols Quotientenangriff** stimmt für die Kodierung der Daten. Konstruktiv geprüft: 763 projizierte Verfahren wurden ausgebaut, jedes besteht die Brent-Prüfung mit genau r − 3 − d_G Produkten. Eine synthetische Probe mit d_G = 3 wurde ebenfalls erkannt.
- **Kein Abstieg:** Bei allen Pappus-Verfahren (m = 13 bis 16, GF(3), GF(4), GF(2)) hat keine Linie d_G ≥ 2. Ebenen und dreidimensionale G wurden über Filter (F) vollständig abgedeckt; dabei stützt sich die Rechnung auf Sols (P2). Es gibt kein Verfahren mit 59 Produkten für m = 12 aus diesem Weg, und auch die bekannten Werte 64, 69 und 74 entstehen nicht durch Projektion. Abgelegt in `versuche/V-QA1-pappus-quotientenabstieg.md`.
- **Röntgenbild des 64er-Verfahrens:** **A-Profil mit L = 18** (g = 0, n_H = 3, k = 9, h* = 5, s = 0); dim J·P_k = 13, 25, 39, 39.
  - **Folge:** Die A-Familie ist bei m = 13 realisierbar. Ein m-unabhängiger Ausschluss der A-Familie ist damit unmöglich. Jedes Argument für A₁₀ bis A₁₂ muss also von m abhängen, etwa über j = m − 9 ≤ 3.
  - Das bestätigt Geminis Hinweis „Röntgenbild vor dem Beweisangriff“ und verhindert einen falschen Ansatz.

**Profile bei m = 17 mit x = 7** (Claude Code, Opus 5.5, `opus-m17-defekt.md`, nur Prosa, Eingänge ungeprüft):
- Geminis Aussage stimmt, sogar allgemeiner: **Kein Profil mit d = 0** übersteht die Bilanz 3n ≤ m, denn n ≥ 6 > 17/3.
- Von 119 Profilen bleiben drei: M17a (5,0,1,0,0,7,2), M17b (4,0,1,0,1,7,3) und M17c (4,1,1,0,0,8,4).
- M17b fällt bei 2 ≠ 0. In Charakteristik 2 bleibt dort genau der Zweig w = 1, B = 3, R = 0. Er entspricht dem offenen C16-Zweig §4.5.
- **Hinweis des Begleitchats:** `chatgpt-c16-char2-abschluss.md` behauptet den Abschluss genau dieser C16-Zweige bei B = 3 (Prosa, 06.12.). Opus hat die Datei nicht gelesen, weil sie nicht im Auftrag stand. Möglicherweise fällt M17b damit ganz.
- Opus schätzt für M17a und M17c vier bis sechs Runden, außer ein Kanal-Lemma schließt sie zusammen mit B₁₁ und C₁₁.
- Bei m = 22 fällt bei 2 ≠ 0 alles. In Charakteristik 2 bleiben drei Profile.

## Nachtrag 17.12.2026, 8:00: M17b in Charakteristik 2 (ChatGPT), Hinweise von Dot

**ChatGPT, `chatgpt-affine-plus8-m17b.md`** (nur Prosa, bedingt, nicht gegengelesen). Behauptet ist: Der offene M17b-Zweig aus #1434 fällt auch in Charakteristik 2. Das gilt unter den Rahmenlemmata, die Opus übernommen hat, und unter R43 (C3)–(C6).
- **Weg:** C16 §2 wird übertragen. Neu prüft ChatGPT die Änderung h* = 0 → h* = 1 über die feinere Schranke q_Y ≤ ℓ₀ und behandelt beide ν-Zweige gemeinsam.
- **Nachgerechnet:** Die Hilfstupel stammen aus Opus' Skript `profile_m17.py`, mit 72 Tupeln und u + ν = 2. Der Schritt „A + B₀X² hat in Charakteristik 2 höchstens eine Nullstelle“ stimmt, denn A + B₀X² ist ein Quadrat über dem perfekten Abschluss.
- **Folge, falls es trägt:** Bei m = 17 bleiben M17a und M17c offen. Für beide gibt ChatGPT die nötigen Kanal-Budgets an.

**Hinweise von Dot (Konkurrenzlektüre, 17.12.):**
- **⟨4,2,5⟩ über F₂:** Tomars Wechselwirkungsmatrix (arXiv:2610.11823v3 §4.2) am vorhandenen 32er-Kandidaten testen. Bei Rangsumme 40 und Rang 40 der aufgespaltenen Matrix müssen alle Wechselwirkungen verschwinden. Das ist der nächste Test, falls der Strang wieder aufgenommen wird; er bleibt geparkt.
- **Pappus-Konstruktion:** Die Nullsummen-Einbettung von Solomonik und Bläser (arXiv:2610.26563v2 §5.3) als Idee für eine spätere Konstruktionsrunde. Die Testfrage: Spart eine zusätzliche gemeinsame Richtung bei zwei Pappus-Blöcken mehr Korrekturprodukte ein, als sie kostet? Vorgemerkt.

**Justus** arbeitet parallel in der Gemini-App an m = 10 bis 12.

## Nachtrag 17.12.2026, 9:30: Gemini-App, Kanal-Obstruktion und B₁₁-Rest

**Quelle:** `gemini-kanal-obstruktion-b11.md` (Gemini-App, Justus; nur Prosa, nicht gegengelesen). Lesestand `8cf7d60`.

**Hauptbefund, negativ und wichtig:** Das Kanal-Lemma aus Sols Folgeangriff stimmt als Implikation, aber man kann es nicht ausnutzen, um ein Profil auszuschließen. Der Koszul-Raum Θ(Δ(H³)) erzwingt 3(dim G′ − dim D′) + 2(dim G″ − dim D″) ≤ d + h*. Bei d + h* ≤ 2 heißt das D′ = G′ in allen offenen Profilen mit positivem Defekt (B₁₁-Rest, C₁₁, E₁₁, F₁₂, G₁₂, J₁₂, M17a, M17c). **Die Hoffnung „ein einziger Kanal schließt den Zweig“ ist damit tot.** Dafür gibt es eine unbedingte Schranke 2β_H ≥ 3 dim G′ + 2 dim G″ − (d + h*).
- Stichprobe nachgerechnet: B₁₁ ergibt β ≥ 4 (wie Sol), M17c bei k = 11 ergibt β ≥ 10.

**B₁₁-Rest:** Viel Struktur (C₂ irreduzibel, B = ∂_z E, Q_rel konstant, Drei-Wurzel-Satz), aber kein Abschluss. Gemini gibt ein explizites Gegenmodell an, das alle bisher benutzten Bedingungen erfüllt. Es ist kein Brent-Verfahren.

**Behauptete neue Teilausschlüsse,** charakteristikfrei, über eine freie Modul-Syzygienschranke:
- E₁₁: k_H ∈ {10, 11} bei dim 𝓛 ≤ 1 und einige B-Fälle;
- C₁₁: der Zweig dim(S ∩ 𝓛) ≤ 2;
- J₁₂: der Zweig dim(S ∩ 𝓛) ≤ 2.

**Einschätzung:** Der wertvollste Teil ist das Negativergebnis. Es spart einen ganzen Strang Folgearbeit (Sol und ChatGPT hatten genau diesen Weg vorgeschlagen). Die Teilausschlüsse kommen in die gebündelte Gegenlesung von m = 10–12 und 17, wenn Astras Runde 1 gegengelesen wird.

## Nachtrag 17.12.2026, 10:15: A₁₀ bei L = 17, Gemini-App, Teilschritt 1

**Quelle:** `gemini-a10-frobenius-teil1.md` (Gemini-App, Justus; nur Prosa, nicht gegengelesen). Das Chatfenster lädt nicht mehr; Dot setzt die Arbeit fort.

**Behauptet** (A₁₀, Charakteristik 2, L = 17, echte Nichtinzidenz, ohne A₉ in Lean):
- **j = 1 erzwingt,** dass alle 11 Ω-Stellen H-aktiv sind (h_ω ≠ 0). Außerdem bildet die Projektion ρ den Raum 𝒱 genau auf V_Frob ab (dim 17).
- **Satz 1.1:** Eine Zerlegung von V_Frob mit ≥ 10 verschiedenen Rohgeraden, alle mit vollem Inzidenzraum, gibt es nicht. Der Beweis ist eine Fallunterscheidung nach der Zahl e der Ausnahmegeraden, mit Zählung über Punkte und Geraden.
- **Korollar 1.2:** ρ(k) ≠ 0, und der Frobenius-Träger hat mindestens 3 Punkte; bei genau 3 sind sie kollinear.

**Stichprobe nachgerechnet:** der letzte Fall von Satz 1.1 (a₂ = 8, a₁ = 1). Neun Dreiecke und eine Kante können die 28 Kanten von K₈ nicht zerlegen: Die sechs Knoten außerhalb der Kante hätten nur geraden Grad, brauchen aber 7. Das stimmt.

**Folge:** Das ist ein Schritt im letzten offenen Zweig von m = 10 in Charakteristik 2. Er passt zu Astras §7 (Geradenlage dort tot). Geplant waren Teilschritt 2 (Träger mit 3 bis 5 Punkten) und Teilschritt 3 (globale Verträglichkeit).

## Nachtrag 17.12.2026, 11:00: A₁₀ bei L = 17, Dot, Dreipunktdefekt und Wurzeltest

**Quelle:** `chatgpt-a10-frobenius-dreipunkt-wurzeltest.md` (ChatGPT, Dot; von Justus hochgeladen; nur Prosa und eine kleine Rechnung über F₄, nicht gegengelesen). Setzt Geminis Teilschritt 1 fort, im Fall von genau 3 Frobenius-Punkten.

**Behauptet:**
- **§2, Schnittzwang:** Bei drei kollinearen Punkten auf einer Geraden E hinterlässt jede nichtinzidente Rohgerade L_ω einen Beitrag außerhalb von L_ω, ein Nichtnullvielfaches von Q²⊗h_E mit Q = E ∩ L_ω. Wenn Q selbst keinen transversalen Beitrag liefert, braucht der Ausgleich auf L_ω mindestens fünf weitere transversale Beiträge (Unabhängigkeit der binären Quartikmonome).
- **§3, ein gemeinsames Defektpolynom:** Zusätzliche Annahme: Der volle Träger besteht aus genau diesen drei Punkten, und E ≠ L₀. Dann gilt Tk = τk und Nk = ηk. Der Fehlbetrag ist an jeder Stelle proportional zu f = s² + τst + ηt², mit denselben Skalaren für alle Stellen.
  - Kleine Rohgerade (genau drei aktive Punkte) mit eindimensionalem Schnittblock: τ = 0 ist ausgeschlossen (doppelte Wurzel in Charakteristik 2).
  - Bei τ ≠ 0 sitzen die Außenpunkte an allen solchen Stellen auf denselben zwei binären Parameterwerten.
- **§4, Zählprobe unter starken Zusatzannahmen:** Das Budget 19 = dim V ≥ 3 + b + 2p ist scharf: vier Schnittpunkte, sechs Außenpunkte, elf Kanten.
  - Gegenbeispiel über F₄: Dieses Budget allein widerspricht sich nicht.

**Nachgerechnet** (Skript `begleitchat-f4-kubikrang-dreipunkt.py`, exakt über F₄):
- Die sechs Punkte haben 15 Sekanten in fünf Richtungen, jede Richtung ein perfektes Matching.
- Die elf gewählten Normalen sind verschiedene Sekanten in vier Richtungen (2, 3, 3, 3).
- Die 11×10-Matrix der Kubikmonome hat Rang 10.

  Auch die Arithmetik in §4 stimmt: C(5,2) = 10 < 11 ≤ C(6,2), und 3 + 4 + 12 = 19.

**Einschätzung:**
- **Kein Ausschluss, keine neue Schranke; Dot sagt das selbst.** Der Wert liegt in zwei Dingen. Erstens ein klares Negativergebnis: Geraden zählen allein reicht nicht, das zeigt das F₄-Beispiel. Zweitens eine starre Struktur für den nächsten Schritt: ein Polynom mit globalen Skalaren und, bei τ ≠ 0, feste Wurzelwerte.
- **Am wackligsten:** der Schluss auf „Raum der Dimension ≤ 1“ in §3, aus dem Tk = τk folgt, und die Gleichsetzung der beiden linearen Auslesungen in §3 (Lagrange-Koeffizient und transversaler Koeffizient). Beides gehört in die gebündelte Gegenlesung von A₁₀.
- **Nicht abgedeckt:**
  - Zusatzpunkte auf L₀ und der Fall E = L₀;
  - Rohgeraden mit mehr als drei aktiven Punkten;
  - Träger mit 4 oder 5 Punkten.
- **Das F₄-Beispiel ist zulässig als Gegenprobe zum Gerüst:** eine Konfiguration über F₄ liegt auch im algebraisch abgeschlossenen Rahmen. Mit Brent hat es nichts zu tun.

**Nächster Schritt (Dots Vorschlag):** die festen Wurzelwerte in die Θ-/Quotientenbedingung Q4 einsetzen und einen gemeinsamen Rangverlust suchen.

**Nachtrag 11:00 (Gegenlesung vergeben):** Gegenlesung beider Schritte an Opus in Claude Code, Auftrag `auftrag-opus-gegenlesung-a10-frobenius.md`.

## Nachtrag 17.12.2026, 11:30: Gegenlesung des Frobenius-Zweigs (Opus, Pull Request 1452)

**Quelle:** `opus-gegenlesung-a10-frobenius.md` (Claude Code, Opus; Lesestand `2d79e3c`). Gegenlesung, kein Status.

**Urteil:** Kein Fehler kippt einen der sieben Punkte, die Abbruchregel greift nicht. Fünf Punkte tragen ohne Einschränkung: Punkt 1 (Gemini §1.2) und die Punkte 4 bis 7 (Dot §§2–4, unter Dots Zusatzannahmen). Zwei tragen mit Lücke:
- **Punkt 2 (Satz 1.1):** Die Lücke liegt in der Darstellung. In Geminis Datei sind die abgesetzten Formeln leer, darunter die Voraussetzung des Satzes. Opus rekonstruiert sie, und dann ist die Fallunterscheidung nach e vollständig. Opus hat die Zählmaxima nachgerechnet und die K₈-Parität bestätigt.
- **Punkt 3 (Korollar 1.2):** Die Lücke liegt in der Lesart. Bewiesen ist „ρ(k) ≠ 0“ blockweise (es gibt ein P mit h_P ≠ 0). Dot braucht nur diese Lesart. Ob auch ρ(k) ≠ 0 als Element von V_Frob gilt, bleibt offen.

**Neu durch die Gegenlesung:**
- Die Voraussetzung E ≠ L₀ in Dot §3 ist nötig. Für E = L₀ hat der Raum Dimension 2 bis 3 (Rechnung B4).
- Unter den übrigen Annahmen von §4 folgt Dots Annahme „Blockdimension ≥ 2“ von selbst aus Q13 und S_η = 0.

**Weiter offen:**
- Dots Voraussetzungen in §§3–4 (voller Dreipunktträger, E ≠ L₀, kleine Rohgeraden und weitere);
- Träger mit 4 oder 5 Punkten;
- die Eingänge (D_op = Fk, S_η = 0, Kubikrang 10), die nicht gegengelesen sind.

**Folge:** Die Kette Gemini → Dot gilt als gegengelesen, in der blockweisen Lesart. Der nächste Schritt ist Dots Vorschlag: die Wurzelwerte in Q4 einsetzen. Die Formeln in Geminis Datei sollte ein späterer Auftrag nachtragen, Opus' §2 hat sie.

## Nachtrag 17.12.2026, 13:15: Dreipunktzweig, Satz 1 und Abbruch bei I₁ (Opus, Pull Request 1461)

**Quelle:** `opus-a10-dreipunkt-q4.md` (Claude Code, Opus, als Autor; Lesestand `a0df1fb`). Nur Prosa und Rechnungen, nicht gegengelesen.

**Behauptet:**
- **Lemma D:** Ein Defekt mit vollem Dreipunktträger auf E ≠ L₀ existiert genau dann, wenn E selbst die binäre Relation erfüllt (D(n_E) = 0). Dann ist er bis auf einen Skalar eindeutig, und der Außenbeitrag jeder nichtinzidenten Stelle ist ein Vielfaches des „virtuellen Pfads“ von E am Schnittpunkt. Das schärft Rechnung B4 der Gegenlesung.
- **Wurzelwerte:** R_ω = σ₁a_ω + b_ω und S_ω = σ₂a_ω + b_ω in jedem Rahmen.
- **Eigenmarken-Lemma:** Ein Blockanteil vom Rang eins ist gemeinsamer Eigenvektor von T und N; seine Marke ist das Wurzelpaar der Blockquadrik.
- **Satz 1:** Dots §4-Lage (alle elf Stellen nichtinzident, klein, Rohgeraden paarweise verschieden) ist ganz unmöglich. Den Fall τ = 0 schließt Dot aus, den Fall τ ≠ 0 jetzt Opus. Das Argument läuft über die Marken an den Außenpunkten: Höchstens 9 Kanten sind mit einer Seitenzuordnung verträglich, nötig wären 11. Es kommt nicht aus Q4.
- **Q4-Ansatz gescheitert, strukturell:** Q4 sieht nur Ω-Daten, und dort ist die Wurzelbedingung leer. Abgelegt als `versuche/V-A10-Q4-wurzelwerte.md`.
- **Abbruch bei I₁** („im Teilfall ist jede der elf Stellen nichtinzident“): Das lässt sich nicht ableiten. Ein lokales Gegenmodell über GF(2⁸) mit einer inzidenten Stelle neben einer Teilfallstelle erfüllt alle benutzten Bedingungen, aber keine volle Y-Zerlegung. Es ist kein Brent-Verfahren.
- Schritte 2 und 3 sind nicht begonnen. Die Übertragung auf A₁₁ steht in einem Absatz (§11).

**Nachgerechnet:** die Kantenzählung in §7. Bipartit auf 6 − m reinen Punkten plus 2m Kanten an gemischten Punkten ergibt für m = 0 bis 4 je ⌊(6−m)²/4⌋ + 2m = 9, 8, 8, 8, 9. Bei m = 5 und m = 6 begrenzt die Gradsumme auf 7 bzw. 6. Also höchstens 9 < 11. Das stimmt.

**Einschätzung:** Das ist ein echter Fortschritt. Die Lage, die Dot nur zählen konnte, ist jetzt ausgeschlossen, und das F₄-Beispiel scheitert an den Operatoren (Rechnung B). Der Dreipunktzweig ist aber nicht geschlossen. Offen sind:
- I₁, also gemischte Lagen aus inzidenten und nichtinzidenten Stellen;
- doppelt belegte Gerade L₀;
- Dots weitere Zusatzannahmen (Schritt 2);
- Träger mit 4 oder 5 Punkten.

Satz 1 hängt an Q13 und S_η = 0. Diese Eingänge sind nicht gegengelesen. In die gebündelte Gegenlesung von A₁₀ gehören Lemma D, das Eigenmarken-Lemma und Satz 1.

## Nachtrag 17.12.2026, 15:00: I₁, Satz 2 unter (G1) und (G2) (Opus, Pull Request 1468)

**Quelle:** `opus-a10-i1.md` (Claude Code, Opus, high, als Autor; Lesestand `f27b15b`). Nur Prosa, dazu z3-Rechnungen. Nicht gegengelesen.

**Behauptet:**
- **Satz 2:** Unter zwei Regeln ist der Teilfall T1 unmöglich, auch mit inzidenten Stellen:
  - (G1) An keinem Sonderpunkt von L₀ liegt ein Block.
  - (G2) Keine inzidente Stelle hat einen Queranteil.
  
  Das umfasst Satz 1 aus #1461.
- **Neue Werkzeuge:** Lemma Q, eine Spann-Fassung von Q13. Sie verlangt an Zweierblöcken drei markierende Geraden. Dazu Lemma L₀, eine Rangregel und eine K-Regel für Marken.
- **Rechnung A:** Es gibt 12 Gerüste, die Inzidenz, Q13 und Budget erfüllen. Erst die Marken schließen sie aus.
- **Erster nicht ableitbarer Schritt:** (G2), daneben (G1).
- **Gegenmodell:** keines gefunden. Jedes Gegenmodell braucht eine Querstelle oder einen Block an einem Sonderpunkt von L₀. Die Suche mit einer Querstelle (Rechnung B) fand im kleinen Bereich keines, ist aber nicht erschöpfend.

**Einschätzung:** Der Dreipunktzweig ist wieder enger geworden. Offen sind:
- Querstellen, also (G2);
- Blöcke an Sonderpunkten von L₀, also (G1);
- dazu Dots übrige Zusatzannahmen und Träger mit 4 oder 5 Punkten.

Die Eingänge Q12 und Q13 sind noch nicht gegengelesen. Satz 1, Satz 2, Lemma D, die Eigenmarken und Lemma Q gehören in die gebündelte Gegenlesung von A₁₀.

## Nachtrag 17.12.2026, 16:45: (G2) unter (G1) hergeleitet (Opus, Pull Request 1477)

**Quelle:** `opus-a10-querstellen.md` (Claude Code, Opus). Prosa und drei erschöpfende Gerüstprüfungen, nicht gegengelesen.

**Behauptet:**
- **Satz 3:** Gilt (G1), so hat der Teilfall T1 keine Querstelle. Zusammen mit Satz 2 aus #1468 ist T1 unter (G1) unmöglich, und I₁ ist dort leer erfüllt.
- **Neue Hilfssätze:**
  - Lemma T: Queranteile heben sich in Klassen von mindestens sechs Punkten auf.
  - Lemma K: Durch einen Punkt gehen höchstens fünf der elf Geraden.
  - Lemma B: Blöcke abseits der Querstellengeraden.
  - Lemma P: Punkte auf einer Querstellengeraden.
- **Rechnungen:** In den Fällen A, B und C ist keine der Lagen erfüllbar (466, 735 und 168 Lagen). Ohne Marken bleiben 9 bzw. 2 Gerüste übrig, die Marken sind also tragend.
- **Erster nicht ableitbarer Schritt:** (G1), „an keinem Sonderpunkt von L₀ liegt ein Block“.

**Einschätzung:** Im Dreipunktzweig von A₁₀ hängt jetzt alles an (G1), dazu an Dots übrigen Zusatzannahmen und an den Trägern mit 4 oder 5 Punkten. Die Eingänge Astra (11), Astra §7.3, der Kubikrang sowie Q12 und Q13 sind weiter nicht gegengelesen.

## Nachtrag 17.12.2026, 17:45: (G1) im Teilfall T1 (Opus, Pull Request 1494)

**Bericht:** `opus-a10-g1.md`, Lesestand `0114121`. (G1) ist nicht ganz hergeleitet, T1 aber weitgehend.
- **Satz 4:** Ohne Querstelle ist T1 unmöglich, und zwar ohne (G1), auch mit Blöcken an Sonderpunkten und Stellen auf L₀. Damit gilt Satz 2 aus I₁ ohne (G1).
- **Neue Hilfssätze an Sonderpunkten:** Lemma S0 (dim 𝒱_S = 3, Kern eindimensional), Lemma K₀ (höchstens zwei Kernblöcke, aus dim ρ𝒱 = 17), Lemma X, Lemma S (Klassifikation der Blöcke) und Lemma L₀ (Stellen auf L₀ sind nie Querstellen).
- **Rechnung D:** 746 + 1568 Gerüste, keines erfüllbar. Die Kontrolle reproduziert I₁ Rechnung A (12 von 128).
- **Erster nicht ableitbarer Schritt:** (G1\*), „gibt es eine Querstelle, so ist jeder Block ρ-injektiv, und auf L₀ liegt keine Stelle“. Offen ist also nur noch der gemischte Rest: Querstelle zusammen mit einem Kernblock oder einer Stelle auf L₀.
- Eine lokale Fassung von (G1) gibt es nicht (§3.6).

**Einschätzung:** Der offene Rest von T1 ist deutlich kleiner geworden und genau benannt. Alles hängt weiter an ungeprüften Eingängen: Q12, Q13, Astra (11) und §7.3, Kubikrang 10. Dazu kommt die Lesart in Lemma R, ob (G1) in OQS Satz 3 und I₁ Satz 2 noch woanders eingeht. Bevor weitere Rechnung in (G1\*) fließt, wäre eine gebündelte Gegenlesung von I₁, OQS und diesem Bericht samt Eingängen sinnvoll. Nichts davon ist dringend, Bündel A läuft nebenbei.

## Nachtrag 17.12.2026, 19:15: Gegenlesung Q12 und Q13 (Opus, Pull Request 1509)

**Bericht:** `opus-gegenlesung-q12-q13.md`, Lesestand `c5a0c96`. Opus hat keinen Fehler gefunden.
- **Q12** trägt in jeder Charakteristik und für jedes η, auch für η = L₀. Benutzt wird nur AF (6).
- **Q13** trägt und folgt schon aus der Definition von S_η.
- **Zwei Lücken in der Darstellung:**
  - Die Folgerung S_{L₀} = 0 bei A₁₀, L = 17 hängt an AF §6.1 (D ≢ 0) und an K35a, die beide nicht gegengelesen sind.
  - G1 §1 nennt diese Abhängigkeit nicht.

**Einschätzung:** Satz 4 (T1 ohne Querstelle unmöglich) steht damit auf festerem Grund. Als offener Eingang bleibt K35a, außerdem Astra §7.3 und der Kubikrang.

## Nachtrag 18.12.2026, 10:35: Lesecheck A11-3 (Opus)

**übernommen (Quelle)** — `claude/opus-lesecheck-a11-3-fuer-a10.md` (#1559): Der Tangentensatz A11-3 ist bei A₁₀, L = 17, nicht anwendbar; es fehlt die reine Kubik außerhalb F[X]₁R₀. Auch inhaltlich setzt er an den Ω-Geraden an, (G1*) an den Y-Blöcken. Empfehlung 3 des Vor-Scans ist damit erledigt, (G1*) unverändert offen.
