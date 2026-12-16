Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Code (Opus 5.5): dritter Restangriff, Eigenwerttechnik und ⟨4,2,8⟩ bei konstantem R

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`, besonders `V-R4M9-schlupf-eins-rho7.md`, `V-R4M-runde2-scheibe.md` und `V-R4M8-konstant-nr2.md`.

## Ziel

Zwei Zustände. Neue Ideen sind ausdrücklich erwünscht.

**A. m = 9, Länge 56: (7,11,16,0,2) bei q = 6, beide γ.** Das ist der letzte Rest bei m = 9. Die Restlage steht in deinem Bericht `opus-rest-4m-runde2.md` §4 und §7. Dort gibt es zwei Fälle:
- **Fall (i):** X* ⊗ K ⊆ R_z mit dim K = 2, Gleichheitsfall von PR, und vertauschbare A₂, A₃ auf H/D(v).
- **Fall (ii):** K_Π hängt von Π ab.

**B. m = 8, Länge 50: (7,10,16,0,1) bei Δ = 0, also mit konstantem R.** Antigravity hat in `antigravity-rest-4m-m8-konstant.md` §3 ein algebraisches Modell mit konstantem R angegeben, das alle bisher benutzten Zahlentests erfüllt. Ein Ausschluss muss also die bewegten Zeilen benutzen, über ROOT, B4 und die Zeilenzählung aus A8-1 §6.

## Hinweis des Begleitchats (ohne Beweiskraft)

Antigravity schließt in `antigravity-rest-4m-m8-konstant.md` §2 den Zustand (7,9,15,0,1) in vier Schritten aus:

1. Ein voller Block X* ⊗ β₀ liegt in R.
2. Auf H₀/D = ker β₀/D vertauschen die Sterne A₂ und A₃.
3. An jedem gemeinsamen Eigenwert ist die rechte Faser eindimensional; das folgt aus der Quadrikinjektivität auf einer Dreierscheibe.
4. Jede aktive Wurzelgerade liefert einen gemeinsamen Eigenwert. Höchstens 6 Eigenwerte stehen gegen dim ℒ = 15.

Dein Fall (i) bei A hat genau diese Form: ein voller Block X* ⊗ K und vertauschbare Sterne. Allerdings ist R_z dort nicht konstant. Prüfe, ob die Zählung aus Schritt 4 mit der konstanten Hülle geht, also mit HROOT aus A8-2 §5.1, oder an einem transportierten Anker.

## Eingänge

Noch nicht gegengelesen sind `opus-rest-4m-m9.md`, `opus-rest-4m-runde2.md`, `antigravity-rest-4m-m8.md` und `antigravity-rest-4m-m8-konstant.md`. Nenne, was du daraus übernimmst. Prüfe die Eigenwerttechnik aus Antigravitys §2, bevor du sie benutzt.

## Regeln

Höchstens zwei Ansätze je Zustand. Eine Teilantwort ist zulässig. Kennzeichne jede Aussage als übernommen, hergeleitet oder offen. Neue Lemmata schreibst du vollständig aus, auch für Charakteristik 2.

Gescheiterte Ansätze legst du nach Regel 7 unter `versuche/` ab. Rechnen ist erlaubt, je Block höchstens 30 Minuten.

## Form

Bericht `erkundung/n2n/opus-rest-4m-runde3.md`. Erste Zeile: „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Ende steht eine Tabelle der Zustände, die danach noch offen sind.

Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil. Keine Änderung an anderen Dateien.
