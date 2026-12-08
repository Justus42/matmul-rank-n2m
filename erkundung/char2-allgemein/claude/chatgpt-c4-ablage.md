Außerhalb der Stufen, ungeprüft, kein Status.

# A₉: Ablage der Route über den Koeffizientenspann C₄

**hergeleitet (Prosa)** — Empfehlung: **Ja, die Route über dim C₄ ≥ 7 als eigenständigen Versuch ablegen; (T23) als notwendigen Filter behalten.**

**hergeleitet (Prosa)** — Das GF(4)-Blocksystem aus dem Bericht von Claude Code entkräftet die schwache geometrische Fassung, auch nach Erweiterung auf GF(16). Mit den vollen Geradendaten einschließlich L8 ist dim C₄ ≤ 6 bereits zwingend, sodass die entgegengesetzte Schranke auf derselben Datenklasse lediglich deren Leerheit ausdrückt. Eine tragfähige notwendige Zwischenfassung mit eigenständigem Ranggewinn ist in der erlaubten kurzen Prüfung nicht erkennbar.

## 0. Lesestand

**übernommen (Quelle)** — `Justus42/matmul-rank-n2m`, `main`, Commit [`d8fa5ff3f2df8d5588e406c59942283ebe4c90e6`](https://github.com/Justus42/matmul-rank-n2m/commit/d8fa5ff3f2df8d5588e406c59942283ebe4c90e6). Datum: 08.12.2026.

**übernommen (Quelle)** — Lesebasis: Auftragsdatei `erkundung/char2-allgemein/claude/auftrag-chatgpt-c4-ablage.md`, `CLAUDE.md`, `versuche/V-Z2-kappe-zwei-v.md` und `claudecode-c4-blocksysteme.md` vollständig; `opus-gegenlesung-a9-typ3.md` §§4–5 und `chatgpt-a9-typ3.md` §§3–4. Die drei letztgenannten Berichte liegen unter `erkundung/char2-allgemein/claude/`.

**hergeleitet (Prosa)** — Die gezielte Auftragsliste hat Vorrang vor den allgemeinen Lese- und Commit-Anweisungen in `CLAUDE.md`: keine gesperrte Datei geöffnet, keine Repo-Änderung. Beim technischen Abruf der Opus-Datei wurde auch ihr Anhang ausgegeben; er wurde nicht für die Beurteilung herangezogen. Frühere Projektkontexte wurden eingeblendet, aber nicht als Sachgrundlage verwendet. Keine neuen Modellabfragen, keine Subagenten, kein numerischer Suchlauf; nur Kontrolle der Dimensionsbilanz aus den genannten Abschnitten. Das Skript von Claude Code wurde nicht erneut ausgeführt.

## 1. Trägt der Schluss?

**hergeleitet (Prosa)** — Ja, als Ablageentscheidung für die bisherige Route; nein, falls daraus die Unmöglichkeit *jeder* künftigen Zwischenfassung gefolgert werden soll. Die beiden Enden der Argumentation sind verschieden stark.

### 1.1 Die Dimensionsbilanz, insbesondere mehrere defekte Geraden

**hergeleitet (Prosa)** — Sei E der Bildraum der Abbildung ℓ ↦ ℓ∘F₄ in S₄; dim E = dim C₄. Für zehn kubisch unisolvente Normalen ist ev₄ surjektiv und dim ker ev₄ = 15 − 10 = 5 (Multiplikation mit einer auf den Normalen nicht verschwindenden Linearform, gegebenenfalls nach Körpererweiterung). Setzt man r = dim span{F₄(n_L) : L ∈ Ω}, so gilt exakt

    dim C₄ = dim(E ∩ ker ev₄) + r ≤ 5 + r.

Dies ist die transponierte Rangbilanz der Auswertungen aus (T22)/(T23), keine neue untere Rangschranke.

**hergeleitet (Prosa)** — L7 liefert F₄(n_L) = 0 an den nichtdefekten Geraden. Für eine einzige defekte Gerade folgt r ≤ 1 schon daraus. Bei t ≥ 2 defekten Geraden liefert L3 zusammen mit L4 lediglich F₄(n_L) ∈ D⁺ mit dim D⁺ = 3 und daher r ≤ min(t,3). Das gibt für t = 2 die Schranke sieben und für t ≥ 3 die Schranke acht, nicht sechs. Erst L8 bzw. (T17) liefert die gemeinsame Richtung F₄(n_L) = σ_L Tk und damit r ≤ 1 für beliebiges t. Ein gemeinsamer dreidimensionaler Raum ist nicht mit einer gemeinsamen Bildgeraden gleichzusetzen.

**hergeleitet (Prosa)** — Die in §1.3 des Blocksystemberichts gezogene Folgerung trägt somit mit L6–L8, nicht allgemein mit L6–L7 und L4. Schon die geometrische Ersatzbedingung „alle F₄(n_L) spannen höchstens eine Dimension“ würde L8 für diese Rangbilanz ersetzen. Auf einer Datenklasse mit dieser Bedingung, zehn unisolventen Normalen und der geforderten Typ-III-Konfiguration ist dim C₄ ≥ 7 äquivalent zur Nichtexistenz dieser Datenklasse. Das ist nicht automatisch der volle A₉-Ausschluss in umgekehrter Richtung: Die reduzierte geometrische Datenklasse kann größer sein als die tatsächlich realisierbaren A₉-Präsentationen. Ihre Leerheit könnte durchaus einen einfacheren hinreichenden Weg bieten; dafür liegt aber keine Herleitung vor.

### 1.2 Reichweite des Gegenbeispiels und O1–O4

**übernommen (Quelle)** — Claude Code, §§3.1–3.4: sieben Zweier- und drei Einerblöcke, zehn verschiedene nichtkollineare Dreiecke, zehn gewählte Typ-III-Ecken an fünf Blöcken, eine defekte Gerade L, |K| = 9, dim D⁺ = 3, dim C₄ = 6. Die berichtete Koeffizientenrechnung gilt über GF(4) und GF(16). Es gibt nur sieben Geraden mit mindestens drei markierten Blöcken und nur eine passende defekte Gerade; die acht Normalen haben kubischen Rang acht. Keine Ergänzung zu zehn Ω-Geraden im angegebenen System.

**hergeleitet (Prosa)** — Die offenen Ablesepunkte aus §1.4 ändern das Urteil unterschiedlich:

- **O1:** Paarweise verschiedene Dreiecke sind im Beispiel vorhanden. Ob Wiederholungen in der Zielklasse erlaubt sind, kann das Beispiel gegen die betrachtete schwache Fassung nicht entkräften.
- **O2:** Die konkrete Lage von Q und die tatsächlichen lokalen Spektralwerte fehlen. Rein kombinatorisch ist die Belegung robust: Streicht man die an einem beliebigen einzelnen Block gewählten Typ-III-Ecken, bleiben mindestens sechs Dreiecke an mindestens vier anderen Blöcken (höchstens vier der zehn Ecken liegen am selben Block). Das ersetzt weder die Konstruktion von Q noch die wirklichen Typ-III-Bedingungen; es betrifft nur den Blockersatz von B6.
- **O3:** L9 wurde nicht geprüft. Die Projektionen der z_ω sollen jedes X_P spannen; das ist weder eine automatische Konsequenz der direkten Summe noch dieselbe Aussage über Tz_ω (T3 §3). Wegen der fehlenden Ω-Ergänzung ist hier ohnehin keine volle Realisierung vorhanden. Das Beispiel trifft keine um L9 erweiterte Aussage.
- **O4:** Die 21 berichteten Vektoren vollen Trägers liegen bereits über GF(4); dieser Existenzpunkt bleibt bei Erweiterung auf GF(16) erhalten. Das liefert noch kein k mit der wirklichen Darstellung D⁺ = ⟨k,Tk,Nk⟩ und keine elf verschiedenen Spektralwerte samt ihren Gleichungen.

**offen** — Die O3-Frage und die volle Realisierbarkeit bleiben außerhalb der Gegenbeispielaussage. Auch L4 für mehrere defekte Geraden wird durch ein Beispiel mit nur einer nicht entschieden. Das Gegenbeispiel ist ein Einwand gegen die schwache Blockaussage von Opus §5, kein Gegenmodell zur ursprünglichen A₉-Kappe.

## 2. Zwischenfassung und Abbruch

**hergeleitet (Prosa)** — Der Vorschlag „mindestens neun Geraden mit drei markierten Blöcken und unisolventen Normalen“ hat zwei Schwierigkeiten. Neun Normalen können nicht für den zehndimensionalen Kubikraum unisolvent sein; sinnvoll ist unabhängige Kubikauswertung vom Rang neun. Die Quartikauswertung hat dann ebenfalls Rang neun (dieselbe Linearformargumentation wie oben). Drei markierte Blöcke je Gerade erzwingen nach §1.3 jeweils F₄(n_L) = 0; daher liegt E im sechsdimensionalen Auswertungskern. Bereits diese Neun-Geraden-Fassung erzwingt also dim C₄ ≤ 6, nicht ≥ 7. Zudem ist die Existenz von neun solchen Geraden für A₉ mit mehreren defekten Geraden nicht aus L6–L7 ableitbar; L7 ist als U_L ⊆ X_L formuliert und enthält auch die Ausnahmegeraden.

**hergeleitet (Prosa)** — Die rein formale Lockerung auf acht markierte Geraden mit unabhängigen Kubikauswertungen hätte einen siebendimensionalen Quartikkern. Sie würde dem Zielrang sieben nicht schon numerisch widersprechen. Auch die Fassung mit zehn Normalen, gemeinsamem D⁺, mehreren defekten Geraden und ohne L8 vermeidet die automatische Schranke sechs. Beides sind lediglich Abgrenzungen des Suchraums, keine hinreichenden Zwischenfassungen: Weder ist die Acht-Geraden-Anforderung im gesamten Zielprofil gesichert noch liefert die gelockerte Mehrdefektfassung eine untere Rangschranke. Dass das vorliegende Beispiel nur sieben markierte Geraden besitzt, genügt nicht, um alle anderen Systeme mit kleinem Rang auszuschließen.

**offen** — Keine konkrete, als notwendig ausgewiesene Zwischenbedingung mit gesichertem Ranggewinn auf sieben. Teilfrage 2 erhält deshalb kein Ja. Nach der Abbruchregel endet die Untersuchung hier: keine neue Herleitung von dim C₄ ≥ 7, keine Minorenklassifikation, keine Suche über weitere Körper. (T17)–(T23) bleiben als Tests erhalten; die alternative Quartikfassung mit den f_{βi} erhält hier kein eigenes Urteil.

## 3. Fertiger Entwurf für `versuche/V-C4-a9-koeffizientenspann.md`

---

Außerhalb der Stufen, ungeprüft, kein Status.

# V-C4: Koeffizientenspann bei A₉, u_Ω = 7, ρ = 3

- **Ziel:** Im Spektralprofil 10 × (1,3) + 1 × (1,4) die Kappe von einem Typ-III-Zweierblock außerhalb Q über dim C₄ ≥ 7 erreichen; mit (S18) das Profil ausschließen. **übernommen (Quelle)** — `chatgpt-a9-typ3.md` §4.
- **Idee:** **übernommen (Quelle)** — C₄ ist der Koeffizientenspann von F₄(n) = A_n(alt(n) ⊗ n^[2]) und hängt nur von der direkten Blockzerlegung ab. Die gemeinsame Defektgleichung (T17) und die kubische Unisolvenz geben (T23), dim C₄ ≤ 6. Eine entgegengesetzte geometrische Schranke sollte von den zwei Typ-III-Blöcken bzw. den von ihnen erzwungenen Blockbedingungen kommen (`opus-gegenlesung-a9-typ3.md` §§4–5).
- **Woran es scheiterte:** **übernommen (Quelle)** — `claudecode-c4-blocksysteme.md` §3 liefert ein GF(4)-System (auch über GF(16)) mit sieben Zweierblöcken, drei Einerblöcken, zehn Dreiecken, fünf gewählten Typ-III-Blöcken im Blockersatz und dim C₄ = 6. Es erfüllt die betrachteten schwachen Bedingungen, kann aber nicht zu zehn Ω-Geraden ergänzt werden. **hergeleitet (Prosa)** — Mit L6–L8 ist die Schranke sechs automatisch; eine untere Schranke sieben auf derselben Datenklasse wäre deren Leerheitsaussage. L4 ohne L8 reicht bei mehreren defekten Geraden dafür nicht. Eine tragfähige Zwischenfassung wurde im Ablageauftrag nicht gefunden.
- **Was man daraus lernt:** **hergeleitet (Prosa)** — (T23) als notwendigen, rein blockgeometrisch berechenbaren Rangfilter behalten. Die gemeinsame Bildgerade aus (T17), nicht allein der gemeinsame dreidimensionale Defektraum, ist für die Mehrdefektbilanz entscheidend. Neun unabhängig ausgewertete markierte Geraden erzwingen schon dim C₄ ≤ 6. Eine Wiederaufnahme der unteren Rangroute braucht zusätzliche, eigenständig wirksame notwendige Bedingungen, nicht nur den Ausschluss des bekannten GF(4)-Beispiels.
- **Nicht abgedeckt:** **offen** — L9, volle Spektral- und Operatorbedingungen, tatsächliche Lage von Q, Realisierung von k,Tk,Nk, Zwischenfassungen mit partiellen Geradendaten und mehreren Defekten, symbolischer Ort dim C₄ ≤ 6 über Erweiterungskörpern; die alternative f_{βi}-Route und der ursprüngliche A₉-Ausschluss. Die Ablageempfehlung gilt nicht als allgemeines Unmöglichkeitsresultat.
- **Runde und Datum:** **übernommen (Quelle)** — außerhalb der Stufen, 08.12.2026; Berichte `chatgpt-a9-typ3.md`, `opus-gegenlesung-a9-typ3.md`, `claudecode-c4-blocksysteme.md` und `chatgpt-c4-ablage.md` unter `erkundung/char2-allgemein/claude/`. **hergeleitet (Prosa)** — Ablage empfohlen auf Lesestand `d8fa5ff3f2df8d5588e406c59942283ebe4c90e6`; Entscheidung durch Justus steht aus.
