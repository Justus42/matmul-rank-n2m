Außerhalb der Stufen, ungeprüft, kein Status.

# Aufträge: Gegenlesung „Lücke L4 und Mehrschnitt (MS4) für L2“ (Opus und Neon, unabhängig)

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand ist der Kopf von `main` beim Start. Nenne den Commit im Bericht.

Zwei Leser, die einander nicht sehen. Keiner liest die Antwort des anderen. Keiner bekommt ein erwünschtes Ergebnis.

## Gegenstand

- **L4:** `erkundung/format-npm/opus-ch-luecken.md` (Opus), §1 (Werkzeuge, (CH-w), (CH*), Kneser-Kette bei d = a = 3) und §3 (Lücke n = 6, p = 3, alle m ≥ 6).
- **M:** `erkundung/format-npm/chatgpt-l2-restprofile.md` (ChatGPT). Konstanter Ausgabedualraum bei Δ = 0 (§1), Mehrschnitt (MS4) (§2), Folgerung für die zwei L2-Restprofile, n = p = 4, ab m = 6 (§3).
- **Restliste für M:** `erkundung/format-npm/opus-ch-luecken.md` §6 (die zwei Profile).
- **Grundlage,** gilt als gegeben, nur nach Bedarf lesen:
  - S1 `erkundung/format-npm/chatgpt-stapleton-plus-eins.md`;
  - S2 `erkundung/format-npm/chatgpt-stapleton-plus-zwei.md`;
  - `erkundung/format-npm/antigravity-stapleton-potential.md` §2.1 ((KD), (K-DG));
  - `erkundung/format-npm/fable-delta-positiv.md` ((KZ), (CH)).

---

## Leser 1: Claude Code (Opus 5.5)

Lies `CLAUDE.md` (Regeln 3, 5, 6, 11, 15), dann L4 (§1 und §3) und M vollständig. Die Grundlage liest du nach Bedarf. Du bist Leser, nicht Autor.

**Urteile getrennt je Punkt:**
1. **(CH*) und Kneser-Kette, L4 §1:** die Umformung von (CH) zu (CH-w) und (CH*), und die Kette σ_w ≥ d − l/a für n = 6, p = 3.
2. **L4 §3:** die sechs Schritte bis zum Ausschluss aller Profile für jedes m ≥ 6. Insbesondere: Sind die benutzten Werkzeuge in diesem Bereich (d = 5, a = 2, m ≥ 6) anwendbar?
3. **M §1, Konstanz:** Folgt aus Δ = 0 und (KD), dass der Ausgabedualraum S' über K definiert ist (S' = S₀ ⊗ F, dim S₀ = j)? Prüfe besonders die Kürzung des Normierungsfaktors diag(u₀).
4. **M §2, Rangbudget je Schnitt:** die Schranke B_* nach dem konstanten Quotienten Q_E. Gilt sie über die verschwindenden Minoren auch an speziellen Punkten p und für jedes v ∈ p^⊥? Prüfe dabei, dass die Inklusion S' ⊗ T* ⊆ 𝓡 und dim 𝓡 = am + l aus S1 so gelten, wie M sie benutzt.
5. **M §2, gemeinsame rechte Richtung:** die produktweise Wahl von p'_i bei festem v. Werden dabei Rangschranken verschiedener Punkte korrekt verwendet, ohne sie für ein p'_i zu addieren, das nicht in der gemeinsamen Basis liegt?
6. **M §2, Erzeugung:** Erzeugen die Zeilen des Spur-1-Schnitts ganz (E ⊗ Y)*?
7. **M §3, Zusammensetzung:** Folgt für beide Profile 3m ≤ m + 11, also der Ausschluss ab m = 6? Folgt damit R_K(⟨4,4,m⟩) ≥ 8m + 4 für m ≥ 6, relativ zur Grundlage und zur Restliste?
8. **Reichweite (nur Lesung, keine neue Herleitung):** Trägt (MS4) mit dim E = a auch bei a = 2 (n = 4 oder 5, p = 3) unverändert, in der Form a·m − j ≤ a·B_* für Profile mit Δ = 0? Benenne gegebenenfalls den Schritt, der sich ändert.

**Abbruchregel:** Ein Fehler in einem Punkt beendet nur diesen Punkt. Die übrigen liest du weiter, soweit sie nicht davon abhängen. Keine Reparatur im selben Auftrag. Kleine Kontrollrechnungen sind erlaubt, höchstens zwei Rechenblöcke zu je 30 Minuten.

**Form:**
- Ergebnisdatei `erkundung/format-npm/opus-gegenlesung-l4-ms4.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt 1 bis 8: trägt / trägt mit Lücke (welche) / trägt nicht (warum).
- Markiere jeden Absatz als „hergeleitet“, „übernommen (Quelle)“ oder „offen“.
- Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien. Keine Fremdmodelle, keine Subagenten.

---

## Leser 2: Antigravity (Gemini 4 Neon, Reasoning high)

Bewusst enger als Leser 1: nur der Mehrschnitt (MS4) in M.

Lies `CLAUDE.md`, dann M vollständig. S1 und (KD) liest du nur, soweit M darauf verweist.

**Urteile getrennt je Punkt:**
1. **Konstanz, M §1:** Ist der Ausgabedualraum bei Δ = 0 über K definiert?
2. **Rangbudget je Schnitt, M §2:** höchstens B_* auch an speziellen Punkten.
3. **Gemeinsame rechte Richtung und Erzeugung, M §2:** Folgt (MS4), 3m − dim D_E ≤ 3B_*?

**Abbruchregel:** wie bei Leser 1. Keine Reparatur.

**Form:**
- Ergebnisdatei `erkundung/format-npm/antigravity-gegenlesung-ms4.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“
- Urteil zuerst, als Tabelle je Punkt.
- Schreib die Datei selbst ins Repo, auf eigenem Branch von `main`, und öffne einen eigenen Pull Request an `main`. Titel ohne Urteil. Ändere keine anderen Dateien.
