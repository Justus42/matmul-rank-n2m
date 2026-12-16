Außerhalb der Stufen, ungeprüft, kein Status.

# Werkzeuge des ⟨4,2,m⟩-Blocks für allgemeines n, angewandt auf ⟨5,2,5⟩ und A₁₀

Auftrag: `erkundung/n2n/auftrag-opus-werkzeuge-n2m-allgemein.md`. Vorsortierung, keine neuen Beweise. Wo ich einen Schluss selbst ziehe, steht „hergeleitet“; solche Schlüsse sind nur Prosa und nicht gegengelesen. Programm und Ausgabe: `erkundung/n2n/opus-werkzeuge-n2m-allgemein/` (Abschnitt 6).

## 0. Zahlen vorweg

**⟨5,2,5⟩, Länge 38** (n = 5, m = 5, e = 3, dim 𝒦 = 13, dim Q = 8, υ = 12 + l − h). Grundlage ist die Restliste aus `erkundung/n2n/opus-gegenlesung-525-rest-tv.md` §5: 10 Profile (9 bei 2 ≠ 0), aufgespalten nach Δ und γ in 24 Zustände bei Charakteristik ≠ 2 und 27 in Charakteristik 2.

| | char ≠ 2 | char = 2 |
|---|---|---|
| Zustände | 24 | 27 |
| fallen durch wörtliche oder angepasste Zahlentests | 0 | 0 |
| fallen durch den hergeleiteten Schluss ZF (§3.3) | 2 (80/Δ0, 81/Δ0; dazu der κ = 1-Zweig von 82/Δ0) | 2 |
| (a) Übertragung genügt | 0 | 0 |
| (b) Astra-Zähllemma greift voraussichtlich | 10 (52: 3, 80/Δ1: 2, 80/Δ2: 3, 81/Δ1: 2) | 10 |
| (c) Werkzeug fehlt | 12 (10: 2, 63: 3, 71: 3, 75: 1, 78: 2, 82/Δ0 κ = 2: 1) | 15 (dazu 21: 3) |

Warum kein wörtlicher Test etwas ausschließt: In ⟨5,2,5⟩ ist der gemeinsame Kern D überall null (s = 0). Damit haben alle Werkzeuge, die auf dem Rückkehrkern arbeiten (FR, Q, TR, Q20-hull, Eigenwerttechnik, Astra §2.1 und §5), keine Voraussetzung. Die Hülle HH verlangt ρ⁺ ≥ ⌈4·5/5⌉ = 4, und alle Restprofile haben ρ ≥ 4. Die Δ = 0-Zustände (80, 81, 82) überstehen STR, WS, ROW und AZ mit Wurzelzahl d ∈ [4, 5]. Was fällt, fällt erst durch SPEC-t mit Gleichheit und einen Faserschluss, der n ≥ 5 braucht (ZF, §3.3).

**A₁₀ (⟨3,2,10⟩, Länge 49, 2 ≠ 0).** Übersetzbar (§4.1): (v,g,d,e,h*,n,s) = (3,0,0,0,2,3,0) ↦ l = 9, s = 3, h = 7, Δ = 0, υ = 0, λ = 0. Die Probe an B₁₀ (3,0,1,0,0,4,1) ↦ l = 9, s = 4, h = 6, Δ = 1, υ = 1 geht ebenfalls auf. Die Sternzahl ist nicht Teil des A-Profils: ρ = 5 und ρ = 6 fallen durch STR, ρ = 7 (j = δ = 0) übersteht alle Tests. Danach sind FR (9 ≤ 10), Q (18 ≤ 19), Λ²X ⊗ D (9 ≤ 11), CDIM (27 = 24 + 3) und ROW (38, 11, 0) erfüllt; jeder dieser Werte ist eine schon bekannte Zahl des A-Rahmens (§4.3). **Kein Ausschluss.** SPEC-t ist bei n = 3 leer (Lücke stets 0), ZF greift nicht.

