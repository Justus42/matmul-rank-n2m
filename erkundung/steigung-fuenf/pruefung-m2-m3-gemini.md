Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: M2 (ChatGPT), M3 (Fable) und die Gemini-Einschätzungen

Begleitchat (Claude Opus 5.5), 11.12.2026. Gelesen:

- `chatgpt-m2-kreuzraum.md` (ChatGPT),
- `claude/fable-m3-stoerung.md` (Fable),
- `gemini-app-m1-m2-einschaetzung.md` (Gemini-App, zwei Teile).

Nachrechnungen mit zwei Skripten:

- `begleitchat-lp-kappe-c.py`: LP aus dem Hasse-Bericht, Anhang A, mit den abgeleiteten Hasse-Zeilen.
- `begleitchat-m2-sl2-pruefung.py`: HK5–HK8 exakt über F₁₀₁.

Keine Prüfung nach Abschnitt 5.

## 1. Kurzurteil

- **Keine neue Steigung.** M2 und M3 enden beide bei 354/73.
- **M3 (Fable)** führt die Störung auf eine einzige offene Aussage (KL_Δ) zurück. Diese enthält schon bei Δ = 0 das offene Lift-Kernlemma. M3 ist damit nicht leichter als der Moonshot im exakten Split, sondern schließt ihn ein.
  - Neu ist eine saubere Defektbilanz: Δ = 2ρ_C + δ_Y + γ.
  - Dazu die Konstante a ≤ 3, und a = 1, falls ε₁ = 0.
- **M2 (ChatGPT)** liefert eine korrekte gemeinsame Normalform und Kreuzzeilen. Diese binden das LP nicht.
- **Gemini, Teil 2:**
  - Die Kopplung ρ₁₁ ≤ r − 3m − u_A ist richtig. Sie widerlegt ChatGPTs Zahlenzeugen, doch der lässt sich ohne Steigungsgewinn reparieren.
  - Die sl₂-Beobachtung ist richtig und erklärt, warum M1 und M2 gemeinsam steckenbleiben.
- **Gemini, Teil 1:** Die Vermutung, das volle LP komme mit c ≈ 1,08–1,12 über 4,9, ist **gerechnet falsch**. Die Schwelle bleibt genau 21/20.

## 2. Kappe c im vollen LP (Geminis Vorschlag, gerechnet)

**gerechnet (Programm)** — Die Kappe |Ω| ≤ m + c·Δ_A geht als Zeile (1 − x)/5 ≤ (c − 1)(g + u + d_Ω + q) ins N0+/Hasse-LP (ohne H3?).

| c | r/m |
|---:|---:|
| ≥ 59/48 ≈ 1,2292 | 354/73 (Kappe nicht aktiv) |
| 1,20 | 4,850746 |
| 1,15 | 4,854369 |
| 1,10 | 4,866667 |
| 1,08 | 4,876923 |
| 1,05 | 4,900000 |
| 1,02 | 4,942857 |
| 1 | 5 |

- **Die Schwelle für 4,9 ist genau 21/20, wie in der Strategie (§4).**
  - Der Grund: Das LP findet Punkte mit d = 0, an denen Δ_A = 4x scharf ist. Bei c = 1,1 etwa g = q = x, u = 2x, d = 0.
  - Die Worst-Case-Herleitung ist also für das jetzige LP nicht zu pessimistisch.
  - Geminis Vermutung (1,08–1,12) trifft nicht zu.
- **Neu:** Um 354/73 überhaupt zu schlagen, reicht jede Kappe mit c < 59/48. Das ist genau Geminis effektive Konstante am m = 73-Punkt.
  - In M3-Konstanten heißt das a + b < 59/24 ≈ 2,458.
  - Fables Tabelle nennt hierfür 83/36 ≈ 2,306. Das stammt aus der Worst-Case-Formel und ist für diese Zeile zu streng.
  - Die Zeile „über 4,9 ⇔ a + b < 2,1" bleibt richtig.
- Fables Zeile D_S ≤ Δ_A ändert das LP nicht (354/73). Am Optimum ist sie locker: 42 < 48.

## 3. Fable M3

**nachgerechnet** (nur die folgenden Punkte):

