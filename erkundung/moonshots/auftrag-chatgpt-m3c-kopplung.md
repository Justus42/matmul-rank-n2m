Außerhalb der Stufen, ungeprüft, kein Status.

# M3c, Auftrag an ChatGPT (Dot): Rest bei u = 4, |I| = 23 koppeln

Repo: github.com/Justus42/matmul-rank-n2m (öffentlich), Stand `main`. Nenne den Commit.

**Ein Ziel.** Schließe den Rest aus deinem Bericht `erkundung/moonshots/chatgpt-m3b-rand-u4.md` (§3, §5): M = 12, c = z = 0, dim Q = 11, zwölf Abbildungen Z_i(p) = q_i ⊗ p + λ_i B(p) mit einer nichtreinen Abbildung B, dazu ein Block mit mindestens drei beweglichen Stützstellen (§4). Koppel B mit dem beweglichen Blockkonduktor über die unprojizierte Brent-Identität (rechte Eingaben, die U* treffen), oder zeige, dass die Kopplung keinen Widerspruch gibt.

**Lage:**
- deine Berichte `chatgpt-m3b-rand-u4.md` und `chatgpt-333-brent-ausserhalb-huelle.md` (§§1–4 von Opus gegengelesen: `erkundung/moonshots/opus-gegenlesung-buendel-hulle.md`, sobald gemergt);
- Opus `erkundung/moonshots/opus-m3-rand-333.md` (§2 Polynomform);
- (MM) und (SÄT) wie gehabt.

**Teilfragen:**
1. Welche Gestalt muss B haben (Rang, Bild in Q, Abhängigkeit von L_i), damit die zwölf Zeilen 𝒫 aufspannen?
2. Was liefert Brent für rechte Eingaben aus V ⊗ Y mit Anteil in U*, wo Blockterme und gemischte Terme zusammen auftreten?
3. Falls 1 und 2 nicht reichen: das genaueste überlebende Profil.

**Erfolg:** u = 4 mit |I| = 23 fällt; oder ein klar benannter überlebender Fall.

**Nicht verfolgen:** Lean; Δ = 0; u = 3; |I| = 22 (höchstens ein Absatz Ausblick).

**Abbruchregel:** Bleibt nach Teilfrage 2 ein Fall stehen, benenne ihn und hör auf.

**Form:** Markdown-Datei `chatgpt-m3c-kopplung.md`, wie gehabt (erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“, Tabelle zuerst, Belegarten, Lesestand, Autor OpenAI ChatGPT, dot assistant; genaue Modellversion nicht verifiziert).