## 1. Werkzeugtabelle für allgemeines n

Rahmen ⟨n,2,m⟩ bei Länge r = (n+2)m + e: dim 𝒦 = 2m + e, dim Q = m + e, l ≤ m + e, λ = m + e − l, dim R_z = m + l, dim ℒ = (n−1)m − l, υ = (n−1)e + l − h = Δ + η₁ + η₂. Sterne f_1, …, f_{n−1}, U = Y/D, s = dim D, j = m − s − ρ. Bei n = 4, e = 2 ergeben sich die Formeln der Quellen (Selbstprobe in Abschnitt 6).

Spalte „n = 4 geht ein“: die Stelle, an der der Beweis in der Quelle die Zahl 4 benutzt. Spalten n = 3 und n = 5: **W** wörtlich, **A** angepasst (Anpassung genannt), **–** gar nicht.

| Werkzeug (Register, Nachtrag 16.12.2026) | Form für allgemeines n | wo n = 4 eingeht | n = 3 | n = 5 |
|---|---|---|---|---|
| Wurzel-Starrheit WS1–WS3 (A9-1 §3, A8-1 §3.2) | WS1: dim T + (n−1)c ≤ m. WS3: nρ ≥ (n−1)m + δ + [j > 0]. STR: (n−1)m − l < (n−1)d ≤ (n−1)(ρ − δ) | drei Ergänzungsrichtungen (n − 1 = 3 Sterne) in WS1; Faktor 4 in WS3 ist n | A: zwei Ergänzungsrichtungen, 3ρ ≥ 2m + δ + [j > 0] | A: vier Richtungen, 5ρ ≥ 4m + δ + [j > 0] |
| Q20/Q10 ohne Sättigung, WEDGE char 2 (A9-1 §4.1) | C(n+1,2)·s ≤ m + l für Sym²X ⊗ D; FR: n·s ≤ m | dim Sym²X = 10 = C(5,2); WEDGE in char 2 trennt höchstens zwei Quadratterme, also nur s ≤ 2 | A: dim Sym²X = 6; char 2 wie bei n = 4 nur für s ≤ 2 | A: dim Sym²X = 15 |
| Kommutationsdimension CDIM (A9-1 §4.2) | dim 𝒞 = (n−1)m + h; Kern X ⊗ Sym²X ⊗ D → Sym³X ⊗ D hat Dimension (n·C(n+1,2) − C(n+2,3))·s; Volle Ausfüllung bei C(n+1,2)s = m + l | Zahl 3m + h (n − 1 = 3); Randfall m + l = 20 | A: 2m + h, Kern 8s | A: 4m + h, Kern 40s |
| Klein-Quadrik (Kern ohne zerlegbaren Bivektor) | Unterraum von Λ²kⁿ ohne zerlegbare Vektoren hat Dimension ≤ C(n−2,2); daraus Rang ≥ 2n − 3 | **nur n = 4**: Λ²k⁴ mit der Pfaff-Form, Klein-Quadrik als Hyperfläche | – : jeder Bivektor in Λ²k³ ist zerlegbar; Aussage leer, an ihre Stelle tritt „dim Λ²X = 3 externe Kommutationen“ (§4.3) | A: Zerlegbarkeit = Rang ≤ 2, Grassmann-Varietät Gr(2,5) der Kodimension 3, Schranke Rang ≥ 7 (hergeleitet, nur Zählung) |
| Zeilenzählung SC/ROW (A8-1 §6) | n_S ≥ 2(m + l), n_M ≥ (n−1)m − l, Überschuss λ | nur in (n−1)m − l | W | W |
| Konstante Hülle HH/HH9 (A8-2 §5.1, Opus m = 9) | ρ⁺ ≥ ⌈(n−1)m/n⌉, mit δ: nρ⁺ ≥ (n−1)m + δ⁺; Zuwachs e ≤ dim 𝔊 − g (CT) | Faktor n; CT n-frei | A | A (in ⟨5,2,5⟩ ohne Wirkung, ρ ≥ 4) |
| Gleichheitsfall GL | über Gr(2,n) n-frei formuliert | die Folgerung braucht „Paar = Cauchy-Schwarz-Scheibe“, das nutzt dim X = 4 | A: Paar ist ganz X* bis auf Gerade, Folgerung ändert sich | – (Folgerung nicht übertragen; Formulierung W) |
| Kein konstanter Zweikern KZ | — | m = 9-spezifische Zählung (n = 4) | – | – |
| Quadratische Injektivität auf Scheibe QZ unter AZ (A8-2 §5.2) | dim K_{Z*} = C(n+1,2) − C(n−a+1,2), dim R_{Z*} ≥ 2 dim K; AZ: l − ρ = 0 ⇒ (n−1)m − l ≤ d, l − ρ = 1 ⇒ ≤ 2d | Zahlen 10, 6, 3; Zweierscheibe | A | A |
| Ankertransport TR, Q20-hull (A9-2 §§5.2–5.3, Antigravity §1) | TR n-frei bei j = 0; Q20-hull braucht E: X ⊗ C ≅ Y, also n·dim C = m | Q20 = Sym²X ⊗ C mit dim 10 | A: Sym²X 6-dim, m durch 3 teilbar | A: 15-dim, m durch 5 teilbar; in ⟨5,2,5⟩ ohne Voraussetzung (s = 0) |
| Teilkern-Träger SPEC-t (Antigravity §1) | dim(R_z ∩ W ⊗ K) ≥ l − ρ für W ∈ Gr(n−2, X*), K ∈ Gr(t, Y*) mit l − ρ ≤ (n−2)t; Gleichheit ⇒ W ⊗ K ⊆ R_z | W ist eine Ebene (n − 2 = 2) | A: W ist eine Gerade; die Aussage sagt dann nur, dass jede Faser t-dimensional ist (Lücke stets 0, kein Zusatzwissen) | A: W dreidimensional; zwei generische W schneiden sich (3 + 3 > 5), das trägt ZF (§3.3) |
| Scheibenlemma SJ, Folgerung PR (Opus Runde 2 §3) | PR: (n − 2)·dim J ≤ l − ρ; auf einer Scheibe der Dimension p: (p − 2)·dim J ≤ l_Z − ρ_Z; J₀ = Y₀^⊥ (Y₀ Komponentenraum von ℒ_Z) | Scheibe dim 2 und Faktor 2 = n − 2 | A: (n−2) = 1, PR: dim J ≤ l − ρ | A: 3·dim J ≤ l − ρ |
| Eigenwerttechnik, WZ (Antigravity konstant §2, Opus Runde 3 §2) | vertauschbare Sterne bei s = 1, Y* ≅ X | s = 1 und Q10 = Sym²X; Gleichheit l − ρ = 2t | A (s = 1 nötig) | – in ⟨5,2,5⟩ (s = 0); sonst A |
| Bewegte Zusatzzeile, Zähllemma (Astra §§2, 4, 5) | §4.1 Zähllemma n-frei: P_{v,x} = 0 ⇒ g ≤ d, dim P_{v,x} ≤ 1 ⇒ g ≤ 2d. §2.1 braucht s = 2, §5 braucht s = 1 | §2.1/§5 über die Kerndimension, nicht über n | §4.1 W; §2.1, §5 A | §4.1 W; §2.1, §5 – in ⟨5,2,5⟩ |
| Δ = 0 ⇒ R_z konstant (Punktklassen) | n-frei | — | W | W |
| e ≤ 2 bei Δ = 1, γ = 0 (Opus m = 9) | n-frei | — | W | W |
| (S3) aus 525-Moonshot | h ≥ (n−2)ρ + δ + rk H_C | ersetzt bei n ≥ 5 den h-Teil von SPEC-t | – | W (Quelle ist schon n = 5) |

