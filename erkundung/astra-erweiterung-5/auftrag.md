# Auftrag: Kann der Moduldefekt im letzten Restfall für m ≡ 4 mod 5 linear wachsen?

Es geht um untere Schranken für den Tensorrang von ⟨3,2,m⟩ über beliebigen Körpern. Die Dateien hinter diesem Auftrag:

1. `ergebnisse/schranke-familie-3.md` – Abschnitt 3: Bezeichnungen (K′, K″, J, J³₀, Θ, V₀, Y, Ω, (SC), (SN2), (FE)) und Satz (K).
2. `lean/prosa/s12_328_bauplan.md` – Bausteine (D1) bis (D4), (E0), (E1), Rahmen mit (FB), Hauptfall mit Büschel-Argument. Die Aussagen dort sind in Lean bewiesen.
3. `erkundung/s10-01-lemma-ungleichung.md` – Lemma (A) und Ungleichung (B): e ≤ 2δ + 2η. Nur Prosa.
4. `erkundung/m3-vermutung/notiz.md` – Auszählung der Restfälle; Abschnitt 2.3 ist der Fall dieses Auftrags; Abschnitt 3: die Vermutung η ≤ d ist widerlegt.
5. `erkundung/astra-erweiterung-5/gemini-zusammenfassung.txt` – Analyse von Gemini (aus einem PDF gezogen, Zeilenumbrüche unsauber). Ungeprüfte Prosa. Wichtig: Schritt 1 (Struktur, Operator Ψ), Schritt 2 (Fälle I, IIa, IIb, IIc), Abschnitt 5.1.
6. `erkundung/astra-erweiterung-5/gemini-nachtrag.md` – wo Geminis letzte Idee scheiterte und wie die Lücke lautet.

## Der Fall

m = 5k + 4, Länge r = 24k + 20, k ≥ 2, Körper unendlich, Verfahren mit (SC), (SN2), (FE) und (FB). Restfall: rk L = q = 4k + 4, rk H = 2k + 3, dim D_N = 3k + 1, dim V₀ = 3k − 1, dim K′ = 9k + 8, dim J³₀ = 6k + 4, dim K″ = 15k + 13 = dim K′ + dim J³₀ + 1. Es gilt Gleichheit in (I1), (I3), (I4), (I5) und (★). Also K′ = J + a₁J + a₂J, D_N = V₀ + a₁V₀ + a₂V₀, J³₀ = δ(D_N³), K″ = K′ ⊕ Θ(J³₀) ⊕ K·x*, δ := dim K″ − 3m = 1.

Bekannt (Lean oder oben genannte Prosa): Ist K″ ein 𝒜-Modul, so folgt aus (K2) e ≤ 2 und aus (K3) 3k − 1 ≤ 4, Widerspruch. Mit η := dim(𝒜·K′) − dim K″ gibt (B) e ≤ 2 + 2η und (K3) 3k − 1 ≤ 2e. Nach Gemini ist a_l·(K′ ⊕ Θ(J³₀)) ⊆ K″, also 𝒜·K′ = K″ + 𝒜·x*, und der Fall ist genau dann noch offen, wenn η ≥ 3k/2 − O(1) und d₁ := dim(K′ ∩ K^Ω) ≥ 3k/2 − O(1).

## Die Frage

Kann η = dim((K″ + 𝒜·x*)/K″) in diesem Restfall wie 3k/2 wachsen?

(a) Beweise eine Schranke η ≤ C mit einer Konstanten C (oder irgendeine Schranke η < (3k − 5)/4 für große k), oder leite direkt einen Widerspruch her. Nutze die besondere Lage: ker μ = δ(J³) (Gleichheit in (★)), D_N = V₀·P₁ mit dim V₀ = dim D_N − 2, K′ = J·P₁, die Bausteine (D2) bis (D4) auf V₀, (FE), (FB), und bei Bedarf die Brent-Gleichungen selbst, die in den bisherigen Argumenten nur über diese Räume eingehen.

(b) Oder zeige, dass das mit Raum-Argumenten dieser Art nicht geht: Gib eine abstrakte Konfiguration an (Vektoren a_i, b_i in K^r, Räume J, K′ mit den genannten Dimensionen und Gleichheiten, V₀ mit dim D_N − 2), die alle benutzten Ungleichungen und Identitäten erfüllt und η ~ 3k/2 hat, und sage, welche Eigenschaft eines echten Verfahrens sie verletzt.

(c) Wenn weder (a) noch (b) gelingt: der genaue fehlende Satz, so eng wie möglich formuliert.

Stützt du dich auf einen Schritt aus Geminis Schritt 1 oder 2, prüfe ihn selbst und sage, wenn er nicht stimmt.

## Regeln

- Jede Aussage mit [bewiesen], [Skizze] oder [Vermutung]. Bei [bewiesen] stehen alle Teilschritte da.
- Gegenprobe: Für die bekannten Verfahren der Länge 5m (dort V₀ = 0) darf nichts Widersprüchliches folgen. Die Aussage η ≤ d ist widerlegt und darf nicht benutzt werden.
- Ein klares „geht nicht, weil …“ ist mehr wert als ein lückenhafter Beweis.
- Antworte auf Deutsch, Formeln als einfacher Text. Höchstens etwa 2500 Wörter.
