Außerhalb der Stufen, ungeprüft, kein Status.

# astra-sechzehner · Zwei generische Farben und die Gruppenpaarung

| Aussage | Belegart |
|---|---|
| V1′ und damit V1 gelten, sobald der Rangverlust Δ beim Schnitt zweier generischer Pfadräume höchstens eins ist. Insbesondere reicht θ ≤ 1, unabhängig von m und k. | hergeleitet §§1–2 |
| Mit dem unten definierten a gilt Δ ≤ a und 2λ ≤ b + a − Δ. Für Δ ≤ 1 folgt 2h* ≥ b − a + Δ. | hergeleitet §3 |
| Bei a = Δ = 1 und b ≥ 1 entfällt h* = 0. Bei b ≥ 3 entfällt auch h* = 1. | hergeleitet §3 |
| Schon bei θ = 2 können V1′, V1 und V2 am selben binären Verfahren scheitern. Der Zeuge hat unabhängige Produkte, m = 6 und r = 58. | nachgerechnet und hergeleitet §4 |
| Aus r = 5m − 1 folgt m ≥ 16. Auch V-h in voller Allgemeinheit bleibt offen. | vermutet |

## 1. Räume und zwei Schranken (hergeleitet)

Übernommen ist die Notation aus [Opus](claude/opus-vh-ersparnis-eins.md) und [Fable](claude/fable-sechzehner-eins.md) §8, mit s als Unbestimmter. Die folgenden Argumente benötigen keine Ränge kleinerer Breiten und keine Fallanalysen.

Schreibe die Spalten von A als p,q und die von R = BᵀJ als u,v, wobei J vertauscht. Stellenindizes i sind meist unterdrückt. Die drei Paare (P_c,U_c) sind (p,u), (q,v), (p+q,u+v). Setze z_c = P_c U_cᵀ, V = Spann der Tripel z, D_c deren Projektionsräume und V₀ = Σ D_c. Ω besteht aus den Stellen mit unabhängigen p,q. Es sei θ = Σ dim D_c − dim V.

Über F₂(s,t) mit unabhängigen s,t sei D(s) der Spann der (p+s q)(u+s v)ᵀ, also das Bild von V mit Gewichten (1+s,s+s²,s). Setze S(s) = D(s)⊥ für das Eintragsskalarprodukt und

Δ = dim D(t) − dim(D(t) ∩ D(s)) = dim(S(s)+S(t)) − dim S(s).

Damit gilt Δ ≤ e₀ = dim V₀ − dim D(s). Auch Δ ≤ θ gilt direkt. Im Produkt der D_c haben die mit den beiden Gewichtstripeln skalierten Kopien von V dieselbe Kodimension θ. Die Summenabbildung auf V₀ erhöht den Dimensionszuwachs beim Hinzufügen der zweiten Kopie nicht.

Ein Transporter G über F₂(s) erfüllt G(u+s v) ∈ Spann(p+s q) an jeder Stelle. Auf Ω schreibe den Faktor als γ und setze E = Gv + γq. Dann

Gu = γp + sE,   Gv = γq + E.

Für jede Richtung w ist [w]×G mit [w]×z = w × z in S(s). Kos sei der Spann dieser Matrizen für alle w,G und h* seine Kodimension in S(s). Auswertung auf den Erzeugern von D(t) an Ω ergibt

⟨[w]×G, (p+t q)(u+t v)ᵀ⟩ = (s+t) w · ((p+t q) × E).

**Folge.** Für jedes G haben die Vektoren (p+t q) × E auf Ω zusammen Rang höchstens Δ. Denn die Auswertung von S(s) auf ganz D(t) hat Rang Δ. Hier bleibt G beim Wechsel der Testfarbe fest.

## 2. Rang höchstens eins erzwingt V1′ (hergeleitet)

Λ besteht aus den binären x auf Ω mit Σ x_i U_c(i) = 0 in jeder Gruppe (P,c), also bei festem P_c = P. Setze α_c(P) = Σ x_i γ_i in derselben Gruppe. Anwendung von G gibt

α_c(P) P = d_c Σ x_i E_i,   (d₁,d₂,d₃) = (s,1,1+s).

Es genügt, binäre x zu behandeln. Alles setzt sich linear fort. Wir zeigen α_c(P) = 0 für alle Gruppen, sobald der Rang aus §1 für dieses G höchstens eins ist.

Jede Stelle mit E ≠ 0 liefert ein von null verschiedenes Vektorpolynom L(t) = p × E + t(q × E), da p,q unabhängig sind. Gibt es keine solche Stelle, folgt die Aussage sofort. Sonst sind alle diese Polynome über F₂(s,t) proportional.

