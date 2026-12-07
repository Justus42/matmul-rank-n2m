Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: ChatGPT zum Kompressionsweg

Gegenstand: `chatgpt-kompression.md` (ChatGPT, Auftrag `auftrag-chatgpt-kompression.md`, Lesestand `main` bei `a8e6915`, SHA-256 der Datei beginnt mit `8bcbcec56b6bb268`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — Urteil von ChatGPT: **(c)**, der fehlende Schritt ist präzise formuliert, ein Satz fehlt. Inhalt:
- **⟨2,2,m⟩ (§1):** Die exakte Schranke ⌈7m/2⌉ über jedem Körper stammt nach dem Bericht von Shitov (2026, Preprint, mit GPT-5.6). Ihr Beweis ist keine Spalteninduktion. Es ist eine Injektion von U₂ in Q² über zwei kommutierende Operatoren. Für ⟨3,2,m⟩ gibt dieselbe Rechnung nur 4,5m, die dritte Zeile braucht Yangs Kopplung. Die Quellenangabe im Auftrag (Hopcroft–Kerr bzw. Alekseyev) war damit ungenau.
- **Yang-Schlupf (§2):** 5r − 24m = 2s₀ + s₁ + s₂ mit drei nichtnegativen Schlupfgrößen aus Yangs Ungleichungen. Für Steigung c > 24/5 müssten sie linear in m erzwungen werden. Dazu kommt eine korrekte Induktionsarithmetik: Raten mit Fehler o(m) brauchen Schritte proportionaler Breite.
- **Kriterium (C) (§3.1):** Eine Spaltenrestriktion E = S ⊕ D mit dim D = k tötet eine gegebene Menge von Summanden genau dann, wenn a + b − p ≤ k. Dabei sind a, b die Dimensionen der Eingabe- und Ausgabeträger und p der Rang ihrer Paarung. Das gilt über jedem Körper. Daraus folgt eine endliche, vollständige Suche nach dem besten Abbau für jedes konkrete Verfahren (§3.2).
- **Spezialfall (§3.3):** Wenn sich ein minimales Gegenverfahren in zwei Blöcke trennen lässt, ohne beidseitig aktive Terme (b_* = 0), gilt Rate 5. Allgemein gilt δ ≤ b_* − z_*.
- **Gegenprobe (§5):** an den vier HK-Dateien im Repo, mit exakten Rängen. Der beste Abbau tötet M_k Summanden:
  - M₁ = 4, M₂ = 9 in allen vier Dateien.
  - Verlustfrei (M_k ≥ 5k) geht es nur bei m = 6, k = 3, entlang der eingebauten 3+3-Blockstruktur.
  - Bei m = 7 und m = 8 fehlt auch beim besten Block ein Summand. Die beste Rate bei m = 8 ist 24/5.
- **Zielsatz P(c) (§6):** In jedem minimalen Verfahren gibt es Indexgruppen mit |I| + |J| ≥ c·κ(I,J). Erster Teilauftrag: das System mit Δ_A = 0 unter der Gegenhypothese, dass P(c) nirgends gilt.

**hergeleitet (Prosa)** — Vom Chat nachgesehen:
- **Schlupf-Identität:** Mit q = r − 4m gilt 2s₀ + s₁ + s₂ = 2(l + 2q − 2m − h) + (q − l) + (2h − l) = 5q − 4m = 5r − 24m. Stimmt.
- **Kriterium (C), Notwendigkeit:** W ⊆ D. V verschwindet auf S, also ist V → D* injektiv. Der W*-Anteil hat Rang p, der Rest höchstens k − b, also a ≤ p + k − b. Stimmt. Die Gegenrichtung ist plausibel, aber nicht im Einzelnen nachgerechnet.
- **Skript aus Anhang A** (JavaScript, BigInt) mit Node 22 neu ausgeführt, auf den vier HK-Dateien von `main`. Laufzeit 1,4 s. Alle vier Ergebnisobjekte sind identisch mit Anhang B, einschließlich `exact: true`, der Unterraumzahlen und der getöteten Indizes.

**hergeleitet (Prosa)** — Einordnung:
- **Rahmen ja, Mechanismus nein:** Das Kriterium (C) macht den Kompressionsweg exakt und rechenbar. Einen Mechanismus, der eine Rate über 24/5 erzwingt, liefert der Bericht nicht.
- **Die Gegenprobe ist ernüchternd:** Schon optimale HK-Verfahren erlauben meist keinen verlustfreien Schritt. Die beste Rate bei m = 8 ist genau Yangs 24/5. Ein Induktionsbeweis bräuchte also mehrere Schritte mit insgesamt sublinearem Verlust, und dafür fehlt jede Struktur.
- **Abbruchkriterium:** Nach dem Abbruchkriterium des Auftrags ist dies Ergebnis (c). Die Linie ruht, bis eine Idee für den Δ_A = 0-Teilauftrag vorliegt.
- **Neue Literatur:** Shitovs ⟨2,2,m⟩-Arbeit ist im Repo nur in Sekundärquellen erwähnt. Für `lit/` lohnt eine Prüfung, ob sie dort geführt wird.

**offen** — Ungeprüft bleiben:
- die Hinlänglichkeit in (C);
- die Vollständigkeit der Suche (Behauptung §3.2: Teilmengensummen der Träger genügen);
- Shitovs Beweis im Original;
- der Spezialfall §3.3.
