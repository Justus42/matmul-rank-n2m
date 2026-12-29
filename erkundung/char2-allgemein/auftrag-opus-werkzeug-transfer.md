Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Wo tragen die neuen F₂-Werkzeuge noch?

Auftragsnummer: `opus-werkzeug-transfer`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`.

## Hintergrund

Seit dem 28.12. sind im x.3-Strang für ⟨3,2,m⟩ über F₂ viele allgemeine Werkzeuge entstanden. Die meisten hängen nach Aussage ihrer Autoren nicht von m ab. Bisher wurden sie fast nur auf m = 13 bis 15 (Profile x.3, vor allem H6 bei m = 14) angewandt. Justus will wissen, wo sie sonst noch etwas bringen, zum Beispiel bei m > 20.

Die Werkzeuge stehen in diesen Berichten, alle unter `erkundung/char2-allgemein/`:

| Bericht | Werkzeuge | Gegenlesung |
|---|---|---|
| `chatgpt-f2-x-drei-satz.md`, `-zwei.md`, `-drei.md` | X3-T, SKl, L-SKl, Kt, NP, N2R, O, O2 | Antigravity |
| `chatgpt-f2-x-drei-vier.md` | K12, Paletten mit QK, N(11,7,8), O_f | Antigravity |
| `chatgpt-f2-normalen-relationspreis.md` | N, C, C0, N6, NL, N0, SLOT, BM | Opus |
| `chatgpt-f2-x-drei-fuenf.md` | PR⁺, SP, SR1, NK, MPreis, ZK | Opus |
| `chatgpt-f2-dualer-defektkern.md` | DK, VR/VP (Verklebungspreis), SP19, Punktträger J_P | Opus |
| `chatgpt-f2-x-drei-sechs.md` | PH, NKern, NK6, VP6 | nicht gegengelesen |
| `chatgpt-f2-x-drei-sieben.md` | FS, P2, UQ7, IP7, N7/Q7, SP7 | nicht gegengelesen |
| `opus-14-3-h6-codewort-inzidenz.md` | Codewort-Inzidenztest | nicht gegengelesen |

Die Gegenlesung von Teil VI und VII läuft gerade (#2205). Behandle diese Werkzeuge als vorläufig.

## Ziel

Ein Ziel: **Eine begründete Landkarte, auf welche anderen offenen Fragen des Projekts sich diese Werkzeuge übertragen lassen, mit einer Rangfolge nach Nutzen.**

Prüfe mindestens diese Felder:
1. **Große m und Steigung.** Die Steigungsfrage für R₂(m) bei großem m, darunter m > 20. Quellen: `erkundung/steigung-fuenf/`, `erkundung/steigung-150-31/`, `erkundung/chatgpt-wegekarte-steigung-fuenf.md`, `erkundung/moonshots/claude/fable-ersparnis-und-steigung.md`, `erkundung/moonshots/claude/fable-sechzehner-satz.md`, `chatgpt-steigung-39-8.md`. Ließe sich mit DK, VP, PH oder FS eine bessere untere Schranke für alle m begründen? Wo bricht die m-Unabhängigkeit, etwa durch (IH_m), Lemma S oder die Zahl der Y-Referenzen?
2. **m = 15 und m = 16 bis 20.** Rest 2 bei m = 15 und θ ≥ 2 bei m = 15, Restatlas und Register in `erkundung/lage-n2m.md` und STATUS.
3. **Die übrigen θ ≥ 2-Tupel bei m = 14** ((1, 1, 0), (1, 1, 1), (2, 1, 1), (0, 1, 1) mit π′ = 3, 4) und andere 14er-Profile (etwa 14.7, 14.8 und (V-h) aus `erkundung/moonshots/auftrag-astra-verdrehung.md` und dessen Bericht).
4. **Andere Formate oder Körper**, soweit die Werkzeuge F₂ oder A = F₂³ nicht wesentlich brauchen.
5. **Lean-Verkürzung.** Welche Werkzeuge ersetzen ganze Register im Plan von `erkundung/lean-machbarkeit/opus-lean-sechzehner.md`?

Gleiche ab mit der älteren Bestandsaufnahme `erkundung/bestandsaufnahme-werkzeuge-f2.md` und nenne, was dort fehlt.

Pro Feld:
- Welche Werkzeuge greifen?
- Welche Voraussetzungen sind dort erfüllt oder verletzt? Nenne die genaue Stelle.
- Was wäre der erwartete Gewinn: ein Wert, ein Register weniger, eine bessere Steigung?
- Ein konkreter nächster Auftrag mit Empfänger (Dot, Opus, Antigravity), höchstens ein Satz.

Du darfst für die **zwei** aussichtsreichsten Kandidaten je einen kleinen Pilottest rechnen (je Rechenblock höchstens 30 Minuten). Er zeigt nur Machbarkeit, nicht den Beweis.

Eingänge: die genannten Berichte und Gegenlesungen. R₂(m) für noch offene m ist kein Eingang. Unterscheide klar zwischen gegengelesenen und nicht gegengelesenen Werkzeugen.

**Abbruchregel:** Wenn ein Feld nach gründlichem Lesen keinen tragfähigen Anknüpfungspunkt zeigt, schreibe das mit Grund und geh zum nächsten.

## Lieferung

- Bericht `erkundung/char2-allgemein/opus-werkzeug-transfer.md`.
  - Am Anfang eine Rangtafel: Feld, Werkzeuge, verletzte Voraussetzungen, erwarteter Gewinn, nächster Auftrag.
  - Kennzeichnung [H], [N], [Ü], [V] wie in deinen Vorberichten.
- Pilotrechnungen, falls es welche gibt, in `erkundung/char2-allgemein/opus-werkzeug-transfer/`:
  - POSIX-`run.sh`, Rückgabecode 0;
  - mindestens eine Gegenprobe.
- Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
- Nur die Statuswörter vermutet, behauptet, geprüft, widerlegt, aufgegeben.
