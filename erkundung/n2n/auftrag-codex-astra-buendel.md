Außerhalb der Stufen, ungeprüft, kein Status.

# Auftrag an Codex (Astra 6.3, medium): Geht der Bündelsatz Yang + 1 besser?

Repo: github.com/Justus42/matmul-rank-n2m. Lesestand: aktueller `main`; nenne den Commit im Bericht. Lies `CLAUDE.md` (Regeln 3, 5, 6, 9, 11, 15).

## Ausgangslage

`erkundung/n2n/lean/paket-buendel/BundleSolution.lean` beweist in Lean, über jedem Körper:

```lean
theorem yang_plus_one_all (K : Type u) [Field K] (n m : ℕ) (hn : 4 ≤ n) (hm : n ≤ m) :
    (n + 2) * m + n - 2 ≤ tensorRank K n 2 m
```

Er setzt vier Sätze zusammen (Rechteck n ≥ 5, ⟨4,2,m⟩ für m ≥ 6, ⟨4,2,5⟩, ⟨4,2,4⟩ = 26). Siehe `erkundung/n2n/lean/paket-buendel/bericht.md` und `erkundung/LANDKARTE.md` Strang 5 und 6. Die Prosa dahinter: `erkundung/n2n/chatgpt-rechteck-dreierkette.md`, `erkundung/n2n/chatgpt-moonshot-n4-alle-m.md`, `erkundung/chatgpt-425-geschlossene-beweisfassung.md`.

## Leitfrage

Lässt sich der Satz eleganter, allgemeiner oder schärfer fassen, ohne neue Mathematik zu behaupten, die nicht belegt ist? Du hast freie Hand beim Weg. Mögliche Richtungen, keine ist Pflicht:

- **Allgemeiner:** Über die Symmetrie ⟨n,2,m⟩ ≅ ⟨m,2,n⟩ eine Fassung für alle n, m ≥ 4, etwa mit min und max. Gibt es dafür schon ein Lemma im Repo, oder muss es gebaut werden? Wie weit trägt die Formel nach unten: Warum versagt sie bei n = 3 (vergleiche die Obergrenze 5m − ⌊m/16⌋ aus B-043)?
- **Schärfer:** Wo ist die Schranke genau? Gleiche die Werte (n+2)m + n − 2 mit bekannten Obergrenzen ab (Katalog unter `erkundung/` und `verfahren/`, Hopcroft–Kerr ⌈(3nm + max(n,m))/2⌉, Lille-Katalog). Nach unserem Stand: ⟨4,2,4⟩ = 26 geprüft; ⟨4,2,5⟩ ≤ 32 bei Charakteristik ≠ 2 (dann wäre R = 32 dort exakt), ≤ 33 in Charakteristik 2. Liste alle Formate bis n, m ≤ 16, bei denen Unter- und Obergrenze zusammenfallen, mit Körperbedingung und Quelle der Obergrenze.
- **Eleganter:** Lässt sich die Lean-Fassung vereinfachen, etwa ohne Fallunterscheidung im Hauptsatz, oder mit einer Aussage, die auch die exakten Fälle enthält?

## Rahmen

- Rechnen erlaubt, Blöcke zu je höchstens 30 Minuten, höchstens drei. Lean erlaubt.
- Neue Lean-Dateien nur unter `erkundung/n2n/lean/paket-buendel-astra/`, jede beginnt mit der Zeile `module`, kein `sorry` außer in einer reinen Aussagen-Datei, kein `native_decide`, keine eigenen Axiome. Sollen sie in Actions bauen, hänge sie an `erkundung/n2n/lean/paket-425-module.txt` an (nur anhängen). Keine anderen Dateien ändern, keinen Workflow.
- Keine Kontaktaufnahme, keine Einreichung, keine Meldung an Kataloge.
- Behauptungen über Obergrenzen nur mit Quelle (Datei im Repo oder Katalogeintrag mit Abrufdatum).

## Form

Bericht `erkundung/n2n/codex-astra-buendel.md`. Erste Zeile „Außerhalb der Stufen, ungeprüft, kein Status.“ Am Anfang höchstens fünf Kernaussagen, jede markiert als „hergeleitet“, „übernommen (Quelle)“, „vermutet“ oder „offen“. Danach die Tabelle der exakten Fälle. Am Ende Vorschläge, welche Fassung für eine spätere Stufe die beste wäre, mit Begründung. Eigener Branch von `main`, Pull Request an `main`, Titel ohne Urteil.
