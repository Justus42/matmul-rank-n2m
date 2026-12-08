Außerhalb der Stufen, ungeprüft, kein Status.

# Bauplan für die Rückkehrkette in Lean (Stufe 15, Pakete B bis E)

**übernommen (Quelle)** — Verfasst von Claude Fable 5.2 im Begleitchat am 08.12.2026, auf `main` bei `7f68f03`. Gelesen: `chatgpt-diagonalkern-2.md` (RET) §0, §2.1 bis §2.3 und §3, `opus-kette-63-13.md` ganz. Nicht gelesen: RET §1, `chatgpt-diagonalkern.md` (DK) §3.2, die Lean-Dateien. Der Plan ändert die Mathematik der Kette nicht. Er schlägt eine andere Verpackung für Lean vor. Jeder Vorschlag ist vom ausführenden Lean-Auftrag an der Prosa zu bestätigen; trägt einer nicht, gilt die Fassung aus RET.

## 1. Konstanz ohne Skalenerweiterung

**übernommen (Quelle)** — RET §2.1 beschreibt die fehlerfreien Eingaben als G₀ ⊗ F mit einem Raum G₀ über dem Konstantenkörper. Opus nennt genau diese Darstellung als größten Posten und größtes Risiko (`opus-kette-63-13.md` §5).

**hergeleitet (Prosa)** — In den gelesenen Abschnitten wird von G₀ nur benutzt:
- Löst (ξ, η₁, η₂) das Liftsystem, so lösen es auch die koordinatenweisen Hasse-Ableitungen.
- F_Ω vertauscht mit den Hasse-Ableitungen.

Beides folgt aus einem allgemeinen Lemma ohne Bezug zur Matrixmultiplikation: Eine lineare Abbildung, deren Matrix Einträge im Konstantenkörper hat, vertauscht mit koordinatenweisen Hasse-Ableitungen, weil diese über den Konstanten linear sind. Damit braucht Lean weder G₀ als eigenen Raum noch ein Tensorprodukt. Spezifisch bleibt nur die Äquivalenz „q_z ξ ∈ E₀ genau dann, wenn ξ das konstante System löst“, samt der Wahl des Nenners je Stelle.

**offen** — Ob DK §3.2 oder RET §1 den Raum G₀ an anderer Stelle als Raum über den Konstanten brauchen, etwa für eine Dimensionszählung. Paket B prüft das zuerst.

## 2. κ statt ∇ auf dem Quotienten

**übernommen (Quelle)** — RET (10) benutzt die Verbindung ∇ als Abbildung ℳ ∩ H → ℳ/(ℳ ∩ J). ∇ ist nur additiv, die F-Linearität entsteht erst auf dem Quotienten. Opus stuft das als mittleren Posten ein.

**hergeleitet (Prosa)** — Dieselbe Abbildung lässt sich ohne ∇ hinschreiben: h ↦ [κ(h)] von ℳ ∩ H nach F^r/J. Sie ist F-linear, und sie ist injektiv nach KJ. ∇ wird nur punktweise gebraucht, um das Bild zu verorten: Für f ∈ 𝒟₀ mit w(f) ∈ H gilt nach (9) und der Rechnung vor H1, dass κ(w(f)) − w(f^♯) in J liegt. Also liegt das Bild in (ℳ + J)/J, und mit ℳ ⊂ 𝒬₀ und (12) folgt H2: r_H ≤ 2α. Es entfallen die Leibnizregel, die Linearität auf dem Quotienten und H1 als Aussage über Unterräume.

**offen** — Der Schritt benutzt q_z η′ ∈ J. RET benutzt das bei „injektiv (KJ)“ in (10) ebenfalls, ohne es zu nennen. In Lean zu belegen.

## 3. 𝒟′ statt 𝒟

**übernommen (Quelle)** — `opus-kette-63-13.md` §3.4: Mit 𝒟′ (volle erste Fehler null) kostet (20) nur a_* − r_i je Komponente, und RET-v gilt ohne den Summanden 2ν.

**hergeleitet (Prosa)** — Das spart r_i^Ω und die Zeile r_i − r_i^Ω ≤ ν. Der LP-Wert bleibt 3/13 (§5). Die Zeile weicht von der gegengelesenen Prosa ab. Sie gehört deshalb in den Aussagen-Abgleich am Ende.

## 4. Zuschnitt

**hergeleitet (Prosa)** —
- **Paket 20 (A):** `auftrag-lean-paket-20-zusammenbau.md`. Der Zertifikatssatz trägt δ als Parameter und RET-v als Annahme. Der Endsatz über jedem Körper braucht dann keine Fallunterscheidung in der Aussage, nur beim Einlösen der Annahme.
- **B (Probe, zuerst):** Lemma aus §1, dann (4) bis (8) und punktweise: f ∈ 𝒟₀ ⇒ f^♯ ∈ 𝒟₀, w(f) ∈ 𝒬₀, ∇w(f) = w(f^♯). Scheitert B, sind C bis E gegenstandslos.
- **C:** KJ, (12), die Abbildung aus §2, H2.
- **D:** (15) bis (19), RET0.
- **E:** (20) bis (22) mit 𝒟′, Einlösen der Annahme aus Paket 20, Endsatz, Aussagen-Datei und Comparator.

**hergeleitet (Prosa)** — Nicht anfassen: die geprüfte Kette unter `lean/`. Ein Umbau dort würde die Prüfung der Stufen 13 und 14 entwerten.

## 5. Rechnung

**hergeleitet (Prosa)** — LP-Modul aus `chatgpt-zweiv.md` Anhang A (SHA-256 beginnt mit `660a2bc67e13a747`, wie bei Opus), eingeschränkt auf die Zertifikatszeilen aus `opus-kette-63-13.md` Anhang A, exakt rational. Ein Lauf, `python3 -I -B`.

| Zusatzzeile | x/m | r/m |
|---|---:|---:|
| RET-v | 3/13 | 63/13 |
| RET-v ohne 2ν | 3/13 | 63/13 |
| δ_T = 0 | 102/427 | 2070/427 |

Dabei ist r/m = 24/5 + (x/m)/5. Bei 2 ≠ 0 geben dieselben Lean-Zeilen also 2070/427 ≈ 4,8478. Das volle LP für 2 ≠ 0 gibt 606/125; ob dessen weitere Zeilen in Lean stehen, ist **offen**.