- Die Schwellen 83/36 und 7/3 sowie die Werte 53/11 (a = 3, b = 0) und 101/21 (a = 3, b = 1) folgen aus der Strategieformel r/m ≥ 5 − 4(c−1)/(1+20(c−1)) mit c = (a+b)/2.
- Linkskern von R: Dimension N − 6m = Δ, weil R wegen LR = I injektiv ist.
- Abzählung des vollen Paarraums: 2(r − 3m) − |Y| = r + ℓ − 6m = Δ.
- D_S ≤ Δ an den Punkten m = 219 (108 ≤ 124) und m = 73 (42 ≤ 48). Den dritten Punkt (12 ≤ 12) habe ich nicht zugeordnet.
- (Z) mit u_HP = ρ_C ergibt Δ − 2u = ℓ₀. Das passt zu Δ_A = g + u + d_Ω + q und ℓ₀ = g + d_Ω + q − u. Gemini kommt unabhängig auf 2u_A ≤ Δ_A.
- |Y| = 2(3m − ℓ) + Δ am m = 73-Punkt: 2·87 + 48 = 222 = 354 − 132.

**nicht nachgerechnet:**

- die Operatoridentitäten (E1)–(E4),
- ρ_q ≤ ρ_C,
- die Schranke für dim V⁺,
- (M6)_Δ.

Fable selbst nennt (E4), ρ_q ≤ ρ_C und dim V⁺ als die nachzurechnenden Punkte.

**Einordnung:**

- Fable zeigt: Die Operatoridentitäten sind bei Δ > 0 stabil. (M1) und (M7) gelten exakt, (M2) bis auf Rang Δ.
- Der Verlust entsteht an der Invarianz von V² und an der Konik-Matrix ϵ.
- Das Hindernis ist aber b: (KL_Δ) h ≤ η_Δ + bΔ ist schon bei Δ = 0 das offene Kernlemma.
- Fables Hinweis „ein Verfahren mit Δ > 0 ist keine Rangstörung" ist berechtigt. Störungstheorie allein trägt nicht.
- Die vier vorgeschlagenen Messungen hängen an Verfahren mit r = 5m und Δ > 0. Die vorhandenen HK-Verfahren haben alle Δ = 0 (ChatGPT-Tabelle).
  - Ein innerer oder äußerer Basiswechsel ändert die Ränge der A_t und B_t nicht, also auch Δ nicht.
  - Solche Verfahren müssten erst gesucht werden, etwa per Flip-Graph ab HK3 und HK4.

## 4. ChatGPT M2

**nachgesehen:**

- (4) folgt direkt aus (2).
- DE = 0 aus (1), weil J spurfrei ist.
- dim S× = 2k×.
- dim(P_A ∩ P_B) = z×.
- (7), (8), M2.3 und M2.4.

**gerechnet (Programm), eigenes Skript:**

- HK5–HK8 über F₁₀₁ reproduzieren ρ×, k×, z× und ρ₁₁ der Tabelle in §2.3.
- Zusätzlich ist ρ₁₁ = ρ_{Y_A} ≤ r − 3m − u_A. Bei HK ist u_A = 0.

**Der Zahlenzeuge in §2.4** verletzt die Kopplung aus §5. Er bleibt nach Reparatur zulässig (§5).

## 5. Gemini Teil 2: drei Punkte, alle tragfähig, keiner bringt Steigung

1. **Generischer innerer Basiswechsel.**
   - Unter A_t → A_tH, B_t → H⁻¹B_t wird D zu D_M mit M = HJH⁻¹. Ein (1,1)-Term verschwindet genau bei det(Hᵀα, H⁻¹β) = 0. Für generisches H ist das nie der Fall, also z×(H) = 0.
   - **gerechnet:** HK5–HK8 mit zufälligem H ergeben z× = 0 und k× = 0, also ρ× = r − 3m. Bei der Standardbasis ist k× = 4, 4, 6, 8.
   - Ein nichtgenerisches H bei HK5 (z× = 6, k× = 3) erfüllt M2.1 mit Gleichheit.
   - Im LP ist das keine Verschärfung: k×(H) ist eine neue Unbekannte, die das LP auf 0 setzen darf.
2. **Kopplung ρ₁₁ ≤ ρ_{Y_A} ≤ r − 3m − u_A.**
   - Herleitung: im Dᵀ liegt im Relationsraum C_raw, und die Projektion auf die Y_A-Koordinaten hat als Kern U_A. Richtig.
   - Der Zeuge mit ρ₁₁ = 405 verletzt das um u_A = 58.
   - Die Reparatur ρ₁₁ = 347, τ₂₂ = 58 habe ich nachgerechnet:
     - (8): 116 ≤ 124,
     - M2.3: 232 ≤ 248,
     - M2.4: 248 ≥ 240.
   - Allgemein ergibt sich 2(u_A − k×) ≤ n₁₂ + Δ_A. Wegen 2u_A ≤ Δ_A ist das immer erfüllbar. Kein Gewinn, wie Gemini selbst sagt.
