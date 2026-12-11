Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz zu `claude/fable-moonshot-lift-kernlemma.md`

Lesenotiz des Begleitchats, keine Prüfung nach Abschnitt 5. Gelesen: die Antwort ganz.

**übernommen (Quelle)** — Claude Fable 5.2 über die Bridge, Denkstufe high. Der erste Lauf endete ohne Text (max_tokens, rund 2,11 US-$). Die Fortsetzung mit `continue_from` hat geliefert (rund 0,77 US-$).

**Teil 1, Gegenlesung von Moonshot I:** keine Lücke. Mit Ergänzungen tragen §1 (Konzisheit im B-Faktor für die Surjektivität von π_g) und §4 (G₂ ⊆ G_∞ folgt aus der Lage der Komponenten in V∞, nicht aus (M8)). §2 und §3 tragen. Die Gegenlesung kommt von einem anderen Modell als der Autor, aber aus der Claude-Familie.

**Teil 2, Weiterführung:** Sie schließt nicht. Geliefert ist:

- **2.0:** Für Verfahren mit ℓ ≤ m gilt c = 1 von selbst. Prüfbar ist nur c < 1, und ein Gegenbefund mit h₂ > 4η + d wäre ein Verfahren mit r < 5m.
- **2.1:** Das Büschel zerfällt in ein reines Modell plus eine Störung vom Rang ≤ d. Daraus folgt h₂ ≤ 𝔥₂, eine Größe, die nur von R und den Richtungen [c_ω] abhängt. Bei d = 0 gilt Gleichheit.
- **2.2:** sechs notwendige Bedingungen an Paketkanäle, (P1) bis (P6). Darunter die Injektivität von τ_w, die HK8⊕naiv1 erklärt, und für blocktreue Rahmen der Ausschluss von Dreierpaketen.
- **2.3:** ein bedingter Beweis für die Schicht d = 0. Aus der einen offenen Aussage **(VD₀): Bei Δ_A = 0 und d = 0 ist 𝔥₂ ≤ 4η** folgt 7r ≥ 34m. Teilergebnisse: Jede Relation hat mindestens vier Geraden im Träger. Der kleinste Fall für Index 2 ist ein vollständiges Viereck. Ein Spielzeugausschluss gibt es in Charakteristik ≠ 2 mit eindimensionalen Blöcken.
- **2.4:** Für d > 0 fehlt die Kopplung der Störung an die kubischen Kurven in R.
- **2.5:** eine billige Messung von 𝔥₂ an HK3 bis HK8 und zwei Testfälle: HK8 ⊕ zeilenverdrehtes naiv1 mit η > 0 und HK8 ⊕ naiv1 mit B_f ≠ 0.

**hergeleitet (Prosa)** — Nachgerechnet habe ich 2.0. Aus h₂ ≤ h = d + η + 2(ℓ − m) − rk 𝓛_f folgt bei ℓ ≤ m schon h₂ ≤ d + η ≤ 4η + d. Das Paketlemma hat also nur für hypothetische Verfahren unter 5m Inhalt. Genau dort wirkt es als Ausschluss. Das ist richtig und klärt die Rolle der HK-Kontrollen: Sie können c = 1 nicht widerlegen. Die übrigen Punkte von 2.1 bis 2.3 habe ich nicht nachgerechnet.

**offen** — Drei Dinge sind offen:

- (VD₀) als nächstes Ziel in Prosa;
- die Messungen aus 2.5 mit Claude Code;
- eine Gegenlesung von 2.1 bis 2.3 außerhalb der Claude-Familie.
