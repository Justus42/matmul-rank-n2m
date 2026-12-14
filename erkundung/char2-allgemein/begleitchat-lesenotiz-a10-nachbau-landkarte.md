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
