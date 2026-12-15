Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Fable-Grundfragen, Gegenlesung n = 4 ab m = 10, ChatGPT zu n = 6 über jedem Körper (15.12.2026)

Gelesen: `erkundung/fable-grundfragen.md` (PR #1188) §§1, 2.4, 2.5, 4 bis 9, die übrigen Abschnitte überflogen; `erkundung/n2n/gegenlesung-n4-alle-m.md` (PR #1187) nach der Rückmeldung im Chat; `erkundung/n2n/chatgpt-n6-steigung-ueber-jedem-koerper.md` vollständig.

## 1. Gegenlesung ⟨4,2,m⟩ ab m = 10 (Fable, PR #1187)

**übernommen (Fable):** Urteil „trägt“, ohne Reparatur. Die Reichweite aus `n2n/begleitchat-lesenotiz-moonshots.md` stimmt (δ = 0 ab m = 6, δ = 1 ab m = 8). Der zweite Weg für m = 8, 9 ist aber nicht unabhängig: Beide hängen an (P_s), also an (I1).

**Einordnung:** (P5) hat keinen Spielraum. Mit dim U_* ≥ 4 schließt keiner der beiden Zweige. Alles für n = 4 hängt damit an (I1) mit der scharfen Schranke 1, und der kritische Fall (Schnitt der Dimension eins) kommt in keinem rechenbaren Beispiel vor. Die Lesung ist nicht unabhängig: dieselbe Sitzung wie die Gesamtlesung, und sie hat die Lesenotiz des Begleitchats vorher gesehen. Für die Lean-Fassung folgt daraus: (I1) und (P_s) zuerst.

## 2. Fable-Grundfragen (PR #1188)

**übernommen (Fable), Kernpunkte:**

- Die gemeinsame Größe beider Seiten ist die Rückkehr des gemeinsamen Kerns, μ_D : X ⊗ D → Y, x ⊗ y ↦ E_y x. Wiederholbar ist eine Einsparung, solange jede Kopie ihren Kern und ihr Rückkehrbild unterbringt.
- Bei n = 3 kostet jedes gesparte Produkt drei Kerndimensionen (s = 3σ + λ + υ). In 15 gerechneten Verfahren ist λ = υ = 0 und die Rückkehr frei. Daraus folgen zwei Schwellen: Bis 44/9 kann ein Verfahren aussehen wie die bekannten, zwischen 44/9 und 39/8 müssen sich Rückkehrbilder überlappen, darunter muss Kern in den Kern zurückkehren.
- „+1“ erklärt: Die einzige bekannte untere Schranke für den Rückkehrspann kommt aus Paaren von Kernvektoren und ist deshalb konstant (p_* ≥ 5 bei n = 4), das Budget bei δ = 0 ist 4,5e.
- Im Stratum δ = 0 gibt ein höherer Abschluss aus den Brent-Gleichungen e ≳ m^(2/3) (Charakteristik 0 oder groß). Ein abgeschnittenes Polynommodell erfüllt alle Werkzeuge der ersten Familie a ⊙ b mit e ≈ 0,55·m^(2/3). Ein Aufpreis εm über jedem Körper kann deshalb nur aus der zweiten Familie (ȧ, ḃ, W) kommen.
- Bei ⟨4,2,m⟩ ist ein Kern erst unter Steigung 6 + 2/13 erzwungen; eine Kopplungsregel über den Kern lässt sich nicht unbesehen von n = 3 auf n = 4 übertragen.

**Einordnung:** Das ist die bisher klarste Antwort auf Dots Leitfrage, und sie ist an Zahlen prüfbar (Programm `kernel_ledger.py`). Die Schranke (B6) ist eine erste mit m wachsende Untergrenze, aber bedingt (δ = 0, Charakteristik) und praktisch erst für m in der Größenordnung von einigen Hundert stärker als Yang + 1. Nichts davon ist gegengelesen.

**Frage B (Hesse) nicht bearbeitet.** Wichtig dazu: Das Projekt hatte die Hesse-Konfiguration schon einmal als Prüfstein, im Strang „Steigung 5“ (`steigung-fuenf/claudecode-hesse-pruefstein.md`, Lesenotiz `steigung-fuenf/pruefung-claudecode-hesse-pruefstein.md`, PR #946). Ergebnis damals: Lokal und auf Relationsebene schließt nichts die Hesse-Pakete aus. Ein globaler Bau wurde nicht versucht. Fables Buchführung gibt jetzt einen Test dazu: Ein Hesse-Baustein mit 3 < d̄ ≤ 5 muss dieselbe Signatur zeigen wie die bekannten (λ = υ = 0, s = 3σ, freie Rückkehr). Auftrag: `erkundung/auftrag-claudecode-hesse-superatom.md`.

## 3. ChatGPT: ⟨6,2,m⟩, Steigung über 8 über jedem Körper

**übernommen (ChatGPT):** Kein universelles ε. Neu sind Identitäten aus allen vier Brent-Gleichungen mit zwei generischen inneren Richtungen: eine Koordinatenzerlegung (K0), die Rangkopplung 5·rk((U + Z²)|_T) ≤ m + e (K1), die Verschränkung C V(y) = V(Zy) auf einem Raum der Dimension ≈ 4m/5 (K3), eine Ableitungskopplung (K4) und ein doppelter Nullraum (K9, K10). Ein erweitertes Modell erfüllt die reduzierten Identitäten, verletzt aber die gemischten Gleichungen für die fünf Richtungen x₁ bis x₅. Offen bleibt, ob die volle gemischte Injektivität den Zweifachschnitt oder einen linearen Defektpreis erzwingt.

**Nachgerechnet (Stichproben, ohne Lücke):** (H+), (S2) mit B ∩ H(D) = 0, (MN), (MN2), (K5), (K7) und daraus (K1). Nicht nachgerechnet: §4 (Ableitungskopplung) und die Faserrechnung des Modells in §5.2.

**Einordnung:** Fable und ChatGPT kommen von zwei Seiten an dieselbe Stelle. Fable: Die fehlende Bedingung kann nur aus der zweiten Familie kommen. ChatGPT: Die zweite Familie gibt neue Identitäten, aber das Modell, das sie reduziert erfüllt, verletzt gerade die gemischten Gleichungen für x₁ bis x₅. Die nächste Frage ist damit für beide dieselbe: Lässt sich ein Modell bauen, das auch die vollen gemischten Gleichungen erfüllt? Gelingt es nicht, ist die fehlende Bedingung gefunden. Auftrag: `erkundung/n2n/auftrag-chatgpt-zweite-familie.md`.

## 4. Reihenfolge

1. ChatGPT: zweite Familie (die entscheidende Frage für εm über jedem Körper).
2. Opus (Claude Code): Abgleich des Polynommodells gegen alle Eingänge (Fables (B8)), weil die Barriere sonst nur auf Fables eigener Liste ruht. Auftrag: `erkundung/n2n/auftrag-opus-polynommodell-abgleich.md`.
3. Opus (Claude Code): Hesse-Superatom.
4. Opus (Claude Code): Lean für n = 4, (I1) und (P_s) zuerst. Auftrag: `erkundung/n2n/auftrag-opus-lean-n4.md`.

Fables Aufträge 1 (Gegenlesung von (B4) bis (B7)), 3, 5 und 6 warten, bis 1 und 2 zurück sind.
