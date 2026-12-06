Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Claude Fable: A₉ in Charakteristik 2, Zweig u_Ω = 7 mit ρ = 3

Modell: `claude-fable-5-2`, Denkstufe hoch, Batch über die Bridge (`ask_claude`). Die Antwort wird als `erkundung/char2-allgemein/claude/fable-a9-rho3.md` abgelegt.

## Lage

Für A₉, also das Profil (3,0,0,0,1,3,0) bei m = 9, in Charakteristik 2 gilt nach Astra u_Ω ≤ 7 (`openrouter/astra-a-familie.md`). Bei u_Ω = 7 ist D = Fk eindimensional. ChatGPT unterscheidet in `chatgpt-a9-uomega7-defektgerade.md` nach ρ = dim⟨k, Tk, Nk⟩ und lässt drei Fälle offen. Diese Datei ist noch nicht gegengelesen.

Du bearbeitest nur den Fall **ρ = 3 mit nicht kollinearem Träger K** (|K| ≥ 5). Hier hat die Vektorquadrik (C14) keine gemeinsame Nullstelle, und keine defekte Gerade hat eine Markierung. Die lokale Zählung (C9), (C10), (C13) lässt formal d_L = 0 für die defekten Geraden zu (§6 der Datei).

## Frage

Schließe diesen Fall aus, oder benenne genau die zusätzliche Bedingung, die zum Ausschluss fehlt. Kandidaten, die ChatGPT in §6 nennt:
- die globale Bedingung (C21), also dasselbe Tripel (k_P, T_P k_P, N_P k_P) mit demselben Faktor s_ω/n_ω(P) auf allen Blöcken von K;
- die Rangbedingung (26) aus `chatgpt-a-familie-9-11.md`: Die z_ω-Projektionen spannen jedes X_P auf. Insbesondere ist ein Block außerhalb aller Rohgeraden ein Einerblock in K.
- die Eigenbasis aus §3.2 und §3.3 von `chatgpt-a-familie-9-11.md` zusammen mit den quartischen Projektionen aus (C10).

Prüfe zuerst die Schritte der ChatGPT-Datei, auf die du dich stützt, insbesondere (C13), (C16) und (C17). Behandle sie nicht als gegeben.

Ein Ausschluss allein durch Markierungszählung genügt nicht. Wenn du einen Widerspruch findest, nenne jeden benutzten Schritt mit Fundstelle. Wenn nicht, gib die kleinste offene Teilfrage an und, wenn möglich, eine exakte endliche Rechnung über GF(4) oder GF(8), die sie entscheiden würde.

## Form

- Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“
- Absätze mit Marke **hergeleitet (Prosa)**, **übernommen (Quelle)** oder **offen**; die Wörter „bewiesen“ und „gelöst“ nicht verwenden.
- Deutsch, knapp, Formeln in derselben Notation wie die Quellen.
- Am Ende eine Bilanz: was ausgeschlossen ist, was offen bleibt, welche Schritte eine Gegenlesung braucht.
