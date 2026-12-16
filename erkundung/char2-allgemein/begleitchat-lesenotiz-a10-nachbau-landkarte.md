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
