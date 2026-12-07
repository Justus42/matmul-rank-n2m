Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT: der kleinste Fall der projizierten Rangschranke (9)

Ergebnis als neue Datei `chatgpt-atomtest-rangschranke.md`; Justus legt sie unter `erkundung/steigung-150-31/quadratisch/` ab. Lies im Repo `Justus42/matmul-rank-n2m`, Zweig `main`, und nenne den Commit.

## Lage

**übernommen (Quelle)** — Die Wegekarte (`erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.3, §6.1) nennt (9), 4t_λ ≤ 4d_Y + d + 3g, als kürzesten konkreten Weg zu 39/8 bei 2 ≠ 0. Im reinen d-Stratum (g = d_Y = 0) heißt das t_λ ≤ d_Ω/4.

**übernommen (Quelle)** — Fable (`quadratisch/fable-rangschranke.md` §2.4) hat den kleinsten Fall d = d_Ω = 1, g = d_Y = 0 auf eine Formfrage gebracht. Nach R8 B.4 ist V_d = F·ω; T_iω = τ_i·w, C_i = τ_i·φ, q_ik = τ_iτ_k·ψ. Für j* := τ₁j₁ + τ₂j₂ aus κ(h), h ∈ H_λ, gilt ψ(j*) = 0. Zu zeigen ist φ(j*) = 0, dann ist t_λ = 0. Die Büschelsymmetrie, (P1), (P2) und FP1 allein reichen nach Fable nicht.

**übernommen (Quelle)** — Antigravity zeigt in `quadratisch/antigravity-rangschranke.md` §2.1 für d_Ω = 1 die Schranke t_λ ≤ v + h*. Der Fall v + h* ≥ 1 bleibt offen. Antigravity hat außerdem echte Verfahren in genau diesem Profil gefunden (`quadratisch/antigravity-kurzverfahren-tlambda.md` §3.2, Profile #3, #6, #8, #16). Alle liegen in Charakteristik 2, haben H_λ ≠ 0 und t_λ = 0. Bei ungerader Charakteristik ist kein Verfahren dieses Profils mit H_λ ≠ 0 bekannt.

## Ziel

Entscheide den Satz **„Bei d = d_Ω = 1 und g = d_Y = 0 gilt t_λ = 0“**, zuerst bei 2 ≠ 0, dann möglichst über jedem Körper.

1. **Herleitung:** Beweise φ(j*) = 0 auf der tatsächlichen Bildmenge der j*, nicht auf ganz J. Benutze dazu die Brent-Gleichungen und FE über die Büschelsymmetrie hinaus. Sag genau, an welcher Stelle 2 ≠ 0 gebraucht wird, falls überhaupt.
2. **Oder Gegenbeispiel:** Wenn du die Aussage für falsch hältst, konstruiere ein vollständiges Verfahren mit SC und FE in diesem Profil mit t_λ ≥ 1 und prüfe es vollständig. Ein Gegenmodell, das nur die abstrakten Relationen erfüllt, nicht aber die Brent-Gleichungen, zählt nicht als Gegenbeispiel; lege es getrennt ab.
3. **Prüfstein:** Jede Herleitung muss mit Antigravitys Charakteristik-2-Verfahren verträglich sein (H_λ ≠ 0, t_λ = 0). Ein Argument, das dort H_λ = 0 folgern würde, ist falsch.
4. **Ausblick, nur wenn 1 gelingt:** Was fehlt für d_Ω = 2 und für eine summierbare Schranke über Stabilisatorblöcke (Wegekarte §6.1, „großes Lemma“, R8 FP3)? Nenne die nächste Teilaussage als Ungleichung.

Das Abbruchkriterium der Wegekarte (§7, Punkt 2) gilt. Ein Erfolg nur für d_Ω = 1 ist ein Kleinfallresultat, kein Steigungserfolg. Schreib das so.

## Lies

- `CLAUDE.md`, `versuche/README.md` und `versuche/V-R9-relativer-rangverlust.md`, `versuche/V-Q1-diagonalkern-rang-drei.md`
- `erkundung/chatgpt-wegekarte-steigung-fuenf.md` §1.3, §5, §6.1
- `erkundung/steigung-150-31/quadratisch/fable-rangschranke.md` §1 bis §2.6
- `erkundung/steigung-150-31/quadratisch/chatgpt-8-rangschranke.md` B.1 bis B.5
- `erkundung/steigung-150-31/quadratisch/antigravity-rangschranke.md` §1, §2, §3, §5
- `erkundung/steigung-150-31/quadratisch/antigravity-kurzverfahren-tlambda.md` §3
- bei Bedarf `erkundung/steigung-150-31/quadratisch/chatgpt-grenzanalyse-steigung.md` §0, §1, §5.1

Nicht öffnen: Dateien `pruefung-*.md`, `LOG.md`, `STATUS.md`, `erkundung/lage-n2m.md`.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Am Anfang ein Urteil: Satz hergeleitet (bei 2 ≠ 0 / über jedem Körper), Gegenbeispiel gefunden, oder offen mit genauer Restlücke.
- Jeder Schritt mit Angabe, welche Gleichung (Brent, FE, SC, Symmetrie) er benutzt. Rechnungen mit Code und Rohausgabe im Anhang.