Kurz: Für n = 5 ist die Tabelle bis auf Klein-Quadrik, GL-Folgerung und KZ eine Umrechnung von Faktoren. Für n = 3 werden die drei Werkzeuge, die von der Dimension von W, Λ²X oder der Zweierscheibe leben (SPEC-t, Klein, SJ/PR), trivial oder leer.

## 2. ⟨5,2,5⟩ je Zustand

### 2.1 Auswertung

Spalten wie in der Gegenlesung §5. Zweige nach κ (Anzahl der Zeilen, in denen die Hülle sich bewegt) und t_H aus der Gegenlesung und `chatgpt-moonshot-525.md` §§2–3. t ist die Teilkernzahl für SPEC-t, „Lücke“ ist (n−2)t − (l − ρ).

| ID | Gruppe | (ρ,l,h,δ) | Δ, γ | κ, t | Lücke | Ergebnis | Klasse |
|---|---|---|---|---|---|---|---|
| 10 | T2 | (4,4,14,2) | Δ2, γ0–1 | κ0, t0 | 0 | keine Zusatzzeile, q = l − ρ = 0 | c |
| 21 | T1 | (4,5,15,1) | Δ2, γ0–2 | κ1, t1 | 2 | nur char 2, (INS) | c |
| 52 | T2 | (4,7,17,2) | Δ2, γ0–2 | κ1, t1 | 0 | SPEC-t-Gleichheit | b |
| 63 | T1 | (4,8,18,1) | Δ2, γ0–2 | κ2, t ≥ 2 | 2 | — | c |
| 71 | V | (5,5,15,0) | Δ2, γ0–2 | κ0, t0 | 0 | q = 0 | c |
| 75 | V | (5,6,17,0) | Δ1, γ0 | κ1, t1 | 2 | dim R⁺ = 13 | c |
| 78 | V | (5,7,18,0) | Δ1, γ0–1 | κ1, t1 | 1 | Hyperebenenfall | c |
| 80 | V | (5,8,18,0) | Δ0 | κ1, t1 | 0 | ZF: g = 12 > d ≤ 4 | fällt |
| 80 | V | (5,8,18,0) | Δ1, γ0–1 | κ1, t1 | 0 | SPEC-t-Gleichheit, R bewegt | b |
| 80 | V | (5,8,18,0) | Δ2, γ0–2 | κ1, t1 | 0 | wie oben | b |
| 81 | V | (5,8,19,0) | Δ0 | κ1, t1 | 0 | ZF | fällt |
| 81 | V | (5,8,19,0) | Δ1, γ0–1 | κ1, t1 | 0 | SPEC-t-Gleichheit, R bewegt | b |
| 82 | V | (5,8,20,0) | Δ0 | κ1, t1 / κ2, t ≥ 2 | 0 / 3 | κ1-Zweig fällt durch ZF, κ2-Zweig (t_H = 5, c = 0) bleibt | c |