3. **sl₂-Bündel.**
   - D_M E = tr(M)·I = 0 für spurfreies M. **gerechnet** an HK für M(z), M′(z) und ein zufälliges M ∈ sl₂.
   - Nach der Definition im Hasse-Bericht (E_i(z) = A_i + zB_i, Q_z = q − zp) ist P(z) strukturell D_{M(z)}ᵀ mit M(z) = u wᵀ, u = (1, z), w ⊥ u. Ob p und q die Zeilen b₀ und b₁ sind, ist Vorzeichenkonvention.
   - M′(z) hat Determinante −1. In Charakteristik 2 ist M′(z) = I, dort spurfrei.
   - J = M₀ + M₂.

**hergeleitet (Prosa), Ergänzung des Begleitchats:**

- Die Konjugationsbahn von J liegt in der Quadrik det M = 1. Diese liegt in keiner homogenen echten abgeschlossenen Teilmenge von sl₂.
- Für generisches H ist ρ×(H) daher der generische Rang des ganzen Netzes {D_M}. Der ist mindestens rk P(z) = dim S = r − 3m − g_A.
- Also gilt **k×(generisches H) ≤ g_A**.
- Der Kreuzrest von M2 ist damit nach oben durch den Hasse-Defekt von M1 beschränkt. M2 ist an der generischen Stelle kein von M1 unabhängiger Hebel. Das erklärt, warum beide gemeinsam steckenbleiben.

**vermutet, nicht geprüft:**

- Die B-seitige Hasse-Familie läuft über dieselbe nilpotente Kurve u wᵀ. Dann wäre der gemeinsame Gegenstand von M1, M2 und M3 das Netz D: sl₂ → Hom(K^r, V).
- Interessant wäre der Rangabfall auf der Konik det M = 0 gegenüber dem generischen Rang. Erst ein Satz, der diesen Abfall nach unten mit Δ_A + Δ_B bezahlt, wäre ein neuer Hebel.
- Vorher wäre zu prüfen, ob `chatgpt-netzkorang.md` dieses Netz schon behandelt.

## 6. Gemini Teil 1: Übriges

- **m = 73-Punkt:**
  - Zwölf Nullgrößen, Δ_A = 48, |Ω| = 132, (|Ω| − m)/Δ_A = 59/48, ℓ₀ = 0: nachgesehen, stimmt.
  - Die Sättigungslesart c₁𝓑 = M̃ = c₂𝓑 bei B = D̃ = 36 = 2u_S ist plausibel. Sie folgt aber aus der LP-Lösung und ist kein Satz.
- **„M2 auf Platz 1":** durch den M2-Bericht überholt.
- **„354/73 jetzt in Lean":** schon erledigt (Paket 354/73, PR #955). Über eine Einreichung hat Justus anders entschieden.

## 7. Folgerung für die nächsten Schritte

- Das Ziel für 4,9 bleibt c < 21/20, also a + b < 2,1, auch im vollen LP.
- Am meisten Information bei geringen Kosten:
  - (a) Eine **Messung von Verfahren mit r = 5m und Δ > 0**, etwa durch Suche ab HK3/HK4. Wenn es sie gibt: ρ_C, δ_Y, γ, ε₁, h, D_S nach Fable §6.
  - (b) Eine Prosafrage zum **sl₂-Netz** (Rangabfall auf der Konik und Bezahlung durch Δ_A + Δ_B).
- Weitere einzelne LP-Zeilen aus M1 oder M2 lohnen nicht.

## 8. Gemini Teil 3 (Verknüpfung M1–M3, ⟨4,2,m⟩)

- **Verknüpfung M1–M3:** Fable hat diesen Punkt inzwischen eingeordnet (§3).
  - (M1) und (M7) gelten exakt. Der Engpass ist die Konstante b, also das Kernlemma, nicht die Störung.
  - Geminis Vorschlag, mit G die U_S-Störung zu kontrollieren, ist genau Fables offene Frage in §4: Beschränkt HG den Rang ε₁ oder die dritte Momentabbildung?
- **Zahlen:**
  - HK-Schranke für ⟨n,2,m⟩, m ≥ n: ⌈(3nm + max(n,m))/2⌉, also 33 für ⟨4,2,5⟩ und 57 für ⟨6,2,6⟩. Stimmt.
  - ⟨2,4,5⟩ mit Rang 32 über Z[1/2] (AlphaEvolve) ist im Repo belegt: `erkundung/s3-06-blind-425.md`.
  - ⟨6,2,6⟩ mit Rang 56 über Z ist nicht nachgeprüft.