* Hat eines zwei unabhängige Koeffizienten, so ist jedes E_i orthogonal zu beiden Koeffizienten, da es sein eigenes L_i(t) und damit auch dieses L(t) annulliert. Alle Fehler liegen in einer festen eindimensionalen Richtung. Pro Farbe kann α also nur an höchstens einem binären Punkt ungleich null sein.
* Andernfalls haben alle nicht verschwindenden Polynome dieselbe konstante Richtung n über F₂(s). Abhängigkeit von p × E und q × E bedeutet E ∈ Spann(p,q). Somit ist n proportional zu p × q und alle Fehlerstellen liegen auf derselben binären Fano-Geraden n⊥. Pro Farbe ist α auf ihre drei Punkte beschränkt.

Für den Abschluss summiere Σ x_i γ_i (p+s q)(p+s q)ᵀ = 0. Dies folgt durch Anwendung von G auf den rechten Faktor der Pfadrelation, die ihrerseits aus den drei Gruppengleichungen folgt. Auf der Diagonalen steht Σ x_i γ_i(p+s²q) = 0 wegen der binären Punkte. Nach den Gruppengleichungen ist das (s+s²) Σ x_i E_i. Also verschwindet Σ_P α_c(P)P in jeder Farbe.

Im ersten Fall ist damit alles null. Im zweiten Fall sind die drei Werte je Farbe gleich, da die einzige Relation der Geraden die Summe ihrer Punkte ist. Ihr gemeinsamer Wert ist in jeder Farbe B = Σ x_i γ_i. Die obige Matrixgleichung wird mit den drei Pfadgewichten zu

0 = (1+s+s²) B (abᵀ+baᵀ),

wobei a,b zwei verschiedene Punkte der Geraden sind. Damit ist B = 0. Das ergibt V1′.

Setze N(x) = Σ x_i p_i v_iᵀ. Die Farbgleichungen geben auch N(x) = Σ x_i q_i u_iᵀ. Aus α = 0 folgen Σ x_i γ_i p_i q_iᵀ symmetrisch (expandieren der dritten Farbe) und Σ x_i p_i E_iᵀ = 0. Folglich ist N(x)Gᵀ symmetrisch, also ⟨[w]×G,N(x)⟩ = 0. Das ist V1 für alle G bei Δ ≤ 1.

## 3. Der bewegliche Kern (hergeleitet)

Vorausgesetzt sind unabhängige Produkte eines Verfahrens. Setze b = dim Λ, L = Spann der Ausgabematrizen C_i für i ∈ Ω und a = dim L − dim S(s). Alle Dimensionen nach Körpererweiterung. Schreibe λ für die Dimension des Kerns auf Λ der Paarung mit S(s) über N und τ für den Rang der Paarung mit Kos.

Zur Begründung der Identifikation mit Opus' Größen sei M_i = A_iᵀ Y R_i für Y ∈ S(s). Dann M_i(1,s)ᵀ = μ_i(s,1)ᵀ, da die quadratische Auswertung null ist. Bei Linksrang eins ist μ_i = 0, da der Bildraum von A_iᵀ binär ist. Die Brent-Identität Σ (M_i J)_{ab} C_i = δ_{ab}Y gibt Y = Σ μ_i C_i durch die zweite Zeile nach Multiplikation mit (s,1)ᵀ. Ferner ist μ_i = (M_i)₁₂ + (M_i)₁₁/s, also Σ x_i μ_i = ⟨Y,N(x)⟩. Damit liegt S(s)+S(t) in L und Δ ≤ a.

Die Abbildung Λ → L* über N ist injektiv. Tatsächlich hat die Summe der Produkte mit Koeffizienten x die vier Blöcke Σ x_i (p_i,q_i) ⊗ (v_i,u_i) mit N(x) auf der Diagonalen und null sonst. Brent stellt genau diesen Tensor mit den Koeffizienten ⟨C_i,N(x)⟩ dar. Unabhängigkeit erzwingt Gleichheit mit x, außerhalb Ω mit null fortgesetzt.

Die beiden Kerne zu s und t haben jeweils Dimension λ, ihr Schnitt mindestens 2λ − b. Er injiziert in den Annullator von S(s)+S(t) in L*, also

**2λ − b ≤ a − Δ.**

Eine einzelne binäre Relation, die S(s) annulliert, annulliert auch S(t). Das gilt nicht automatisch für eine von s abhängige Relation. Genau deshalb steht links die Schnittschranke. Insbesondere gibt es bei a = Δ keinen nichttrivialen binären Kernvektor.

