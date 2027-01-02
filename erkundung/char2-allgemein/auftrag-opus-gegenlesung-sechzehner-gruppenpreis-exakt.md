Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus): Gegenlesung von Dots exaktem Gruppenpreis und universeller Defektbilanz

Auftragsnummer: `opus-gegenlesung-sechzehner-gruppenpreis-exakt`. Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lies zuerst `CLAUDE.md`. Keine Subagenten, keine Fremdmodelle. Rechenblöcke höchstens 30 Minuten.

## Gegenstand

Dot (ChatGPT) hat nach dem MRD-Gruppenpreis zwanzig Angriffe auf den Sechzehner-Satz geliefert und pausiert jetzt. Seine Übergabe `erkundung/char2-allgemein/chatgpt-sechzehner-uebergabe.md` ordnet sie in fünf Gegenlesepakete. Dieser Auftrag ist Paket P1, nach Dots Einschätzung die stärkste einheitliche Bilanz:

1. `erkundung/char2-allgemein/chatgpt-sechzehner-exakter-gruppenpreis.md` (XV): GP★, die Identität GC★ bei c = 0, SG★/SG0, AX★, Gleichheitsrand m = 16k.
2. `erkundung/char2-allgemein/chatgpt-sechzehner-universeller-defekt-rangbasis.md` (XVIII): universeller rechter Raum, UD1/UD2, VND1–VND3, SG-U, Rangbasis RB1/RB2. Der stabile 109er-Farbabschluss (§5) gehört nicht zu diesem Auftrag.

Eingänge, soweit P1 sie benutzt:
- `chatgpt-sechzehner-normaldefekt-leiter.md` (XVI) §1: GP_N.
- `chatgpt-sechzehner-ketten-achsen.md` (XIV): K′, die Achsenzerlegung, AP.
- `chatgpt-sechzehner-lineare-mehrkanalkopplung.md` (XIII): NM0, F4E.

Die Eingänge aus dem MRD-Bericht (ND, CF0, Acht-Syndrom, Sechs Normalen, Fable-Zählung) hast du in `opus-gegenlesung-sechzehner-mrd.md` gegengelesen; übernimm von dort nur, was dort trägt, samt Präzisierungen. Alle Prüfer sind vom Begleitchat nachgelaufen und stimmen (`begleitchat-lauf-sechzehner-serienende.txt`, `begleitchat-lauf-sechzehner-quotienten-kanaele.txt`).

## Ziel

Tragen GP★, GC★ und SG★/SG0 aus XV, und tragen UD, VND und SG-U aus XVIII? Prüfe vor allem:

- **XV §2, GP★:**
  - Stimmt dim A_syn = 13b − S + η (C0)?
  - Ist der Klassenkoeffizient Γ eine globale lineare Form, sodass κ ∈ C = Λ ∩ K_cl liegt und der Schnitt κ = 0 höchstens c kostet?
  - Trägt die Verlängerungsidentität SL? Baue die drei Systeme (Rang 45, 21.504 Zustände je i) in eigenem Code nach, ohne Dots Programme zu übernehmen.
  - Liefert SL wirklich Z_i ∈ Λ³, sodass das Bild von (z₀, z₁) in J³ liegt?
  - Stimmt χ ≤ 3c und der Kernschluss zu S1?
- **XV §2.3, Rückrichtung T_syn:** Liegt T_syn wirklich im primären Klassen- und Defektnullraum? Gilt bei c = 0 ker d = T_syn, also GC★ als Gleichheit, nicht nur als Schranke?
- **XV §3:** Folgen SG★ und SG0 sauber aus GP★ und den beiden Zählzeilen?
- **XV §§4–5:**
  - Trägt AX★ bei c = δ_syn = 0, insbesondere der Schluss Z_j x ∈ L_i über die Kommutatorpaare?
  - Trägt die Gleichheitsanalyse m = 16k (b = 2k, l = d′ = η = 0) im straffen punktdirekten Fall?
- **XVIII §§1–2:**
  - Prüfe UD1 und UD2 (3d = (ΔΩ − E) + (c_a − c_u) + (g_u − g_a)).
  - Prüfe VND1–VND3, beide Richtungen: das Klassenbild als ganzer universeller Klassenkern (Konstruktion in §2.1) und den Dualkern des Normaloperators als Abdeckungslücke (§2.3).
- **XVIII §3, SG-U:**
  - Rechne die Elimination von S und b nach, ebenso die Vorzeichen der Zusatzterme q_loc + 10d + 9g_a + 9(σ₁ − c_a).
  - Prüfe E − e_N ≤ 2q_loc.
  - Wird irgendwo E = ΔΩ oder e_N = E stillschweigend gesetzt?
- **XVIII §4, RB:**
  - Prüfe RB1 (σ₁,min = dim(Y⁺ ∩ R) − dim Y_sat) und RB2 (≤ 20θ).
  - Folgt bei θ = 0 wirklich, dass man σ₁ = 0 wählen kann, ohne die Länge zu ändern?

Sag am Ende, was tragende Sätze für die F₂-Geschichte bedeuten (`erkundung/weg-siebzig.md`, `erkundung/lage-fuenfundsiebzig.md`, dein Abschnitt 1.7 in `opus-gegenlesung-sechzehner-mrd.md`). Was ändert sich am Hindernis −10σ₁, wenn SG★ den Term −σ₁ − c und RB bei θ = 0 sogar σ₁ = 0 erlaubt? Welche Zweige der 70 und der 75 fallen zusätzlich weg?

## Form

Bericht `erkundung/char2-allgemein/opus-gegenlesung-sechzehner-gruppenpreis-exakt.md` mit eigenen Programmen in einem gleichnamigen Ordner (`run.sh`, `SHA256SUMS`). Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“

- **Teil 1, Urteil zuerst und vollständig:** je Satz und Abschnitt „trägt“, „trägt mit Präzisierung“ oder „trägt nicht“, mit Begründung.
- **Teil 2, Was sich ergibt:** höchstens drei vermutete Punkte (neue Ideen, übersehene Werkzeuge, nächste Fragen), keine ausgeführten Beweise.

Keine Statuswörter außer vermutet, behauptet, geprüft, widerlegt, aufgegeben. Eigener Zweig, Pull Request gegen `main`. Der Titel beginnt mit der Auftragsnummer.