Für alle Δ = 0-Zustände (80, 81, 82) liefern STR, SV und WS d ∈ [4, 5] ohne Widerspruch, AZ wirkt nicht (l − ρ = 3), ROW gibt (n_S, n_M, Überschuss) = (26, 12, 0).

### 2.2 Klassen

- **(a) Übertragung.** Kein Zustand. Jede wörtliche oder angepasste Fassung hat in ⟨5,2,5⟩ entweder keine Voraussetzung (s = 0) oder ist erfüllt.
- **(b) Astra-Lemma greift voraussichtlich.** Die Zustände mit SPEC-t-Gleichheit (Lücke 0, t = 1) und bewegtem R_z: 52 (alle γ), 80/Δ1, 80/Δ2, 81/Δ1. Begründung in §3.4. Es bleibt eine Schranke für den Zuwachs der Hülle zu zeigen; dann ist es das Zähllemma Astra §4.1/§4.2 auf der Hülle.
- **(c) Werkzeug fehlt.**
  - 10, 71 (q = l − ρ = 0, keine Zusatzzeile): Das Zähllemma auf der Hülle bräuchte e ≤ 1; bekannt ist nur e ≤ 2 bei Δ = 1, γ = 0 und nichts für Δ = 2.
  - 75 (Lücke 2), 21 (Lücke 2, char 2): SPEC-t ohne Gleichheit gibt keinen Träger W ⊗ K in R.
  - 78 (Lücke 1): G = W₀ ⊗ K nur auf einer Hyperebene; eine Fassung von SPEC-t für l − ρ = (n−2)t − 1 fehlt.
  - 63, 82/κ2: zwei bewegte Zeilen; kein Werkzeug des Blocks behandelt κ = 2.

