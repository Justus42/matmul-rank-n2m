Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: Grenzanalyse der Steigungsmethode

Ergebnis als neue Datei `chatgpt-grenzanalyse-steigung.md`; Justus legt sie ab. Gesucht ist keine neue Schranke, sondern eine Entscheidungsgrundlage: Wo endet die jetzige Methode, und was müsste ein neuer Baustein leisten, um deutlich weiterzukommen?

## Lage

**übernommen (Quelle)** — Die Steigung steht bei 1647/340 in Lean, über jedem Körper. Eine Umgewichtung derselben Zeilen ergibt 591/122 ≈ 4,8443, das steht in deinem Abgleich von Paket 18, §2.5. Yang liegt bei 24/5 = 4,8, das Ziel ist 5.

Die letzten Schritte waren 402/83 → 1647/340 → 591/122, jeweils um Tausendstel. Alle beruhen auf linearen Dimensionsungleichungen in denselben Größen:
- s, n, v, g, d, e, h*, x;
- t, B, R, ν, κ, EE;
- u, u_S, q, d_Ω, ℓ₀, D_S, a″_S, δ_T, L.

Bedingt auf die Rangschranke (9) gäbe es 39/8 = 4,875; für Teilfälle gibt es 73/15 und 243/50 (Antigravity). Mit der hypothetischen Schranke u ≤ d gäbe es 228/47.

## Aufgaben

1. **Bestandsliste.** Liste jede in den Quellen hergeleitete **homogene** lineare Ungleichung in diesen Größen auf, mit Fundstelle. Markiere:
   - in Lean, nur Prosa oder bedingt;
   - jede Ungleichung, die nur in Charakteristik ≠ 2 oder nur in Charakteristik 2 gilt.

   Affine Schnitte mit konstantem Zusatz (etwa v ≥ 3 bei s ≥ 2) gehören in eine eigene Liste. Sie verschwinden asymptotisch.
2. **Bestes Ergebnis der Methode.** Löse das lineare Programm mit **allen** homogenen Zeilen der Liste exakt rational:
   - einmal für jeden Körper;
   - einmal für 2 ≠ 0;
   - einmal für Charakteristik 2.

   Liegt einer der Werte über 591/122 bzw. 606/125? Gib die Ecke, die engen Zeilen und ein ganzzahliges Dualzertifikat an. Skript mit Rohausgabe.
3. **Was die Ecke ausmacht.** Beschreibe das Profil an der optimalen Ecke in Worten: Welche Größen sind null, welche gesättigt? Ist es einer bekannten Struktur ähnlich, etwa einer Blockzerlegung aus kleinen Verfahren? Gibt es einen Grund, warum ein echtes Verfahren dieses Profil nicht haben kann, auch wenn alle Zeilen erfüllt sind? Wenn ja, welche Art von Argument könnte das zeigen?
4. **Was es für deutlich mehr bräuchte.** Bestimme für die Zielwerte 4,85, 4,875, 4,9 und 5:
   - **die kleinste Zusatzannahme:** Was ist die einfachste einzelne homogene lineare Ungleichung in den vorhandenen Größen, die zusammen mit der Liste diesen Wert erzwingt? Gemeint ist etwa eine Form wie s ≤ αd, u ≤ βd oder ν ≥ γ(…). Gib sie jeweils mit dem kleinsten nötigen Koeffizienten an.
   - **die Grenze der Größen:** Ist ein Zielwert mit Zusatzzeilen in diesen Größen überhaupt erreichbar? Oder gibt es ein Profil, das mit jeder denkbaren Zeile in diesen Größen verträglich ist, weil es zu einem realen kleinen Verfahren passt? Dann müsste man neue Größen einführen.
5. **Bewertung der beiden Fernschüsse.** Wie würden sich diese beiden Bausteine in das Programm einfügen, und welche Steigung ergäben sie?
   - **(b) Rangschranke (9)**, allgemein: Was genau besagt sie? Welche Schicht fehlt noch, wenn man von Antigravitys Teilfällen ausgeht?
   - **(c) Die nächste Koszul-Schicht**, also Syzygien vom Grad 2, Räume wie HP₂ und J³₀ in höherem Grad: Welche neuen Größen und Identitäten entstünden? Mindestens eine konkrete Kandidaten-Identität bitte, nach dem Muster von DIM1/DIM2.

   Welcher der beiden Wege ist nach deiner Analyse aussichtsreicher, und warum?

## Lies

- `erkundung/steigung-150-31/quadratisch/chatgpt-abgleich-paket-18.md` (ganz)
- `erkundung/steigung-150-31/quadratisch/chatgpt-ecke-deltaA-vier.md` §1 und §5, Anhang A
- `erkundung/steigung-150-31/quadratisch/chatgpt-gegenlesung-r43.md` §0, §4 bis §6
- `erkundung/steigung-150-31/quadratisch/claudecode-606-char2.md` §0 bis §3
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` und `antigravity-rangschranke.md`
- `erkundung/steigung-bauplan/bauplan.md` §3 bis §7
- `erkundung/char2-allgemein/chatgpt-restprofile-9-11.md` §0 und §3 (Ω-/Y-Budgets)

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Zu jeder Aufgabe ein kurzes Fazit.
- Am Ende eine Empfehlung in höchstens fünf Sätzen: welcher Baustein als nächstes, mit welcher erwarteten Steigung, und woran man nach einem Arbeitsgang erkennt, ob es sich lohnt.
- Skripte mit Rohausgabe im Anhang, rational exakt.
