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

## Nachtrag: Neons Gegenlesung zu V §3 und §5

übernommen (Gemini 4 Neon, Antigravity, ungeprüft; `erkundung/steigung-fuenf/antigravity-gegenlesung-moonshot-v-rahmen.md`).

- Frage 1 (Rahmen): V §3 skaliert nach dem Basiswechsel mit 1/Ã₀(t) = 1/B₀(t), ohne B₀(t) ≠ 0 zu zeigen. `Scaled`, `StronglyNormalized` und `FiberProp` schließen B₀(t) = 0 nicht aus; der konstante innere Wechsel B′ = B − B₀(t₀)A erzeugt aus jeder solchen Zerlegung eine mit B′₀(t₀) = 0. Fable hatte diesen Schritt unter „Rücktransport“ als tragend gewertet.
- Neons Reparaturen: `Moves` braucht nur shearedA ≠ 0, und B₀(t) + z(1 + τB₀(t)) ist nie null; oder vorab B′ = B + cA mit c außerhalb der endlich vielen Werte −B₀(t), bzw. ein zweiter Parameter σ.
- Frage 2 (w = 0 ⇒ ξ₀, ξ₁ ∈ L∩L∞, nur Schnitt mit U×0): trägt.

hergeleitet (Prosa). Der Befund trifft den Text: §3 teilt durch B₀(t) und begründet nicht, dass es nicht verschwindet. Das ist eine Lücke im Rahmenschritt, kein Gegenbeispiel zu 48r ≥ 233m. Mit A₀ = 1 ist B′₀(t) = B₀(t) + c, also genügt über unendlichem k ein c außerhalb endlich vieler Werte. Der Wechsel B′ = B + cA parametrisiert das Büschel A + XB′ nur Möbius-artig um.

offen. Ob dieser Wechsel mit G1 (generisches λ) und der Bedingung c₁ ≠ 0 auf Ω zusammen gewählt werden kann. Für ein Lean-Paket gehört der Schritt in Fables dritte Schnittstelle (Rahmenexistenz getrennt): `exists_moving_frame` verlangt `Scaled` am Eingang.

## Nachtrag: Neons Gegenlesung zur RP-Kappe

übernommen (Gemini 4 Neon, Antigravity, ungeprüft; `erkundung/steigung-fuenf/antigravity-gegenlesung-rp-kappe.md`). Trägt: Die erste Komponente (f, w) ↦ f mod S bildet 𝒟 nach K′/S ab, ihr Kern ist nach Definition DS. Also Δ_A = dim 𝒟 ≤ dim DS + g, mit `dS_le` und `qOm_le` dann c ≤ y + g.

hergeleitet (Prosa). Die Einbettung ist elementar, weil DS als 𝒟 ∩ (S × K′) definiert ist. Die Gleichung dim 𝒟 = Δ_A übernimmt Neon in derselben Rechnung wie Fable; sie ist nicht unabhängig neu hergeleitet.

## Nächste Schritte

offen.

1. Erledigt für V §3 und §5 (Neon, Nachtrag oben). Die Einbettung 𝒟/DS ↪ K′/S ist ebenfalls gegengelesen (Nachtrag RP-Kappe). Noch offen bei einem Nicht-Claude-Modell: Fables Fehlerbefund zu VI und die Verträglichkeit der Reparatur mit G1 und c₁ ≠ 0.
2. Danach entscheidet Justus, ob ein Lean-Erkundungspaket für N-IV (dann N-V) an Claude Code geht.
3. Keine neuen Moonshot-Läufe bei ChatGPT, bevor das gegengelesen ist.