## 3. Formen der Tests und Herleitungen

### 3.1 Wörtlich oder angepasst übernommen

STR, WS1–WS3, FR, Q, CDIM, C-Vollausfüllung, Klein-Rang, ROW, HH, AZ, SPEC-t-Lücke: Formen wie in der Tabelle in Abschnitt 1. Bei n = 4 stimmen die Formeln des Programms auf allen 307 Restprofilen von m = 6 bis 9 mit `opus-vorsortierung-4m-m6-m7/vorsortierung.py` überein (Abschnitt 6, Zeile 1 der Ausgabe). Das prüft die Umrechnung, nicht die Werkzeuge.

### 3.2 Teilkernzahl t

t aus κ wie in der Gegenlesung: κ = 0 ⇒ t = 0; κ = 1 ⇒ die bewegten Zeilen haben eine gemeinsame Zeile λ₀ (Rang-eins-Fall), t = 1 exakt; κ = 2 ⇒ t ≥ 2 nur als Schranke. Bei κ = 2 nennt das Programm deshalb keine Gleichheit.

### 3.3 ZF: Faserschluss bei konstantem R (hergeleitet)

Voraussetzungen: n ≥ 5, Δ = 0 (R konstant), κ = 1 (t = 1) und SPEC-t-Gleichheit l − ρ = (n−2)·1. In ⟨5,2,5⟩: l − ρ = 3 = 3·1 bei 80, 81, 82 (ρ = 5, l = 8).

