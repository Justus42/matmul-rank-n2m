Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Antigravity (Gemini 4 Neon, Reasoning high): Zweig 28/36, die Profile mit K ≤ 4

Repo: github.com/Justus42/matmul-rank-n2m, Zweig `main`. Auftragsnummer `antigravity-zweig-28-36-k4`. Lies `CLAUDE.md` (Regeln 3, 5, 6, 7, 9, 11, 15). Jeder Rechenblock dauert höchstens 30 Minuten.

## Lage

Deine Berichte `antigravity-ungesaettigte-profile.md` und `antigravity-zweig-28-36-k5.md` im Ordner `erkundung/moonshots/3213-fanokern/` sind von Opus gegengelesen (`opus-gegenlesung-zweig-28-36.md`): keine Lücke, Präzisierungen P1–P6. Damit ist der Fall K = 5 im festen Fano-Zweig 28/36 von ⟨3,2,13⟩ über F₂ leer. Offen sind die 16 Profile mit K ≤ 4: ID 25, 28, 30, 32, 33, 34, 35, 38, 39 (K = 4), 40, 42, 43, 44, 45 (K = 3), 46, 47 (K = 2) aus `zweig-28-36-pruefer/profile.csv`.

Opus nennt in Teil 2 (vermutet) die Hürde: Bei K ≤ 4 gilt W_j^half ≠ K_j ⊕ Z_j^ker (es gibt einen Anteil der Dimension t − K), g_j kann größer als 2k_j sein, und W_j hat einen Normalgraphen über G_j ⊖ H ⊗ K_j, insgesamt höchstens 10 − 2K Dimensionen (`chatgpt-3213-ausgabequotient.md` §3). Schritt A brauchte bei K = 5, dass die Schlupf-1-Farbe nichts in ihr eigenes R ausgibt; genau das fällt weg.

## Frage

Lässt sich mindestens ein Teil der 16 Profile ausschließen? Mögliche Wege, keine Vorgaben:
- eine Fassung von Satz 1C mit Schlupf σ_j > 0, g_j > 2k_j und K < t, die dim{u_z} durch σ_j und g_j − 2k_j beschränkt;
- ein Filter der Art „dim(R_c/p_c(U)) ≤ Graphbudget + Schlupf“ als verallgemeinerter Schritt A, zusammen mit Satz 2 (gilt in allen 48 Profilen) als verallgemeinerter Schritt B;
- ein ganzzahliges System daraus über alle 154 offenen Ausgabeprofile (r_j, k_j, g_j).

Satz 1, 1B, 1C und 2 darfst du in der gegengelesenen Fassung benutzen (mit Opus' Präzisierungen); kennzeichne sie als übernommen. Benenne, wo F₂ gebraucht wird.

Kontrolle: Prüfe neue Sätze an mindestens einem nicht ausgearteten Außenmodell (N_Z ≠ 0 oder r_Θ > 0), wenn eines auffindbar ist. Findest du keines, sag das.

Abbruchregel: höchstens zwei Ansätze. Gelingt kein Ausschluss, beschreibe für jede K-Stufe, woran es hängt, und höre auf.

## Lieferung

- Ein Bericht `erkundung/moonshots/3213-fanokern/antigravity-zweig-28-36-k4.md`. Kennzeichne jede Aussage als hergeleitet, nachgerechnet oder übernommen. Keine Statuswörter außer „vermutet“.
- Programme mit README und vollständigen Ausgaben in `erkundung/moonshots/3213-fanokern/antigravity-zweig-28-36-k4/`. Jeder Ausschluss durch Rechnung muss exakt sein.
- Gescheiterte Ansätze legst du in `versuche/` ab.
- Schreibe die Dateien selbst ins Repo: eigener Zweig, eigener Pull Request an `main`, Titel mit der Auftragsnummer, ohne Zahlwörter.
