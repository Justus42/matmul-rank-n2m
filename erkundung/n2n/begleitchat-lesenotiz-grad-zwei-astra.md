Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Grad 2, Bericht von Astra (#1203, 15.12.2026)

Gelesen: `erkundung/n2n/grad-zwei-astra/bericht.md` vollständig (GPT 6.3 Astra über Codex, Lesestand `c294ac58…`).

**übernommen (Astra):** Für Fables Polynommodell bei Grad 2 mit der generischen Identität (V) ist der volle Rangzuwachs ausgeschlossen, über jedem Körper: höchstens 17 statt 18 zusätzliche Dimensionen bei ⟨3,2,6⟩, höchstens 39 statt 40 bei ⟨4,2,10⟩. Der Weg: Dualisieren (A(A𝒦)^⊥ ⊆ row(M𝒲)), höchstens eine Ausnahmegerade, der Rahmenwechsel T hat auf den Syzygien Rang ≤ 2, also T = s·id + Q ⊗ λ, also gehen alle bewegten linken Geraden durch einen festen Punkt; dann faktorisiert die Identität auf L über S₂, was 8 ≤ 6 bzw. 20 ≤ 10 verlangt. Keine Rangschranke außerhalb des Modells, keine Rechnung.

**Nachgerechnet:** die Dimensionstabelle in §1 (dim S₃, dim L, dim 𝒦, dim S₄ für n = 3 und 4) und der Schlusswiderspruch in §6. Die Bezugsdateien (`chatgpt-grad-zwei.md`, `chatgpt-grad-zwei-vierte-gleichung.md`, `antigravity-gegenlesung-grad-zwei.md`) liegen auf `main`; der Bericht schließt genau den Restfall dim P₄ ∈ {34, 35}, den ChatGPT offen ließ, über das dort fehlende Argument mit Produkten mit A. §§2 bis 5 nicht Zeile für Zeile gelesen.

**Einordnung:** Gilt der Bericht, ist das Polynommodell bei Grad 2 keine echte Zerlegung. Fables Barriere (Aufpreis höchstens von der Ordnung m^(2/3) mit den Werkzeugen der ersten Familie) bleibt als Aussage über diese Werkzeuge richtig, wird aber von keiner Zerlegung bei Grad 2 erreicht. Ein Aufpreis εm über jedem Körper ist von dieser Seite nicht mehr versperrt; zugleich kommt aus dem Modell keine Zerlegung von ⟨4,2,10⟩ mit 62 Produkten. Astra nennt selbst zwei Prüfstellen: den Wechsel der Klassenrestriktion von D_z zu D_w in §4 und das Kürzen modulo einer möglicherweise zerfallenden Quadrik in §5.

**Offen:** Gegenlesung durch ein Nicht-GPT-Modell. Auftrag: `erkundung/n2n/auftrag-opus-gegenlesung-grad-zwei-astra.md`.

## Nachtrag 15.12.2026, 9:45 Uhr: Gegenlesung durch Opus (#1208)

**übernommen (Opus):** Urteil „trägt“, ohne Reparatur, für §§1–6 von Hand; die gradunabhängigen Schritte (1), (2) und die Zerlegung nach Punktklassen exakt über ℚ an der Grad-1-Zerlegung (n = 3, r = 15) bestätigt. Die beiden Prüfstellen lösen sich auf: Der Wechsel z ↦ w erhält Punktklassen und Faser, weil ker W konstant ist; das Kürzen modulo Q braucht nur, dass x₀ prim ist und Q nicht teilt. Wichtigste Präzisierung: Der Wechsel in §4 setzt voraus, dass J_z über k(z) definiert ist; ein einzelner Schnitt genügt dort nicht. Reichweite unverändert: nur im Modell (lineare Pencils, konstantes W, (V) als Identität in z, injektive kubische Auswertung).

**Einordnung:** Damit ist der Ausschluss von einem Modell einer anderen Familie (Claude) gegengelesen als dem Autor (GPT). Die Frage nach Zerlegungen der Länge 62 außerhalb des Modells geht an ChatGPT (`erkundung/n2n/auftrag-chatgpt-laenge-6m2-m10.md`).
