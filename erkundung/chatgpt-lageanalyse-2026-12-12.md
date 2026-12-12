Außerhalb der Stufen, ungeprüft, kein Status.

Lageanalyse durch ChatGPT, unverändert übernommen am 12.12.2026.

# **N2M – Lageanalyse und Prioritäten, 12.12.2026**

*Außerhalb der Stufen, ungeprüft, kein Status.*

## **Strategische Gesamteinschätzung**

**Der Schwerpunkt sollte jetzt von den Untergrenzen auf die Konstruktionen und die Veröffentlichung wechseln.**

Der heutige Durchbruch ist nicht primär die Verbesserung der unteren Steigung, sondern die Unterschreitung von \\(5m\\) über **jedem Körper**, verbunden mit exakten Rangbestimmungen und einem geometrischen Konstruktionsmechanismus. Die ursprüngliche allgemeine Hopcroft–Kerr-Vermutung ist damit nach dem gegenwärtigen internen Ergebnisstand widerlegt.

| Körper                     | Untere Steigung (neuer Kandidat) | Obere Steigung  |
| -------------------------- | -------------------------------- | --------------- |
| Charakteristik ≠ 2         | 1626/335 ≈ 4,85373               | 69/14 ≈ 4,92857 |
| Charakteristik 2, außer F₂ | 558/115 ≈ 4,85217                | 69/14 ≈ 4,92857 |
| F₂                         | 558/115 ≈ 4,85217                | 79/16 = 4,9375  |

Die Astra-Untergrenzen sind noch ungeprüft. Die Obergrenzen beruhen laut [Übergabe, Stand 15 Uhr](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/begleitchat-uebergabe.md?utm_source=chatgpt.com) bereits auf Lean-Ergebnissen im Erkundungsbereich; die abschließende Prüfung nach Abschnitt 5 steht aus.

## **Fünf priorisierte Forschungslinien**

| Priorität                         | Ziel und konkretes Erfolgskriterium                                                                                  | Aufwand / Zuständigkeit                       | Abbruchkriterium                                                           |
| --------------------------------- | -------------------------------------------------------------------------------------------------------------------- | --------------------------------------------- | -------------------------------------------------------------------------- |
| **1. Veröffentlichung sichern**   | Körperunabhängige Widerlegung von \\(5m\\), exakte Ränge 69, 74 und 79 samt reproduzierbaren Zertifikaten absichern. | 1–2 Tage; Lean + ChatGPT                      | Nach abgeschlossener Prüfung einreichen, nicht auf weitere Rekorde warten. |
| **2. F₂ bei kleinen Breiten**     | Rang 74 bei \\(m=15\\) oder Rang 69 bei \\(m=14\\) erreichen.                                                        | 1–2 Tage; Codex                               | Kein neuer geometrischer Mechanismus nach zwei gezielten Suchläufen.       |
| **3. Dichtere Konstruktionen**    | \\(m=13\\) mit 64 Produkten oder eine Konstruktion mit Steigung unter 69/14 außerhalb der bisherigen Pappus-Klasse.  | 2–3 Tage; Fable für Struktur, Codex für Suche | Keine neue zulässige Verklebung oder unabhängige Schlupfform.              |
| **4. Untergrenzen konsolidieren** | Astras 558/115 und 1626/335 unabhängig prüfen und gegebenenfalls formalisieren.                                      | 1–2 Tage; Fable + Lean                        | Tragende Dimensionsschranke scheitert und ist nicht lokal reparierbar.     |
| **5. Formattransfer**             | Nichttriviale Verbesserung für ⟨4,2,m⟩ oder ein formatübergreifender Konstruktionssatz.                              | Ein halber Tag Vorprüfung; Astra in Codex     | Nur triviale direkte Summen oder keine neue Einsparung.                    |

## **Bewertung der Forschungsrichtungen**

**Untergrenzen:** Ein Feld mit schwindendem, aber noch nicht erschöpftem Ertrag. Fables Decke 1722/355 betrifft den alten Zeilensatz, nicht sämtliche Beweismethoden. Der neue Quotientenansatz von Astra ist deshalb strukturell interessant. Ich würde ihn vollständig prüfen lassen, aber anschließend weitere marginale LP-Rekorde zurückstellen. Bei 228/47 sind L1 und der Abgleich L2 noch offen. Astra benötigt dieses Ergebnis nicht als Voraussetzung.