- **Autopsie eines echten HK-Brechers:** die beste neue Idee in Teil 3.
  - Bilanz und Kreuzoperator gelten für jedes n, ebenso das sl₂-Netz und Fables (Z). Das AlphaEvolve-Verfahren ist damit ein vollständiges Brent-Verfahren, an dem jede nicht n = 3-spezifische Aussage bestehen muss.
  - Es hat ℓ_A − Δ_A = 8 > 7,5 = 1,5m. Es verletzt also das ⟨4,2,m⟩-Gegenstück der Kappe mit c = 1.
  - Die Messung zeigt, ob das über Δ_A > 0 oder bei Δ_A = 0 geschieht.
- **Restriktion auf ⟨3,2,5⟩:** Das ergibt Verfahren mit r > 25, also keine kurzen Verfahren.
  - Sie taugen als Testobjekte mit Δ > 0 für Identitäten wie (Z), die für jedes r gelten.
  - Für die Frage, ob (KL_Δ) bei r = 5m scharf ist, taugen sie nicht.
  - Dafür braucht es Verfahren mit r = 5m und Δ > 0, etwa per Flip-Graph.
- **Folge:** Auftrag `auftrag-claudecode-reale-verfahren.md` mit beiden Quellen (Flip-Graph bei r = 5m und AlphaEvolve ⟨4,2,5⟩).

## 9. Gemini Teil 4 (zwei Mauern, Kronecker-Breite, Warnung zum sl₂-Netz)

**gerechnet (Programm)** — Ergänzung in `begleitchat-lp-kappe-c.py`.

- **Mauer 1 stimmt:** Mit erzwungenem Δ_A = 0 liefert das LP genau 44/9 ≈ 4,8889. Über 4,9 kommt man also nur, wenn auch der exakte Split-Fall gehoben wird. Jede Strafe für Δ_A > 0 allein endet unter 44/9.
- **Leiter der Minimalindizes:** Die Formel r/m = 6 − 2(d+1)/(2d+1) bei Δ = 0 ist nachgerechnet:

  | d | r/m |
  |---:|---:|
  | 2 | 24/5 |
  | 3 | 34/7 |
  | 4 | 44/9 |
  | 5 | 54/11 ≈ 4,909 |

  - Dass d = 4 genau mit der LP-Decke bei Δ = 0 zusammenfällt, ist eine Beobachtung, kein Zusammenhang.
  - Beide Ketten haben keine gemeinsamen Variablen. Ohne Kopplung addieren sie sich nicht.
- **Kronecker-Breite bei Δ > 0** (hergeleitet, nachgerechnet):
  - Rechte Minimalindizes ≥ 2 belegen je mindestens 3 der ℓ Spalten von M^E(t). Mit Fables (M6)_Δ (X = aΔ) und 5ℓ = 6m + 5Δ − x folgt
    **x ≥ 3η + (5 − 3a)Δ − (2h₀ + h₁)**.
  - Das braucht die Konstante b nicht, ist also wirklich ein Weg am Kernlemma vorbei.
  - Es braucht aber drei offene Kontrollen: a = 1 (also ε₁ = 0), die Zahl der kurzen Blöcke 2h₀ + h₁, und Fables (M6)_Δ, das nicht nachgerechnet ist.
  - Am m = 73-Punkt (x = 18, Δ = 48, η = 0) erzwingt die Zeile 2h₀ + h₁ ≥ 78 = 1,625·Δ. Geminis Schwelle ist richtig.
- **Ertrag des Umwegs ist klein** (gerechnet):

  | Zeile x ≥ γΔ_A, γ = | r/m |
  |---:|---:|
  | 1 | 34/7 ≈ 4,8571 |
  | 2 | ≈ 4,8649 |
  | 4 | ≈ 4,8696 |

  - Nach oben begrenzt durch 44/9.
  - Er schlägt 354/73, kommt aber nicht an 4,9 heran.
- **Warnung zum sl₂-Netz: berechtigt.**
  - Der Rangabfall auf der Konik ist höchstens g_A ≤ Δ_A. Ihn gegen Δ zu bezahlen ist also trivial, und bei Δ = 0 ist er null.
  - Mein Auftrag `auftrag-chatgpt-sl2-netz.md` fragte genau danach. Ich habe ihn neu gefasst.
  - Neu ist die Frage nach der nichtgenerischen Entartung. Ein (1,1)-Term verschwindet auf der Sekante durch zwei Konikpunkte (z_A(t), z_B(t)), ein (1,2)- oder (2,1)-Term in einem Konikpunkt. Ein (2,2)-Term verschwindet nirgends.
  - Nachgesehen: Ein A_t vom Rang 2 ist injektiv und ein B_t vom Rang 2 surjektiv, daher A_tMB_t ≠ 0 für M ≠ 0.
  - Diese Anordnung ist auch bei Δ = 0 nicht trivial, und damit ein Kandidat für Mauer 1.