Wegen b − λ ≤ h* + τ folgt **2(h* + τ) ≥ b − a + Δ**. Für Δ ≤ 1 fällt τ weg. Bei a = Δ = 1 folgt h* ≥ ⌈b/2⌉. Bei a = 1 ist Δ = 1 bereits dann garantiert, wenn D(s) nicht konstant ist. Denn D(s) = D(t) würde durch Koeffizientenvergleich in t alle drei z_c jeder Stelle in D(s) bringen, also D(s) = V₀ über dem Funktionenkörper.

**Grenze für das Ziel.** Selbst a = Δ = 1 und b = 2 lassen h* = 1 zu. Bei Δ ≥ 2 fehlt zudem eine Schranke für τ unter der Längenannahme. Weder b ≥ a − Δ + 3 noch Δ ≤ 1 wurde aus k = 1 gewonnen. Für größere h* genügte selbst V-h allein nicht zum Breitenziel. Der [Versuchseintrag](../../versuche/V-AS-astra-sechzehner.md) hält die Grenzen fest.

## 4. Schärfe und Gegenbeispiel (nachgerechnet und hergeleitet)

**Nachgerechnet.** [witness.txt](astra-sechzehner/witness.txt) enthält zeilenweise p q u v C als Dezimalzahlen. Das niedrigste Bit gehört zur ersten Koordinate, C ist zeilenweise mit sechs Bits je Zeile gepackt. B hat Zeilen vᵀ,uᵀ. Der [Prüfer](astra-sechzehner/check.py) kontrolliert alle 18 Ausgabescheiben, Rang 58 der Produkte, C_i ≠ 0, dim V = 40, θ = 2 und die folgenden beiden Gruppenrelationen (Zeilen ab eins). Es ist k = −28.

**Herleitung der Konstruktion.** Identifiziere X mit zwei Dreierblöcken und setze G(s) = (I,sI). Für binäre a',b' und einen Dreiervektor E wähle

u = (a'p, b'p+E),   v = (a'q+E, b'q).

Dann ist G(s)(u+s v) = (a'+s b')(p+s q) identisch. Für die Ergänzung der ersten vierzehn Zeilen wurden Produkte dieser Form linear unabhängig hinzugefügt und die Ausgabescheiben in der Basis entwickelt. Um den Fehlerrang zu begrenzen, wurde E in Spann(e₁) zugelassen oder p,q beide in Spann(e₁,E). Im zweiten Fall wie im ersten sind p × E und q × E orthogonal zu e₁. Die Datei enthält die fertige Basis samt Ausgaben. Der Prüfer testet die Polynomidentität durch Koeffizientenvergleich.

**Nachgerechnet.** Für x auf Zeilen 1–8 und y auf Zeilen 9–14 gelten die Gruppengleichungen. Mit e_i links und f_j rechts als Standardbasisvektoren gilt

* N(x) = (e₁+e₂) f₄ᵀ,
* N(y) = e₁ f₂ᵀ + e₂ f₁ᵀ und (N(y),0,0) ∈ V.

**Hergeleitet.** Die Paarung von N(x) mit [e₃]×G(s) ist s, da G(s)f₄ = s e₁. Somit scheitern V1 und V1′. Konkret haben die ersten vier Zeilen γ = 1 und die nächsten vier γ = s. In Farbe eins hat die Gruppe p = e₂ zwei Beiträge s, in Farbe zwei hat q = e₃ einen Beitrag 1 und zweimal s, also Summe 1. Wegen §§1–2 ist Δ = 2. Die reine Pfadzugehörigkeit von N(y) gibt (1+s)N(y) ∈ D(s), somit λ ≥ 1 und V2 scheitert. Dies betrifft die allgemeinen Vermutungen in [Opus §6 und Tafel](claude/opus-vh-ersparnis-eins.md) und [Fable §8](claude/fable-sechzehner-eins.md). Die positive Ersparnis bleibt als mögliche Zusatzvoraussetzung erhalten.

**Nachgerechnet.** Aus dem Repo genügt `sh erkundung/moonshots/astra-sechzehner/run.sh`. Ein Prozess, Python 3 ohne Zusatzpakete. Der Prüfer vergleicht die Ausgabe selbst mit [reference.txt](astra-sechzehner/reference.txt). Die Gegenproben kippen ein Ausgabebit und entfernen eine Stelle aus x. Beide Fehler werden erkannt.

## 5. Lean (Einschätzung, vermutet)

Die Dimensionsformeln und die beiden endlichen Gegenproben dürften mit Rang-Nullität bzw. Bitvektoren einfach sein. Aufwendiger sind die unabhängigen Unbestimmten, der Rangvergleich nach Körpererweiterung und der Koeffizientenvergleich in §2. Für den letzten Schritt sollte man zuerst über einem beliebigen Körper der Charakteristik zwei mit Polynomen vom Grad höchstens eins arbeiten und erst später den Grundkörper F₂(s) einsetzen.
