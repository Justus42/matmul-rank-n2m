Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Reichweite der Spektralschranke (ChatGPT, 14.12.2026)

Gelesen: `erkundung/n2n/chatgpt-spektralschranke-reichweite.md` (Auftrag `auftrag-chatgpt-spektralschranke-reichweite.md`).

**übernommen (ChatGPT):** Über festem 𝔽_q und für m ≥ n ≥ 4 gilt R(⟨n,2,m⟩) ≥ ⌈(n+2+ε_{n,q})m⌉ mit ε_{n,q} = (n−3)/((n−1)q³) für n ≥ 5 und ε_{4,q} = 2/(18q³+19). Bei n = 3 bricht die Kette: Yangs Satz 2 gilt erst ab n = 4, und in der Sternabschätzung hat der Term (l−ρ) den Faktor (n−5)/2 = −1, also das falsche Vorzeichen. Kein Widerspruch zu B-043; der Konsistenztest ist bestanden.

**hergeleitet (Prosa):** Nachgesehen und nachgerechnet:
- die Tabelle der ε_{n,q} für n = 4 bis 8, q = 2, 3, 4 (exakt mit Brüchen); für n = 6 dieselbe Konstante 3/(5q³) wie in der Vorarbeit;
- der neue Beweis für n = 4 in §2.3 Schritt für Schritt: κ ≤ 2δ (beide Komponenten liegen im δ-dimensionalen Raum), die Inklusion F₁(E₂D + E₃D) ⊆ I₁ ∩ (I₂ + I₃) aus (9), dim ≤ 3ρ − l = t, daraus (10); die Elimination 2m ≤ e + t + 3d + 3κ ≤ e + 3(q³+1)(t+κ) ≤ (18q³+19)e. Kein Fehler gefunden.
- Die Zählung q³ + 1 benutzt die ursprünglichen Koeffizienten über 𝔽_q (Standardbasisvektoren u₀, u₁ des ursprünglichen Kⁿ); in §2.3 bleibt dieses Paar in der Basis erhalten.

**offen:** Gegenlesung durch ein Nicht-ChatGPT-Modell (Vorschlag: Opus über Claude Code), Schwerpunkt simultane Wahl von x₀, x₁ in §2.3 und der Übergang von Yangs Normalform zu den ursprünglichen Formen. Literaturwache: Gibt es schon Untergrenzen der Form (n+2+ε)m über endlichen Körpern für ⟨n,2,m⟩? Ohne diese beiden Schritte keine Aussage über Neuheit.
