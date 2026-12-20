Außerhalb der Stufen, ungeprüft, kein Status.

# n2m-Schrankenatlas: Gerüst v0.1

Autor: OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Entwurf zur Übergabe an Claude, keine Repo-Änderung. Lesestand: [main bei 62c621739cb2debfe3677f8faad6d3bdbdb546fc](https://github.com/Justus42/matmul-rank-n2m/commit/62c621739cb2debfe3677f8faad6d3bdbdb546fc). Die Startzellen sind aus den verlinkten Quellen übernommen, nicht neu formal geprüft. Kein Anspruch auf vollständige Literaturabdeckung.

| Was der Atlas zeigt | Erste Fassung | Nicht darin |
|---|---|---|
| **Ranglandkarte**: Was ist exakt, was liegt noch um eins auseinander? | ⟨3,2,m⟩ bis 16; danach ⟨4,2,m⟩ und ausgewählte Nachbarn | Kein pauschales „bester bekannter Weltstand“ ohne datierte Literaturprüfung |
| **Schranken für ganze Familien**: Welche Formel liefert welche Zelle? | Yang, Hopcroft–Kerr, B‑040, B‑043/Pappus, B‑044 | Keine doppelte Pflege von Einzeltabelle und Beweissätzen |
| **Forschungsansicht**: Welche Eingänge würden eine offene Zelle schließen? | Binärer Dreizehner, 4‑2‑5 in Charakteristik 2, danach bestätigte Abstand‑eins‑Fälle | Keine ungeprüfte Zahl als abgesicherter Tabellenwert |
| **Asymptotik**: Welchen exakten Grenzwert kennen wir, welche Steigung bleibt offen? | Eigene Seite für ⟨3,2,m⟩; Ivanov als externe Referenz für den weiteren Bereich | Keine Grenzränge oder Laufzeitaussagen im Rangregister |

## 1. Leseregeln und Umfang

- Ein Format ⟨n,p,m⟩ bedeutet \(n\times p\) mal \(p\times m\). Erfasst wird der **exakte bilineare Tensorrang** über einem angegebenen Körper. Der interne Schlüssel verwendet die sortierte Tripelmenge mit Wiederholungen; die Anzeige behält die vertraute Orientierung, etwa ⟨3,2,13⟩. Eine Familienformel wird zuerst in ihrer ursprünglichen Orientierung ausgewertet, samt allen Bereichsbedingungen.
- Körperbedingungen explizit: **alle Körper**, **\(\mathbb F_2\)**, **\(|K|\ge3\)** und bei Bedarf **\(\operatorname{char}K=2\)** oder **\(\operatorname{char}K\ne2\)**. Diese Ansichten überlappen. \(\mathbb F_4\) liegt zugleich in Charakteristik 2 und in \(|K|\ge3\). Ein Verfahren über \(\mathbb F_2\) überträgt sich auf Erweiterungen, eine Untergrenze geht für Körpererweiterungen in der anderen Richtung. Nicht von einem Einzelfeld auf eine Körperklasse verallgemeinern.
- Jede Tabellenzelle zeigt \(L\le R_K\le U\). Für eine Körperklasse ist das ein **für jeden Körper der Klasse gültiges** Intervall. \(L=U\) heißt exakt für diese Klasse. \([L,U]\) mit \(U-L=1\) heißt „ein Produkt offen“, nicht „beide Werte kommen vor“. Ein Strich heißt „nicht erfasst“, nicht „unbekannt in der Literatur“.
- Unter- und Obergrenze werden **getrennt** belegt. Interner Prüfstatus, Belegart und externe Registrierung sind drei getrennte Angaben. Palomar ist weder unabhängiges mathematisches Peer Review noch ein Prioritätsnachweis.

## 2. Ranglandkarte: Pilotzellen

**Beispielansicht, keine abschließende Rangliste.** Kürzel unter der Tabelle. Für die Vollfassung zu jeder Seite einen direkten Satz- oder Zertifikatslink anzeigen.

| Format | Körperbedingung | L | U | Delta | Unterseite / Oberseite |
|---|---|---:|---:|---:|---|
| ⟨3,2,7⟩ | alle | 35 | 35 | 0 | R‑327 / R‑327 |
| ⟨3,2,8⟩ | alle | 40 | 40 | 0 | R‑328 / R‑328 |
| ⟨3,2,12⟩ | alle | 59 | 60 | 1 | B‑040 / Hopcroft–Kerr |
| ⟨3,2,13⟩ | \(\mathbb F_2\) | 64 | 65 | 1 | B‑040 / Hopcroft–Kerr |
| ⟨3,2,13⟩ | \(|K|\ge3\) | 64 | 64 | 0 | B‑040 / B‑043 |
| ⟨3,2,16⟩ | alle | 79 | 79 | 0 | B‑043 / B‑043 |
| ⟨4,2,4⟩ | alle | 26 | 26 | 0 | R‑424 / R‑424 |
| ⟨4,2,5⟩ | \(\operatorname{char}K\ne2\) | 32 | 32 | 0 | B‑044 / B‑044 |
| ⟨4,2,5⟩ | \(\operatorname{char}K=2\) | 32 | 33 | 1 | B‑044 / Hopcroft–Kerr |

**Quellen der Startzellen.** [Projekt-README am Lesestand](https://github.com/Justus42/matmul-rank-n2m/blob/62c621739cb2debfe3677f8faad6d3bdbdb546fc/README.md#results) für R‑327, R‑328, R‑424, Hopcroft–Kerr und die Pappus-Zellen; [B‑040, PALOMAR‑2026‑12‑10‑000009](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-10-000009&version=1); [B‑043, PALOMAR‑2026‑12‑16‑000056](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-16-000056&version=1); [B‑044, PALOMAR‑2026‑12‑19‑000180](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-19-000180&version=1) und [Projektstatus](https://github.com/Justus42/matmul-rank-n2m/blob/62c621739cb2debfe3677f8faad6d3bdbdb546fc/STATUS.md#stand). Die README-Passage „Other formats“ und der spätere B‑044-Nachweis sind getrennt zu datieren; älteren Text nicht stillschweigend zur aktuellen Statusquelle machen.

## 3. Belegregister: einmal pflegen, mehrfach anzeigen

Ein Datensatz pro **Aussage**, nicht pro Tabellenzelle. Vorhandenes Register bzw. bestehende Beleg-IDs übernehmen; keinen zweiten Statuskanal erfinden. YAML-Beispiel, keine neue ID-Vergabe:

~~~yaml
- id: B-040-yang-plus-eins
  object: exact_tensor_rank
  direction: lower
  format_family: [3, 2, m]
  range: "m >= 12"
  field: all
  rhs: "ceil((24*m+7)/5)"
  evidence:
    kind: lean_theorem
    declaration: MatMulRank.rank_three_two_yang_plus_one
    source: PALOMAR-2026-12-10-000009
    commit: "<Commit des Belegs, nicht einfach aktuelles main>"
  project_status_ref: B-040
  registration: {id: PALOMAR-2026-12-10-000009, version: 1}
~~~

Für jede Obergrenze analog: Konstruktion/Zertifikat, gültiger Koeffizientenring oder Körper, Termzahl, Prüfer und Prüfcommit. Bei Familien oder Transfers zusätzlich Regel und Abhängigkeits-IDs. Belegarten etwa Lean-Satz, exakt geprüftes Zertifikat, externe Originalquelle, Prosa mit Gegenlesung, Recherchekandidat. Negative Flips/SAT-Stichproben betreffen nur den dokumentierten Suchraum; sie sind keine Ranguntergrenzen. Ein exakter Wert entsteht erst durch zwei tragfähige Seiten derselben Zelle.

### Familien und Ableitungen (Startbestand)

| Familie | Aussage | Einsatz im Atlas |
|---|---|---|
| ⟨3,2,m⟩, \(m\ge12\) | \(R\ge\lceil(24m+7)/5\rceil\), alle Körper | B‑040; endliche Unterseite |
| ⟨3,2,m⟩ | \(34R\ge165m\), alle Körper; \(335R\ge1626m\), falls \(\operatorname{char}K\ne2\) | B‑043; bei jeder Breite mit anderen Schranken maximieren |
| ⟨3,2,m⟩, \(m\ge3\) | \(R\le5m-\lfloor m/16\rfloor\), alle Körper; \(R\le5m-\lfloor2m/25\rfloor\), falls \(|K|\ge3\) | B‑043; direkte Zertifikate dürfen die Oberseite weiter senken |
| Zerlegung der langen Seite | \(R_K(n,p,m_1+m_2)\le R_K(n,p,m_1)+R_K(n,p,m_2)\) | Abgeleitete Oberseite mit gespeicherter Blockliste; nur für gemeinsam gültigen Körperbereich |

Weitere Abschnitte: **allgemeine Untergrenzen** (Yang/Stapleton und B‑044 mit genauer Reichweite); **Konstruktionen** (Katalogschemata, Schnitte, Blocksumme); **Grenzsteigungen und Körperabstand** (separat). Bei ⟨3,2,m⟩: B‑043 gibt \(165/34\le L_K\le79/16\) allgemein, \(L_K\ge1626/335\) in Charakteristik ungleich 2 und \(L_K\le54/11\) für \(|K|\ge3\). Der exakte Grenzwert ist offen. [Ivanovs registrierter Beweisstand](https://github.com/AIV5/mmfield/tree/bc810e8e43669350aeabc5fea2554a55907694b2) als externe Referenz, nicht als Ersatz für die offenen Zellen. Seine allgemeine Aussage zum zweiten Rangterm setzt \(n+p\ge6\) voraus.

## 4. Forschungsansicht und erste Umsetzung

1. **V0:** ⟨3,2,m⟩ für \(m=2,\dots,16\) aus dem geprüften Bestand und datierten Primärquellen auffüllen. \(\mathbb F_2\) und \(|K|\ge3\) dort getrennt zeigen, wo es einen Unterschied macht. Den 45er für \(m=9\) nach seinem tatsächlichen Belegstatus führen, nicht aus „Lean-Datei vorhanden“ hochstufen.
2. **V1:** ⟨4,2,m⟩, \(m=4,\dots,11\), und ausgesuchte Nachbarformate. Erst nach beidseitigem Quellenabgleich in die Abstand‑eins‑Liste übernehmen. Spaltenschnitte bei \(m=96,97,98,195,196,197\) als eigene Ableitungsliste mit Zertifikaten und Status aufnehmen, nicht als exakte Ränge.
3. **Pro offenem Feld nur ein nächster Schritt:** z. B. ⟨3,2,13⟩/ \(\mathbb F_2\): „64er konstruieren oder \(R\ge65\) beweisen; Restgeraden-Pilot ist ein Modelltest.“ Bei ⟨4,2,5⟩/Charakteristik 2 die Körperfrage explizit lassen. Nicht jede Abstand‑eins‑Zelle ist ein gleich guter Auftrag.
4. **Beim Pflegen prüfen:** Duplikate unter Tensorpermutation; anwendbare Körperbedingungen beider Seiten; ausgefüllte Quellenlinks; \(L\le U\); gültige Breiten und Rundungen; commitgenaue Belege; kein Kandidat in der abgesicherten Ansicht. Wenn \(L>U\), Import stoppen und die beiden Belege gegeneinander prüfen.
5. **Ausgabe klein halten:** eine Ranglandkarte, eine Familienseite und eine Liste von Lücken. Maschinenlesbare Erzeugung erst nach diesem Pilot. README und bestehendes Statusregister bleiben die Statusinstanz; der Atlas ist eine daraus abgeleitete Lesesicht.

**Fertig für die erste Runde**, wenn jede Pilotzelle zwei nachspielbare Quellenwege oder einen offen ausgewiesenen fehlenden Beleg hat. Nicht warten, bis der ganze Katalog erfasst ist.

