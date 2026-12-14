Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an ChatGPT (Moonshot): Yang + 2 bei ⟨5,2,5⟩, also R ≥ 39

Repo (nur lesen): github.com/Justus42/matmul-rank-n2m, Lesestand f1bb8151edb5ccd674f28af5d4727bdbc32d84b6. Lies `erkundung/n2n/chatgpt-525-r38-sternprofile.md` (Profile bei Länge 38), `erkundung/n2n/begleitchat-lesenotiz-525.md` und als Werkzeugkasten `erkundung/n2n/chatgpt-n4-beweisfassung.md` (§§3 und 4: Zweikernbarriere, Matrixbüschel mit gemischtem Koeffizienten, Defektbilanz, (Qmin), (SI)).

**Ziel (nur eins, Beweis):** Es gibt über keinem Körper ein Verfahren der Länge 38 für ⟨5,2,5⟩. Mit Yang + 1 (R ≥ 38) folgt R_K(⟨5,2,5⟩) ≥ 39; die beste bekannte Obergrenze ist 40.

**Lage:** Bei Länge 38 ist dim Q = 8, (1) lautet h − l ≤ 12, der Stern gibt h − l ≥ 2ρ + δ. Es bleiben 82 Zahlenprofile in fünf Gruppen: Q (ρ = 4, δ = 0, dim D = 1), T1 bis T3 (ρ = 4, δ = 1, 2, 3, D = 0) und V (ρ = 5, N = 0). Gruppe Q fällt nach dem Begleitchat mit dem Quadrikenschluss (nur Prosa). Für T1 bis T3 und V gab es bisher kein Werkzeug. Seit dem 14.12. gibt es bei ⟨4,2,m⟩ Werkzeuge, die keinen gemeinsamen Kern brauchen: das Matrixbüschel (Z = 0, C_iB_i = 0, C_iB_j + C_jB_i = 0 aus der Maximalität von ρ) und die Defektbilanz. Bei n = 5 gibt es drei Richtungen x₂, x₃, x₄ neben x₁, und N ist bei ρ = 4 eindimensional.

**Teilfragen (höchstens zwei):**

1. **Büschel bei n = 5.** Übertrage (MP) und die Defektbilanz auf drei Blockabbildungen f₂, f₃, f₄ und schließe damit T1 bis T3 aus, oder benenne die erste Stelle, die nicht trägt. Ein Ausschluss nur von T3 oder nur von T1 ist ein brauchbares Teilergebnis.
2. **Nur wenn Teilfrage 1 geschlossen ist:** Gruppe V (F₁ injektiv auf Y). Gibt es hier einen Ansatz über (R), W oder die alternierende Augmentation mit sechs Komponenten? Beweis oder benannte Lücke.

**Abbruchregel:** Schließt Teilfrage 1 nicht nach dem ersten Ansatz, liefere den Zwischenstand mit der offenen Stelle und lass Teilfrage 2 weg. Keine Rechnersuche, kein Lean, keine Arbeit an n = 4 oder an anderen Formaten.

**Form:** Markdown-Datei `erkundung/n2n/chatgpt-moonshot-525.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Absätze markiert als „hergeleitet“, „übernommen (Quelle)“ oder „offen“; Quellen mit Commit. Keine Kontaktaufnahme, keine Einreichung.