1. SPEC-t mit Gleichheit: Für das generische W ∈ Gr(3, X*) ist G_W = R ∩ (W ⊗ Y*) dreidimensional und gleich W ⊗ K_W mit dim K_W = 1.
2. Faser: Für p ∈ W ist F_p = {b ∈ Y* : p ⊗ b ∈ R} ⊇ K_W, und F_p hängt nicht von W ab. Für generisches p ist F_p eindimensional (sonst wäre G_W größer). Zwei generische W treffen sich in X* (3 + 3 > 5), also stimmen K_W und K_{W'} überein; über die zusammenhängende Familie ist K = kβ konstant. Damit X* ⊗ β ⊆ R, und β liegt über k, weil R konstant ist.
3. PR: (n−2)·dim J ≤ l − ρ ergibt 3 ≤ 3, verträglich.
4. Auf H = β^⊥ (dim 4): P = R|_{X⊗H} hat Dimension 8, ℒ ⊆ X ⊗ H hat Dimension (n−1)m − l = 12. Für Lifts gilt P_{v,x} = 0, weil die Differenz zu φ ⊗ β in W ⊗ β liegt. Die Wurzeln p_t ⊗ d_t in P mit ihren Klassen C_t ⊗ d_t spannen ℒ*, also g = 12.
5. Zähllemma Astra §4.1 (n-frei, Kern 0): g ≤ d ≤ dim H = 4. Widerspruch 12 > 4.

Das trifft 80/Δ0, 81/Δ0 und den κ = 1-Zweig von 82/Δ0. Bei n = 4 treffen sich zwei generische Ebenen in X* nicht; dort ginge der Schluss nur über Ketten, das habe ich nicht verfolgt. Bei n = 3 sind die W Geraden, der Schluss entfällt. **Prüfbedarf:** Schritt 2 (Unabhängigkeit von F_p von W und Generik von p in W ∩ W') und Schritt 4 (P_{v,x} = 0) sind die Stellen, an denen eine Gegenlesung ansetzen sollte.

### 3.4 Gruppe (b): Hüllenroute (hergeleitet, unvollständig)

Bei Δ ≥ 1 mit SPEC-t-Gleichheit liefert Schritt 2 aus §3.3 punktweise X* ⊗ β_z ⊆ R_z, mit β_z möglicherweise von z abhängig. Schreibe β_z = Σ z^i β_i, B' = span β_i, b' = dim B'. Auf der Hülle R⁺ gilt X* ⊗ B' ⊆ R⁺, und die Rechnung aus §3.3 gibt dim P_{v,x} ≤ 3 + e − 3b' sowie g = 12 − e (bei l = 8), d ≤ 5 − b'.

- b' ≥ 2 und e ≤ 2: Widerspruch nach dem Zähllemma.
- b' = 1: e ≤ 1 fällt; e = 2 bleibt offen. Hier ist das Zähllemma in der Fassung Astra §4.2 (Kerndimension 1, g ≤ 2d) auf die Hülle anzuwenden, oder e ≤ 1 zu zeigen.

52 (l = 7, g = 13 − e) verläuft ebenso mit um eins verschobenen Zahlen. Deshalb (b): das Werkzeug existiert, die Anpassung an die Hülle fehlt.

## 4. A₁₀

### 4.1 Übersetzung in die Normalform

Lesestellen: `erkundung/char2-allgemein/chatgpt-a10-hilfstensor.md` §§0–7, `chatgpt-restprofile-9-11.md` §0, `chatgpt-a10-chart-landkarte.md` §§0–1.

Der A-Rahmen arbeitet mit a = (1, a₁, a₂) = q_X, b = (b₀, b₁, b₂) als Ableitungsrichtung und c_i = b_i − a_i b₀ = q̇. Wörterbuch:

| A-Rahmen | Normalform |
|---|---|
| bewegte Zeilen Ω, statische Zeilen Y | ROW: n_M, n_S |
| J = b(Y) (dim m) | Y |
| H = D, n_A | D, s = n_A |
| W = D₁, s_A | D₁ |
| S = AJ = P (dim m + l) | R (dim m + l) |
| C = A𝒦 | 𝒞 |
| g | λ |
| d (A-Profil) | Δ |
| J³₀ ≅ ℒ (dim 2m − l) | ℒ |
| h* = (2m − l) − (3n_A − s_A) | — |
| h = m − s (n = 3) | h |

A₁₀ (3,0,0,0,2,3,0) ↦ l = 9, s = 3, h = 7, Δ = 0, υ = 0, λ = 0. B₁₀ (3,0,1,0,0,4,1) ↦ l = 9, s = 4, h = 6, Δ = 1, υ = 1. Das Programm prüft sechs Verträglichkeiten (v, h*, x, υ ≥ Δ, dim S, dim C); alle gehen auf. Eine Bruchstelle der Übersetzung habe ich nicht gefunden.

### 4.2 Sternzahl

ρ ist nicht Teil des A-Profils. Aus L = f₁(U) + f₂(U) folgt 2ρ ≥ l = 9, also ρ ≥ 5; δ = m − s − ρ.

| ρ | j = δ | STR (n−1)m − l = 11 < 2d ≤ 2(ρ − δ) | Ergebnis |
|---|---|---|---|
| 5 | 2 | 11 < 2d ≤ 6 | fällt |
| 6 | 1 | 11 < 2d ≤ 10 | fällt |
| 7 | 0 | d ∈ {6, 7} | übersteht |

Also ρ = 7, j = δ = 0. Im A-Rahmen heißt das H_λ = H (der Stern trifft den Kern nicht). Ob das dort schon bekannt ist, habe ich nicht gefunden; es ist kurz zu prüfen.

### 4.3 Tests bei ρ = 7

| Test | Wert | Gegenstück im A-Rahmen |
|---|---|---|
| FR: n·s ≤ m | 9 ≤ 10 | dim HP₁ = 9 |
| Q: dim Sym²X ⊗ D ≤ m + l | 18 ≤ 19, nicht voll (Lücke 1) | L = dim HP₂ = 18 bei 2 ≠ 0; der C40/BEXT-Randfall tritt nicht auf |
| Λ²X ⊗ D in der Syzygie | 9 ≤ 11 | h* = 2 |
| CDIM | dim 𝒞 = 27 = 24 (Kern Θ) + 3 | „kubische Sättigung“ des Hilfstensor-Berichts; die 3 = dim Λ²X externen Kommutationen ersetzen das Klein-Argument |
| ROW | (38, 11, 0) | \|Y\| = 38, \|Ω\| = 11 |
| SC-Klasse | Blockraum dim 19 | dieselbe Zahl |
| SPEC-t, AZ, ZF | ohne Wirkung (n = 3, l − ρ = 2) | — |

**Kein Ausschluss.** Jeder Test landet auf einer Zahl, die der A-Rahmen schon hat. Der A-Rahmen mit den Chart-Werkzeugen ist für A₁₀ weiter als der ⟨4,2,m⟩-Block.

## 5. Empfehlung

**⟨5,2,5⟩: ja, in zwei kleinen Paketen.**

1. **Gegenlesung ZF** (§3.3). Kurz, ein Prüfer oder ein Fremdmodell. Gegenstand: Schritte 2 und 4. Hält sie, fallen 80/Δ0, 81/Δ0 und der κ = 1-Zweig von 82/Δ0.
2. **Hüllenroute für (b)** (§3.4): β konstant zeigen oder die Zuwachsschranke e ≤ 1 bei b' = 1, sonst Zähllemma Astra §4.2 auf der Hülle. Zuschnitt: ein Auftrag für 52, 80/Δ1, 80/Δ2, 81/Δ1 zusammen; passend für Codex/Astra (das Zähllemma stammt von dort) oder ChatGPT. Bei Erfolg fallen 52, 80 und 81 ganz.

Danach bleiben 10, 63, 71, 75, 78, 82/κ2 (und 21 in char 2). Diese Gruppe (c) würde ich nicht in dasselbe Paket nehmen: Es fehlen drei verschiedene Werkzeuge (Hüllenschranke e ≤ 1 bei q = 0; SPEC-t mit Lücke ≥ 1; κ = 2).

**A₁₀: kein Angriff aus diesem Block.** Die Übersetzung trägt, gibt aber nur bekannte Zahlen zurück. Lohnend ist höchstens eine kurze Rückfrage an den A-Rahmen, ob ρ = 7 (H_λ = H) dort schon steht. Weitere Arbeit an A₁₀ gehört zu den Chart-Werkzeugen unter `erkundung/char2-allgemein/`.

## 6. Programm

Ordner `erkundung/n2n/opus-werkzeuge-n2m-allgemein/`:

- `werkzeuge_n.py`: Zahlentests in n-allgemeiner Form, Selbstprobe bei n = 4 gegen `opus-vorsortierung-4m-m6-m7/vorsortierung.py` (nur gelesen, nicht geändert), ⟨5,2,5⟩ je Zustand und Zweig, A₁₀-Übersetzung mit Probe an B₁₀.
- `ausgabe.txt`: vollständige Ausgabe.

Aufruf im Ordner:

```bash
python3 -I werkzeuge_n.py > ausgabe.txt
```

Laufzeit unter einer Sekunde. Ausgabe (Auszug; vollständig in `ausgabe.txt`):

```
selfcheck n = 4, m = 6..9: 307 profiles, Delta = 0 tests (STR, WS, Q, AZ) identical with vorsortierung.py: True
selfcheck n = 4: Klein rank 5, C40 = 40, CDIM(m=9,h=17) = 3m + h = 44: True
...
states, char != 2: 24, falling: 2, open: 22
states, char  = 2: 27, falling: 2, open: 25
  [any] b: 10 states: 52/D2g0, 52/D2g1, 52/D2g2, 80/D1g0, 80/D1g1, 80/D2g0, 80/D2g1, 80/D2g2, 81/D1g0, 81/D1g1
  [any] c: 12 states: 10/D2g0, 10/D2g1, 63/D2g0, 63/D2g1, 63/D2g2, 71/D2g0, 71/D2g1, 71/D2g2, 75/D1g0, 78/D1g0, 78/D1g1, 82/D0g0
  [any] falls: 2 states: 80/D0g0, 81/D0g0
  [char2] c: 3 states: 21/D2g0, 21/D2g1, 21/D2g2
...
A10 (v,g,d,e,h*,n,s)=(3, 0, 0, 0, 2, 3, 0) -> l=9, s=3, h=7, Delta=0, upsilon=0, lambda=0;  consistency {... all True}
    rho=5: ... failing: ['STR((n-1)m-l=11 < 2d <= 6)']
    rho=6: ... failing: ['STR((n-1)m-l=11 < 2d <= 10)']
    rho=7: P=(7, 9, 7, 0, 3), j=0; STR/SV/WS: d in [6,7]; failing: none
```

Das Programm zieht keine Schlüsse selbst. Die Klassen (b)/(c) und ZF setzen die Herleitungen aus §§3.3–3.4 als Regeln um; stimmen diese nicht, stimmen auch die Klassen nicht.

## 7. Lesestand, Quellen, Verbrauch

Lesestand: `main` bei `72ab12e3c7da994ac3573c2164a1c1c3ea50bb3b` (Merge von Justus42/matmul-rank-n2m#1344). Die Auftragsdatei kam mit Commit `5ef139c` auf `main`.

Gelesen: `CLAUDE.md`; der Auftrag; `erkundung/werkzeugregister.md` (Abschnitt A, Nachtrag 16.12.2026); unter `erkundung/n2n/`: `opus-vorsortierung-4m-m6-m7.md` mit Programm, `opus-restlisten-4m-klein-programme/restlisten.py`, `opus-gegenlesung-familie-4m-programme/zaehlung.py`, `begleitchat-lesenotiz-525.md`, `chatgpt-525-werkzeuge.md`, `opus-gegenlesung-525-rest-tv.md`, `chatgpt-525-rest-v.md` §§2.2–2.4, `chatgpt-525-rest-t.md` §3.1, `chatgpt-moonshot-525.md` §§2–3, `chatgpt-4m-paket-a9-1.md` §§1–4, `chatgpt-4m-paket-a8-1.md` §6, `chatgpt-4m-paket-a8-2.md` §5.2, `antigravity-rest-4m-m8.md` §1, `opus-rest-4m-runde2.md` §3, `codex-astra-rest-4m.md` §§2, 4, 5, `opus-rest-4m-m9.md` §§2–3; unter `erkundung/char2-allgemein/`: `chatgpt-a10-hilfstensor.md` §§0–7, `chatgpt-restprofile-9-11.md` §0, `chatgpt-a10-chart-landkarte.md` §§0–1. `versuche/` durchgesehen; einschlägig nur die V-R4M-Dateien zur Hülle und zur Eigenwerttechnik, zu ⟨5,2,5⟩ und A₁₀ liegt dort nichts.

Nicht gelesen: `antigravity-rest-4m-m8-konstant.md` §2 und `chatgpt-4m-paket-a9-2.md` im Einzelnen (nur über das Register und Antigravity §1); `chatgpt-525-rest-t.md` und `chatgpt-525-rest-v.md` nicht vollständig.

Verbrauch: keine Subagenten, keine Fremdmodell-Anfragen, ein Rechenblock unter einer Sekunde. Geändert sind nur dieser Bericht und der Programmordner; `versuche/` und das Register sind unverändert.
