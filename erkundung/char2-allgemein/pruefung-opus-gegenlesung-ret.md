Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz: Opus-Gegenlesung der Rückkehrzeile RET

Gegenstand: `opus-gegenlesung-ret.md` (Opus in Claude Code, Auftrag `auftrag-opus-gegenlesung-ret.md`, Pull Request #679, SHA-256 der Datei beginnt mit `cd9da8e1f220de59`).

**übernommen (Quelle)** — Urteil von Opus: Alle acht Kontrollpunkte tragen, keine Lücke in RET-c und RET-v. Dazu:
- **K35a:** Die neue Herleitung durch Ableiten trägt. K35a über F ist damit nicht mehr nur übernommen, sondern in Prosa hergeleitet.
- **Kontrollpunkt 7 (Fehlerkappe (21)) unter einer Bedingung:** R muss den Rang jeder Richtung beschränken, auch einer mit λ₁λ₂ ≠ 0. So steht es in GA §0 („maximaler gerichteter Rang“). Wo R nur für eine feste Richtung gilt, muss diese beide Koeffizienten ungleich null haben.
- **SymPy-Kontrollen:** a_i′ = c_i, D′/D = b₀ und b₀²a_i² + b_i² = c_i² modulo 2.
- **Nicht geprüft:** die übernommenen Rahmenlemmata, §2.4, (SQ), das LP und §5/§6.

**hergeleitet (Prosa)** — Einordnung des Chats:
- **Erste Gegenlesung trägt:** Die Zeile RET-v hat eine unabhängige Gegenlesung bestanden. Die Prosa-Steigung 63/13 über jedem Körper stützt sich damit auf drei Dinge:
  - die GA-Zeilen, insbesondere N0 im kurzen Zertifikat;
  - die Rahmenlemmata (Br, T7, T-17′, DK3);
  - die Lesart von R als maximaler Rang über alle Richtungen.
- **Diese Lesart ist im Repo zu belegen:** Sie ist bei der Definition von R in GA §0 und in den Paketen nachzusehen, bevor jemand den Wert weiterverwendet.
- **Für einen Status** nach Abschnitt 5 fehlen Prüfer, Fremdmodell und eine Lean-Fassung. Die Zeile stützt sich zudem auf das GA-LP, dessen Zeilen selbst teils nur Prosa sind. Ein Lean-Weg zu 63/13 wäre deshalb ein eigenes, größeres Vorhaben.
