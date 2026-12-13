Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Fables Gegenlesung von Moonshot IV–VI

## Rahmen

übernommen (Bridge-Meldung, 13.12.2026). Bridge-Batch `claude:msgbatch_01XBpirGHMiNU2vFhn46QuhM`, Modell `claude-fable-5-2`, Denkstufe high, Ausgabegrenze 128.000. Abgegeben 21:07, fertig 21:14, `stop_reason: end_turn`. Eingabe 72.282, Ausgabe 69.649 Tokens (davon Denken 65.408), geschätzt rund 1,68 US-$. Freigabe dieser einen Anfrage durch Justus im Begleitchat. Die Antwort liegt unverändert in `gegenlesung-fable-moonshot-iv-vi.md`.

Stand `4588b68941d8c5d07865bb7b2bbb92fc3b129789` (`main`). Beigelegt waren (die Bridge speichert die Liste nicht, sie stammt aus der Abgabe-Meldung):

- `erkundung/steigung-fuenf/chatgpt-moonshot-iv-gerichteter-ableitungsquotient.md`
- `erkundung/steigung-fuenf/chatgpt-moonshot-v-generischer-scherpunktschnitt.md`
- `erkundung/steigung-fuenf/chatgpt-moonshot-vi-konstanter-y-kern.md`
- `lean/YangBounds/SlopeFrame.lean`
- `lean/YangBounds/SlopeBrentMoving.lean`
- `lean/YangBounds/SlopeDimensions.lean`
- `erkundung/steigung-150-31/lean/paket-558-115/Slope558.lean`
- `erkundung/steigung-150-31/lean/paket-558-115/SlopeBrentImage.lean`

Der Auftrag nannte die zu prüfenden Schritte (IV: (Q), (HΩ), (D); V: G1–G5, Q-V, H-V, Rücktransport; VI: affine Verbesserung, Reduktion auf Rang-zwei-Verfahren) und ließ den Weg offen.

## Was Fable meldet

übernommen (Fable, ungeprüft).

- IV und V: alle geprüften Schritte tragen. G1 braucht den ausdrücklichen Satz, dass über unendlichem k ein konstantes λ ∈ k³ den maximalen Rang erreicht.
- V-cert und die Brüche 5/25968 und 7/16080 nachgerechnet; das Profil m = 432 macht alle drei Zeilen und DIM′ scharf.
- Lücke: die RP-Kappe Δ_A ≤ u + y + g folgt nicht aus den beigelegten Dateien. Reparaturvorschlag über die DS-Lemmata.
- Vereinfachung: G3 ist entbehrlich. ∂_L bildet L∩L∞ nach (L∞+L)/L ab, mit G4 folgt Rang ≤ ε/2.
- VI: Fehler in §1 und in der unteren Schranke von Y2 (|Ω| = ρ + u + c − g statt ρ + u + c), mit Gegenbeispiel am 66er-Verfahren. Die obere Schranke und alle späteren Schritte bleiben unberührt; die affine Verbesserung hängt zusätzlich an `degree_one_growth`.
- Lean-Reife: Erkundungspaket möglich nach drei Schnittstellen (RP für den vollen Paarraum, Q-V ohne G3, Rahmenexistenz getrennt). Erste Etappe N-IV; die Rohidentitäten in `SlopeBrentMoving` sind derzeit `private`.

## Eigene Anmerkungen des Begleitchats

hergeleitet (Prosa). Die beiden Lemmata, die Fable vermisst, liegen auf `main`, waren nur nicht beigelegt:

- `dS_le` in `lean/YangBounds/SlopePairSpace.lean`: dS ≤ u + d + qOm (unter `Scaled`);
- `qOm_le` ebenda: qOm ≤ g + d.

Zusammen dim DS ≤ u + g + 2d = u + y. Mit Fables Einbettung 𝒟/DS ↪ K′/S, also Δ_A ≤ dim DS + g, folgt die Kappe Δ_A ≤ u + y + g. Offen bleibt die Einbettung selbst; sie ist neue Prosa von Fable.

hergeleitet (Prosa). G3/G4 (V §2.2) hatte der Begleitchat vor der Abgabe überflogen und keinen Fehler gesehen; Fables kürzerer Weg ist damit verträglich.

offen. `degree_one_growth` (`lean/YangBounds/SlopeGrowth.lean`) verlangt W ≤ J M und W ≠ ⊥. Ob VI es nur auf solche Unterräume anwendet, hat niemand geprüft.

## Nächste Schritte

offen.

1. Gegenlesung durch ein Nicht-Claude-Modell (Regel: nach Fable liest ein Nicht-Claude-Modell): Gemini 4 Neon über Antigravity, eng zugeschnitten auf V §3 und §5, die Einbettung 𝒟/DS ↪ K′/S und Fables Fehlerbefund zu VI.
2. Danach entscheidet Justus, ob ein Lean-Erkundungspaket für N-IV (dann N-V) an Claude Code geht.
3. Keine neuen Moonshot-Läufe bei ChatGPT, bevor das gegengelesen ist.