**Konstruktionen:** Hier liegt das größte Entdeckungspotenzial. Fables Erhaltungssatz erklärt vorbehaltlich seiner Prüfung, weshalb 69/14 innerhalb der eingeschränkten Pappus-Klasse eine natürliche Grenze ist. Die entscheidende Frage lautet nun, wie man diese Klasse verlässt: nichtlineare Strukturen, Keime ohne private Terme oder grundsätzlich andere Kopplungen. Der Fall \\(m=13\\) ist dafür ein guter Prüfstein.

**Formattransfer:** Deutlich interessanter als vor dem heutigen Durchbruch. Jetzt gibt es einen positiven Konstruktionsmechanismus, den man übertragen könnte. Allerdings reicht die gelesene Grundlage nicht aus, um die Erfolgsaussichten für \\(p\ge4\\) zuverlässig zu bewerten. Daher zunächst nur ein Pilotauftrag.

## **Was trägt eine Veröffentlichung?**

| Ergebnis                                                     | Bedeutung                                           |
| ------------------------------------------------------------ | --------------------------------------------------- |
| Unterschreitung von 5m über jedem Körper                     | **Hauptergebnis**                                   |
| Exakte Ränge bei m = 14, 15, 16 einschließlich F₂ bei m = 16 | **Hauptresultate**                                  |
| Symbolische Verfahren über ℤ[1/2] und F₂(t)                  | Tragender Bestandteil der Körperunabhängigkeit      |
| Pappus-/Fano-Mechanismus und Verklebungssatz                 | Eigenständiger theoretischer Beitrag                |
| Pappus-Klassengrenze 69/14                                   | Wertvoll, sofern vollständig abgesichert            |
| Verbesserte untere Steigungen                                | Ergänzendes Resultat oder separate Veröffentlichung |
| Einzelne endliche Körper, erfolglose Suchläufe               | Anhang bzw. Forschungsdokumentation                 |

Die zwei übereinstimmenden Literaturprüfungen sprechen für die Neuheit des Hauptergebnisses.

## **Welche Linien ich streichen oder zurückstellen würde**

- **Zweite Rückkehr als isolierter Untergrenzenhebel:** Fable hat die strukturelle Begrenzung erklärt.
- **Weitere gewöhnliche Pappus-Ketten:** Ohne Umgehung des Erhaltungssatzes kein erkennbarer Mehrwert.
- **Weitere Einzelkörperprüfungen:** Durch die symbolischen Verfahren weitgehend überflüssig.
- **A₁₀/B₁₀/B₁₁:** Vorerst ruhen lassen. A₉ dagegen als begrenzten Restauftrag erhalten, weil eine exakte Rangbestimmung dort weiterhin eigenständigen Wert besitzt.
- **Allgemeines Fernziel Steigung 5:** Durch die Konstruktionen gegenstandslos geworden.

**Ressourcenverteilung für die nächsten Tage:** 40 % Veröffentlichung und Absicherung, 40 % Konstruktionen, 15 % Untergrenzenprüfung, 5 % Formattransfer.

Meine Empfehlung ist, den heutigen Durchbruch als abgeschlossenes erstes Publikationspaket zu behandeln. Die Suche nach der tatsächlich optimalen asymptotischen Steigung ist das anschließende Forschungsprogramm – keine Voraussetzung für die Veröffentlichung.

Lesestand: [main @ eb323751](https://github.com/Justus42/matmul-rank-n2m/commit/eb32375182363adbec9595075261206125b96931?utm_source=chatgpt.com). Alle sechs genannten Dateien gelesen, Astra auf dem angegebenen Sonderzweig. Quellen insbesondere: [Körper-Lesenotiz](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-fuenf/pappus/begleitchat-lesenotiz-pappus-koerper.md?utm_source=chatgpt.com), [Fable – Dichte](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-fuenf/pappus/claude/fable-dichte.md?utm_source=chatgpt.com), [Rückkehrhebel](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/claude/fable-354-73-hebel.md?utm_source=chatgpt.com), [Gegenlesung 228/47](https://github.com/Justus42/matmul-rank-n2m/blob/main/erkundung/steigung-150-31/claude/fable-gegenlese-228-47.md?utm_source=chatgpt.com), [Astra](https://github.com/Justus42/matmul-rank-n2m/blob/codex/astra-steigung-558-115/erkundung/steigung-150-31/astra-steigung-558-115.md?utm_source=chatgpt.com). Aufwand und Ressourcenverteilung sind meine strategischen Schätzungen. Keine eigene Rechnung, Beweisprüfung oder Repo-Änderung.