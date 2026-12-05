Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Chats zu `fable-char2-fallA-antwort.md`

Die Antwort stammt von Claude Fable 5.2. Justus hat sie am 05.12.2026 über die Claude Console gestellt, mit dem Auftrag zu Profil A (Fall A) in Charakteristik 2. Der erste Lauf hat das Ausgabebudget mit Nachdenken verbraucht und keine Antwort geliefert. Diese Antwort kommt aus dem Folgeauftrag im selben Verlauf. Der Chat außerhalb der Stufen hat sie gelesen. Das ist keine Prüfung nach Abschnitt 5. Fable ist ein Claude-Modell, eine Lesung durch ein Nicht-Claude-Modell steht aus.

## Kern der Antwort

- **Fall A fällt nicht.** Keiner der drei Wege führt zu einem Widerspruch.
- **Rahmenfreie Normalform (N1)–(N6).** Aus dim 𝒳 = 10 und dem Profil folgt eine explizite Gestalt aller 44 Summanden. Dazu gehören:
  - die duale Familie (★) β_t γ_ω α_t = δ_{tω} 1₂,
  - die Zerlegung F⁹ = F³ ⊗ F³,
  - die Frobenius-Bedingung h_ω = λ (a × b)^{[2]}.
- **Gleichwertigkeit.** Fall A ist gleichwertig zu einem endlichen Rangsystem (S) mit Koeffizienten in GF(2), Fassung (A*) in §6. (S) ist lösbar genau dann, wenn es ein Verfahren der Länge 44 dieser Gestalt gibt. `NoCaseA` für alle Körper der Charakteristik 2 ist damit gleichwertig zum Ziel selbst. Aus Brent-Gleichungen und Rahmenwechseln ist nichts mehr herauszuholen.
- **Höhere Hasse-Ableitungen und Gradzählungen tragen nicht.** 𝔾(z) hat Grad 2. Im Grad 2 und 3 gilt Gleichheit: 17 = h⁰(E(2)) und 27 = 17 + 10 = h⁰(E(3)).
- **Korrektur zu §4 der früheren Antwort.** `c_comb_injective` verlangt Einträge in H, gebraucht werden Einträge in J. Fable schlägt die Variante `c_comb_injective'` vor. Die Formel für K₂(H) bleibt, nur der Lean-Weg braucht ein neues Lemma.
- **Lean-Köpfe in §8.** Sie sind nicht elaboriert. Fable hatte die Definitionen aus `SlopeDimensions` und `SlopeBrentMoving` nicht im Material und hat sie erschlossen. Diese Lücke liegt bei der Materialauswahl des Chats.

## Kontrolle des Chats

hergeleitet (Prosa).

- **Dimensionen.** Γ²F³ ⊗ F³ hat Dimension 18. Der Kern eines nichtverschwindenden Funktionals hat daher Dimension 17 = dim 𝒦. Für 𝒳 gilt dim Alt²(F³) ⊗ F³ + 1 = 9 + 1 = 10.
- **Werte von h⁰.** Die Euler-Folge 0 → O(−1) → O³ → T(−1) → 0 wird unter Frobenius zu 0 → O(−2) → O³ → E → 0. Daraus folgen:
  - h⁰(E(2)) = 3·6 − 1 = 17,
  - h⁰(E(3)) = 3·10 − 3 = 27.

  H¹ verschwindet jeweils. Beide Zahlen stimmen mit §2 und §4 überein.
- **Endliche Körper.** Das Argument trägt. Ist (S) über einem Körper der Charakteristik 2 lösbar, dann über dessen algebraischem Abschluss, nach dem Nullstellensatz über F̄₂ und wegen endlich vieler Koeffizienten über einem GF(2^k). Die Umkehrung ist klar. Daraus folgt:
  - Eine Suche über endlichen Körpern kann Fall A nur widerlegen, nicht ausschließen.
  - Ein Ausschluss braucht ein algebraisches Zertifikat, also 1 im Ideal.
- **Ein Zwischenschritt trägt nicht.** „Über GF(4) trivial leer, weil mindestens 13 verschiedene Punkte nötig sind“ folgt so nicht, denn {1} × GF(4)² hat 16 Punkte. Für GF(2) mit vier Punkten trägt das Argument. Für die Hauptlinie ist das unerheblich.
- **Nicht nachgerechnet:**
  - die Indexführung in (N3) und (N4),
  - die Gleichwertigkeit „(S) ⇔ Brent in Gestalt (N6)“, besonders der Schritt „Rang 44 ⇔ Y-Vollständigkeit und Kubikenbedingung“.

  Fable nennt beides selbst als Erstes zu Prüfendes (§9).

## Einordnung

hergeleitet (Prosa).

- Fall A ist jetzt ein geschlossenes, körperunabhängiges Problem mit Koeffizienten in GF(2). Eine Abkürzung zeigt die Antwort nicht.
- Die Zählung ergibt etwa 124 Parameter gegen 340 Gleichungen. Das spricht für Unlösbarkeit, beweist sie aber nicht.
- Die Kette O3–O12 bleibt nötig. (N1)–(N6) können Teile von O3 ersetzen.
- Für das Wochenende folgt: Ein Abschluss in Charakteristik 2 ist nicht in Sicht. Bündel A müsste m = 9 für Charakteristik ≠ 2 nennen und Fall A in Charakteristik 2 ausdrücklich offen lassen. Fall B ist dort ausgeschlossen.

## Offen

- Lesung von (N3), (N4) und der Gleichwertigkeit in §3 durch ein Nicht-Claude-Modell.
- Abgleich der Kette (R1)–(R9) mit der Operatorform von (S).
- `c_comb_injective'` und `zero_d_K2_shape` in Lean.
