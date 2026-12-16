Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Hydrogen, Reasoning hoch): dritter Angriff auf ⟨4,2,8⟩ bei ρ = 6, Δ = 1

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Lesestand: der erste Commit auf `main`, der diese Datei enthält; nenne ihn im Bericht. Lies zuerst `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11) und `versuche/`.

## Ziel

Bei Länge 50 bleiben fünf Zustände mit Δ = 1 und nichtkonstantem R_z. Schließe sie aus. Neue Ideen sind ausdrücklich erwünscht. Die Restlagen stammen aus `opus-rest-4m-runde2.md` §7 und aus deinem Bericht `antigravity-rest-4m-m8.md` §6:

| Profil (ρ,l,h,δ,s) | offen | Struktur |
|---|---|---|
| (6,8,13,0,2) | q = 5, γ = 0 | Geraden K_Π ⊆ J₀ mit Π^⊥ ⊗ K_Π ⊆ R_z |
| (6,9,14,0,2) | q = 4, 5; γ = 0 | bei q = 4: K_Π = Z* ⊗ ℓ_Π |
| (6,10,15,0,2) | q = 5, γ = 0 | G^c = S ⊗ J₀, b_* = 3, e = 2 |
| (6,10,15,1,0) | q = 5 | X* ⊗ J₀ ⊆ R^c (dim J₀ = 2), Gleichheitsfall von PR |
| (6,10,15,1,1) | q = 5 | wie oben |

## Hinweis des Begleitchats (ohne Beweiskraft)

Bei (6,10,15,1,s) liegt mit X* ⊗ J₀ ⊆ R^c ein voller Block vor, wie X* ⊗ β₀ in deinem Ausschluss von (7,9,15,0,1) (`antigravity-rest-4m-m8-konstant.md` §2). Opus zeigt (`opus-rest-4m-runde2.md` §3, Folgerung PR), dass im Gleichheitsfall f_x|_H für generisches x surjektiv auf L_H ist, mit H = J₀^⊥. Prüfe, ob deine Schritte 2 bis 4 übertragbar sind: vertauschbare Sterne, rechte Faser an gemeinsamen Eigenwerten, Zählung über ROOT. Weil R_z hier nicht konstant ist, brauchst du für ROOT die Hüllenfassung HROOT (`chatgpt-4m-paket-a8-2.md` §5.1).

Das Lemma SJ aus `opus-rest-4m-runde2.md` §3 gilt für alle Profile mit l − ρ = 2t.

## Eingänge

Noch nicht gegengelesen sind `opus-rest-4m-m9.md`, `opus-rest-4m-runde2.md` und deine beiden Berichte. Nenne, was du daraus übernimmst. Prüfe SJ und PR, bevor du sie benutzt.

## Regeln

Höchstens zwei Ansätze je Zustand. Eine Teilantwort ist zulässig. Kennzeichne jede Aussage als übernommen, hergeleitet oder offen. Neue Lemmata schreibst du vollständig aus, auch für Charakteristik 2. Gescheiterte Ansätze legst du nach Regel 7 als eigene Datei unter `versuche/` ab. Keine Mails, keine Posts, keine Einreichung.

## Form

Schreibe deinen Bericht selbst als `erkundung/n2n/antigravity-rest-4m-m8-rho6.md` ins Repo. Die erste Zeile lautet „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Ende steht eine Tabelle der Zustände, die danach noch offen sind.

Arbeite auf einem eigenen Branch von `main` und öffne einen Pull Request an `main`. Der Titel enthält kein Urteil. Ändere keine anderen Dateien außer einer Datei unter `versuche/`.
