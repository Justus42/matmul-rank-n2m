Außerhalb der Stufen, ungeprüft, kein Status.

# Notiz des Begleitchats zum Deep-Research-Bericht „Gleichheitsfälle“

Gegenstand: `gemini-gleichheitsfaelle.pdf` (Gemini Deep Research, Auftrag `auftrag-gemini-deep-research-gleichheitsfaelle.md`, 24 Seiten, Stand 07.12.2026, SHA-256 beginnt mit `e62a687291ad899d`). Von Justus übergeben, unverändert abgelegt.

**übernommen (Quelle)** — Kernaussagen des Berichts:
- **Δ_A = 0 erzwingt kein Zerfallen:**
  - Strassens Verfahren für ⟨2,2,2⟩ ist in allen drei Faktoren gesättigt (Σ rk A_t = 2 + 6·1 = 8) und trotzdem unzerlegbar.
  - Die Sättigungsalgebra stammt aus S. Yang u. a. (arXiv:2609.18722, Lemma 5.1, Lemma 5.2), die Gram-Form für Δ ≥ 0 aus Tomar (arXiv:2610.11823, Lemma 4.2). Beide übertragen sich exakt auf ⟨3,2,m⟩.
- **Rechteckige Sättigungsgleichungen:** Für einen Rang-2-Faktor A_t ∈ K^{3×2} geben die Sättigungsgleichungen B_t(C_tA_t) = I₂ und B_s(C_tA_s) = 0 für s ≠ t. Es gibt n₂ = 6m − r + Δ_A solche Faktoren. Eine Obstruktion bei r = 5m − 1 kann nur aus der globalen Kopplung der m + 1 Ebenen im K³ kommen, nicht aus einzelnen Paaren.
- **Keine Eindeutigkeit ab m ≥ 6:** Block-Twists zweier 15er-Blöcke mit (U, V) ∈ GL₃ × GL₂ geben über unendlichen Körpern eine 11-dimensionale Familie nicht äquivalenter optimaler Zerlegungen.
- **Additivitätssätze greifen nicht:** Ja'Ja'–Takche, Buczyński–Postinghel–Rupniewski, Rupniewski 2024 und Li 2026 (arXiv:2611.04502) helfen hier nicht. Die Spaltenverkettung ist keine direkte Summe, weil der Faktor A geteilt wird.
- **Arithmetische Obstruktion:** R(3) − R(2) = 4. Ein Eliminationsschritt mit Rate 5 ist daher nur für m − k ≥ 3 möglich.
- **Die Durchbrüche 2026 sind nicht induktiv:** Shitov, Yang, Tsyganov u. a. Der Engpass bei n = 3 ist rk(H) ≥ ½ rk(L) in Yangs Lemma 11.
- **Vorschlag:** F₂ als Testlabor für ⟨3,2,9⟩, mit Kapazitäts- und Profiltheorie nach Wang und D'Ambrosio.

**hergeleitet (Prosa)** — Einordnung des Chats:
- **Literatur:** Fast alles war im Repo schon bekannt. Die Mehrzahl der Quellen kommt in früheren Literaturberichten und Erkundungen vor: Yang, Tsyganov, Shitov, die Qiushi-Arbeit, Tomar, Rudich–Rousseau, Burichenko, Lovitz, Doležálek–Michałek, Li. Neu im Repo sind nur Koiran (arXiv:2006.02374) und Borovik u. a. (arXiv:2507.17890). Beide sind für ⟨3,2,m⟩ ohne direkten Nutzen.
- **Neuwert liegt in den eigenen Transferanalysen des Berichts:**
  - Das Strassen-Beispiel zeigt: Δ_A = 0 bedeutet kein Zerfallen. Das passt zu V1 bis V3 der Trägertabellen, schließt aber eine Lemma-Hoffnung aus.
  - Die rechteckigen Sättigungsgleichungen B_t(C_tA_t) = I₂ und B_s(C_tA_s) = 0 sind ein konkreter Ausgangspunkt für eine Herleitung von V2 aus der Kreuzidentität.
  - Der Block-Twist zeigt, dass Aussagen über „das“ optimale Verfahren ab m = 6 nicht sinnvoll sind.
- **Prüfbedarf:**
  - Die Tabelle auf S. 2 und 3 enthält Werte, die nicht nachgeprüft sind, etwa die Tsyganov-Werte und die Grenzrangdecken.
  - Die Zuschreibung von ⟨2,2,m⟩ über F₂ an Hopcroft–Kerr ist im Original zu prüfen.
- **Die Palomar-Einträge des Projekts** führt der Bericht korrekt als KI-gestützt und ohne menschliche Begutachtung.

**offen** — Für die Steigung bringt der Bericht keinen neuen Ansatz. Seine Synthese in §6.1 deckt sich mit dem Stand des Repos. Weitere breite Deep-Research-Läufe zu ⟨3,2,m⟩ dürften wenig Neues liefern; gezielte Einzelfragen sind ergiebiger.
