Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz (Begleitchat): Ivanov, „Distinguishing fields by matrix multiplication rank“

**Quelle.** github.com/AIV5/mmfield, Commit `bc810e8e43669350aeabc5fea2554a55907694b2`. Laut der Meldung an Justus ist das die Fassung, die am 19.12.2026 bei Palomar registriert wurde. Den Registereintrag selbst hat der Begleitchat nicht eingesehen.
- **Autor:** Andrey Ivanov. Laut `formalization.yaml` hat er mit ChatGPT und Codex (GPT-6) gearbeitet.
- **Erster öffentlicher Stand:** Commit `74042ce`, Commit-Datum 17.12.2026, 00:24 (+03:00), also 16.12. um 22:24 MEZ. Wann der Commit auf GitHub hochgeladen wurde, ist nicht geprüft; die GitHub-API ist für diese Sitzung gesperrt.
- **Umfang:** 106 Lean-Dateien unter `MMField/` mit rund 11.900 Zeilen, 14 Sätze im Comparator.
- **Laut `verification.log`:** `sorry_count: 0`, nur die Standardaxiome, Comparator-Lauf erfolgreich und zwei unabhängige Kernel. Den Lean-Bau hat der Begleitchat **nicht** selbst ausgeführt.

**Sätze (Challenge.lean).** Ivanov schreibt R K p q m für (p×q)·(q×m); in unserer Schreibweise ist das ⟨n,p,m⟩ mit n = p_Iv und p = q_Iv. Alle Sätze gelten für n, p ≥ 2 und n + p ≥ 6.
- `infinite_slope`: Über jedem unendlichen Körper ist die Steigung genau n + p.
- `finite_slope`: Über 𝔽_Q gilt 2/(27Q) ≤ Steigung − (n+p) ≤ p(np−1)/Q.
- `infinite_bounds`: Für **jedes** m ≥ 1 gilt mit a = m^{1−1/(np−1)} die zweiseitige Schranke a/(40np)⁶ ≤ R − (n+p)m ≤ min(n,p)(np−1)·a.
- `finite_bounds`: wie `infinite_bounds`, nur mit a = m^{1−1/(np−1)} + m/Q.
- `uniform_exponent`: 6/7 ist der beste Exponent für eine Untergrenze, die gleichmäßig in den Formaten und im Körper gilt.
- Dazu kommen Trennungssätze für endliche Körper bei ⟨p,2,m⟩ (`separates`, `signed_gap`, `recover_order`, `classification`) und Aussagen über das Steigungsprofil über unendlichen Körpern. Der Fall (2,3)/(3,2) bleibt dort ausdrücklich offen.
- In ExplicitBounds.md §4 stehen schärfere Lean-Untergrenzen für den Körperabstand: Δ ≥ 2m/(27Q−8) bei p = 2 und Δ ≥ 3m/(16Q−7) bei p ≥ 3.

**Abgleich mit unseren Entwürfen (Begleitchat).**
- **Die Ordnung des zweiten Terms ist damit bei Ivanov in Lean bewiesen.** Unsere Barrieren (Joints, Chao–Yu) betrafen nur die Bauklasse. Seine Untergrenze ist allgemein.
- **Grenzwert n + p und Körperabstand Θ(1/q)** (`grenzwert-n-plus-p`, `fq-koerperabstand-1q`, `fq-koerperabstand-1q-p2`): Bei uns sind das nur Prosa beziehungsweise gegengelesene Texte. Die Dateien sind erst ab dem 18.12. abgelegt, also nach Ivanovs erstem öffentlichen Stand.
- **Obere Konstanten (unser Vorsprung, sofern die Entwürfe halten):**
  - Unendliche Körper: Die Schnittgeraden geben h/(h!)^{1/h}·m^{1−1/h} plus Terme niedrigerer Ordnung, mit h = np − 1. Ivanov hat min(n,p)·h·m^{1−1/h}. Unsere Konstante ist asymptotisch um den Faktor min(n,p)·(h!)^{1/h} kleiner. Seine Schranke gilt dafür bei jedem m.
  - Endliche Körper: Der projektive Kommutator (#1657) gibt Steigung − (n+p) < np/q für jedes q ≥ 3. Ivanov hat p(np−1)/q. Unser Wert ist kleiner, weil n < np − 1.
- **Untere Konstanten beim Körperabstand:**
  - ⟨n,2⟩: Unser Dot-Entwurf hat 4/(27q−1), Ivanov 2/(27Q−8). Unserer ist größer, aber nur gegengelesen.
  - p ≥ 3: Unser Entwurf hat 1/(8q−3), Ivanov 3/(16Q−7). Seiner ist stärker.
- **Nicht von Ivanov abgedeckt:** ⟨3,2,m⟩, also n + p = 5. Dazu gehören 54/11 oben, die 486er-Spaltenschnitte, B-043, die exakte Steigung und ⟨2,2,m⟩-Nachbarn. Ebenso die konkreten Zertifikate (744er, Reye, ⟨4,2,7⟩ binär).
- **Wie er uns zitiert:** Er nennt unsere `SolutionPappus.lean` (Commit `3ec4ac6`) als verwandte Arbeit zu (3,2) und unsere Entwürfe unter `erkundung/` (Commit `b8176e0` vom 16.12.) als Hintergrund. Laut `formalization.yaml` dienen sie nicht als Beweiseingang.

**Folgen (Vorschlag des Begleitchats, Entscheidung bei Justus).**
- Den zweiten Term nicht mehr als offen darstellen.
- Den Dachsatz nicht unverändert einreichen.
- Eine Einreichung zu Schnittgeraden oder Kommutator ginge nur noch als Verbesserung der **Konstanten** mit Bezug auf Ivanov.
- Vorher muss die maßgebliche Literaturwache bei ChatGPT laufen. Ivanovs §§5–7 sollte vorher jemand gegen die Lean-Aussagen lesen.

**Nachtrag (Präzisierung nach Dot, 19.12.).**
- **Gleiche volle Binomialbreite m = C(k, np−1):** Ivanovs Leibniz- und Interpolationsbau (wie bei Astra) braucht min(n,p)·C(k, np−2) Zusatzprodukte, die Schnittgeraden nur C(k, np−2). Der saubere Gewinn der Konstruktion ist also der Faktor **min(n,p)** im Zusatzterm.
- **Der größere Faktor min(n,p)·(h!)^{1/h}** misst nur den Abstand zu Ivanovs ausgewiesener, grob zusammengefasster Konstante, die bei jedem m gilt.
- **Für einen Einseiter** ist der Faktor min(n,p) die belastbare Aussage.
- Dots Einordnung liegt unter `chatgpt-einordnung-ivanov.md`.
