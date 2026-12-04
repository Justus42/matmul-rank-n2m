Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-29 (Tupel (3,0,0,0,3,3,0) bei m = 11)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-29-m11-zweites-tupel.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat), SHA-256 `836fbb9539d07859a9e17a70fe8a34c15d0be45447c69275d6eb8978c98bc198`. Laut Datei gelesen am main-Stand `f4781c0`. Von Hand gelesen am 04.12.2026 vom Chat außerhalb der Stufen, teils nur überblicksweise. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis der Lesung:** In den nachgerechneten Teilen kein Fehler gefunden. Laut Text ist das Tupel nicht ausgeschlossen. Alle drei Haushalte t = 10, 9 und 8 bleiben offen. Ausgeschlossen werden nur Teillagen:
- dim HP₃ = 28 und Rang < 3 der gemischten Matrix (29.7),
- bei t = 10 die vollständig dünne Blocklage,
- bei t = 8 der Abschluss h_K = 13.

Dazu kommen bedingte Ausschlüsse bei t = 10 (§2.8). Teil 1 bestätigt unabhängig von Astra (PR 455): Bei d = 0 fehlt die Ω-Klasse, die der Quotientenschluss aus C28 braucht.

## Nachgerechnet

- §1: Aus F^Ω ⊆ K″ und dim K′ = dim F^r/K″ = 21 folgen B bijektiv, U = 0 und D = 0, also |Y| = 42, |Ω| = 12, Z = F^Ω, K″ = K′ ⊕ F^Ω. Das stimmt mit der Landkarte überein (p = 0, |Y| = 42).
- (29.4): Die formalen Dimensionen sind 11, 24 und 42, die Auswertungsränge 11, 21 und 33, also die Kerne 0, 3 und 9. Die Koszul-Sättigung bei e = 0 ergibt 3m − n = 30 = 3·21 − 33.
- (29.12): Die Paarabbildung V² → F^Ω ist surjektiv, und f ↦ (−Δ₀₂f, Δ₀₁f) parametrisiert ihren Kern, also dim 𝒯_V = 2t − 12.
- (29.19)–(29.20): Die Rechnung 11 − 2(21 − h_K − t) − 3 − 2(h_K − 11) = 2t − 12 trifft genau die obere Grenze. Daraus folgen die Gleichheiten. Die Tabelle passt dazu, ebenso der Drittminor-Rang dim 𝒯_V − (3t − 24) = 12 − t.
- Die Ranglisten in §3.3 und §4: b_g + c_V = q_* = 21 − h_K − t.

## Nur gelesen, nicht nachgerechnet

- (29.3), (29.5)–(29.7): die gemischte Präsentation und der Rang drei von ℛ in allen drei L-Typen.
- (29.8)–(29.11): die Konkurrenzschranke an festen Punkten und die H-aktiven Zeilen.
- (29.13)–(29.16) und §2.7.
- Die bedingten Ausschlüsse in §2.8.
- (29.17)–(29.18): H_K/J als binärer Kern modulo X₀ und 11 ≤ h_K ≤ 12.
- (29.21)–(29.25).

## Anmerkung

Sol liefert viel Struktur, aber keinen Abschluss. Der Engpass ist derselbe wie bei m = 10 Fall 1. Astras Rohsteigungsbudget aus PR 455 ist für m = 10 formuliert (38 Y-Stellen, rechter Eingaberaum der Dimension 20). Bei diesem Tupel wären es 42 Y-Stellen und Dimension 22. Ob es sich überträgt und mit (29.8) und (29.10) zusammenwirkt, ist offen.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. „bewiesen“ und „gelöst“ kommen nicht vor. Abgelegt unverändert, wie von Justus übergeben.
