Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra 6.3, medium): die gemeinsame Hürde bei ⟨4,2,8⟩ und ⟨4,2,9⟩

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15) und `versuche/`, besonders `V-R4M9-schlupf-eins-rho7.md`, `V-R4M-runde2-scheibe.md`, `V-R4M-runde3-eigenwert.md`, `V-R4M8-konstant-nr2.md` und `V-R4M8-rho6-runde3.md`.

## Ausgangslage

Für ⟨4,2,m⟩ ist die Schranke R ≥ 6m + 3 bei m ≥ 10 in Prosa hergeleitet und von Opus gegengelesen. Bei m = 8 (Länge 50) und m = 9 (Länge 56) haben vier ChatGPT-Pakete und drei Restrunden von Opus und Antigravity fast alles ausgeschlossen. Offen sind noch:

| m | Profil (ρ,l,h,δ,s) | Zustand | Restlage |
|---|---|---|---|
| 9 | (7,11,16,0,2) | Δ = 1, q = 6 | Lage (a): γ = 1, dim S = 1, X* ⊗ J₀ ⊆ R⁺, e ≥ 3. Lage (b): X* ⊗ K ⊆ R^c mit konstantem K ⊆ J₀, dim K = 2, vertauschbare Sterne (`opus-rest-4m-runde3.md` §3, §7) |
| 8 | (7,10,16,0,1) | Δ = 0, R konstant | Zeilenzählung n_S = 36, n_M = 14; Lemma WZ: 14 ≤ Σ f(p_i). Ein algebraisches Modell mit konstantem R erfüllt alle Zahlentests (`antigravity-rest-4m-m8-konstant.md` §3, `opus-rest-4m-runde3.md` §4) |
| 8 | (6,8,13,0,2) | Δ = 1, q = 5, γ = 0 | X* ⊗ β_S ⊆ R^c, e = 2 (`antigravity-rest-4m-m8-rho6.md` §3.1) |
| 8 | (6,9,14,0,2) | Δ = 1, q = 4, 5, γ = 0 | ebenda §3.2 |
| 8 | (6,10,15,0,2) | Δ = 1, q = 5, γ = 0 | ebenda §3.3 |
| 8 | (6,10,15,1,0) | Δ = 1, q = 5 | X* ⊗ J₀ ⊆ R^c, e = 2, ρ⁺ = 8 (ebenda §3.4) |
| 8 | (6,10,15,1,1) | Δ = 1, q = 5 | ebenda §3.5 |

**Die gemeinsame Hürde**, wie beide Agenten sie unabhängig voneinander beschreiben: Im echten Produktdualraum R_z, eingeschränkt auf H = J^⊥, vertauschen die Sterne. Die Wurzelargumente (ROOT/HROOT) leben aber nur in der konstanten Hülle R⁺, und ROOT braucht konstantes R. Bei Δ = 1 trennt im stabilen Zweig eine einzige bewegte Zusatzzeile a_*(z) ⊗ b_*(z) die Räume R_z = R^c ⊕ F·(a_* ⊗ b_*) und R⁺. Beide Agenten vermuten, dass man diese Zeile über die Brent-Gleichungen B4 direkt an R^c koppeln müsste. Bei (7,10,16,0,1) fehlt dagegen eine Struktur, die die Wurzelpunkte endlich macht.

## Aufgabe

Finde einen Weg über diese Hürde, für so viele der offenen Zustände wie möglich. Den Weg wählst du selbst. Zwei Richtungen sind ausdrücklich erlaubt, jede für sich nützlich:

1. **Beweis:** ein neues Lemma, das die bewegte Zusatzzeile an R^c koppelt, oder ein ganz anderer Hebel. Es muss in jeder Charakteristik gelten.
2. **Rechnung als Test:** ein kleines Modell über GF(2) oder GF(3), das die Restlage einer Zeile erfüllt und einen Zwischenschritt realisiert. So ein Modell zeigt, dass ein bestimmter Beweisweg nicht tragen kann, und das spart weitere Runden. Ein volles Gegenbeispiel zur Rangschranke wird nicht erwartet. Ein Modell, das B4 mit allen 50 bzw. 56 Zeilen erfüllt, wäre eine echte Zerlegung. Sag dann ausdrücklich, was du gefunden hast.

## Material

Alle Dateien liegen unter `erkundung/n2n/`.

- Notation und Normalform: `chatgpt-familie-4m-einheitlich.md` §§1–3, `chatgpt-4210-gesaettigt.md` §§1–3 und `chatgpt-4210-schlupf-eins.md` §§2–3.
- Pakete und ihre Gegenlesungen: `chatgpt-4m-paket-a8-*.md`, `chatgpt-4m-paket-a9-*.md`, `opus-gegenlesung-4m-m8.md` und `opus-gegenlesung-4m-m9.md`.
- Die Restberichte, alle noch nicht gegengelesen: `opus-rest-4m-m9.md`, `opus-rest-4m-runde2.md`, `opus-rest-4m-runde3.md`, `antigravity-rest-4m-m8.md`, `antigravity-rest-4m-m8-konstant.md` und `antigravity-rest-4m-m8-rho6.md`. Nenne, was du daraus übernimmst.

## Regeln

Höchstens zwei Ansätze je Zustand. Eine Teilantwort ist zulässig. Kennzeichne jede Aussage als hergeleitet, übernommen (mit Quelle), vermutet oder offen.

Rechnen ist erlaubt, je Block höchstens 30 Minuten. Programme legst du unter `erkundung/n2n/codex-astra-rest-4m/` ab, mit kurzer Angabe, wie man sie aufruft, und mit ihrer Ausgabe.

Gescheiterte Ansätze legst du nach Regel 7 unter `versuche/` ab.

## Form

Bericht `erkundung/n2n/codex-astra-rest-4m.md`. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang stehen höchstens fünf Kernaussagen, jede markiert. Am Ende eine Tabelle der Zustände, die danach noch offen sind.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Ändere keine anderen Dateien außer dem Programmordner und einer Datei unter `versuche/`.
