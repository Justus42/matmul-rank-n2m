Außerhalb der Stufen, ungeprüft, kein Status.

# V-VHF: Frobenius-Sättigung (Satz FS) als Weg zu n = n₀ in (V-h)

- **Ziel (vermutet):** n = n₀ in der Klasse k = 1, g = 0, θ ≥ 1 der sechs Profile E₁₁, C₁₂, 14.7, 14.8, 15.9, 15.10 über den Frobenius-Schluss aus Satz FS (`erkundung/char2-allgemein/chatgpt-f2-x-drei-sieben.md` §3.1). Auftrag `opus-vh-frobenius`, Bericht `erkundung/char2-allgemein/opus-vh-frobenius.md`, Programme im gleichnamigen Ordner.
- **Idee:** Ist der Transporterraum M_s Frobenius-invariant (M_{s²} = M_s), so ist er nach dem Abstieg aus FS binär, also n = n₀. Die Invarianz sollte aus der Sättigung kommen.
- **Woran es scheiterte:**
  1. **FS auf den konstanten Teil U₀ = F(X).** Alle Voraussetzungen gelten, aber F ist surjektiv, also U₀ = A ⊗ H₀. Dann ist ell = l = 0 und FS leer. U₀ sieht nur die konstanten Transporter.
  2. **FS auf das generische Bild U_s = ℰ_s(X).** Reine Erzeugung und voller Spann gelten. Die Sättigung ist gleichwertig mit Kos^⊥ = D(s) + A ⊗ ker ℰ_s und gilt bei h* = 0 von selbst. Es fehlt die Binarität der Punkte p + s q: Statt Sq(Z)(P) = Z(P) gilt Sq(Z)(ℓ(s)) = Z(ℓ(s²)). Der Schritt (F) verschiebt die Frage nach s². Spielmodell T5 (m = 5): rein, voll, gesättigt, Zahlenlage von E₁₁, trotzdem n = 2 > n₀ = 0.
  3. **Frobenius-Kern direkt auf M_s.** Der Abstieg trägt, aber seine Eingangsbedingung M_{s²} ⊆ M_s ist gleichwertig mit n = n₀. In E₁₁, C₁₂, 14.7, 14.8, 15.9 ist n = n₀ nach Astra §4 und 3n₀ ≤ m + 1 − e₀ ausgeschlossen. Dort ist die Invarianz also dasselbe wie die Nichtexistenz des Profils. Der echte Zeuge R4 aus OV (k = 0) erfüllt beide FS-Lesarten und ist verdreht. Brent allein reicht also nicht.
- **Hängestelle:** M_s ⊆ M_{s²} global aus Brent und k = 1 herleiten. Für fünf Profile ist das der ganze Ausschluss. Dort ist „Verdrehung ⇒ h* ≥ 2“ die bessere Fragestellung.
- **Runde und Datum:** außerhalb der Stufen, 29.12.2026.
