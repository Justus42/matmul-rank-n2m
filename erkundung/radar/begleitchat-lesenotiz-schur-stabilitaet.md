Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats: Fables Methodenradar „Schur-Produkte und lineare Stabilitätssätze“

Bericht: `erkundung/radar/fable-schur-stabilitaet.md` (Fable, Claude-App, Lesestand `969e374`). Auftrag: `erkundung/radar/auftrag-fable-schur-stabilitaet.md`. Der Begleitchat hat den Bericht durchgesehen und die Zahlen nachgerechnet. Die Herleitungen hat er nicht gegengelesen.

## Kern

- **Die Abgrenzung zum Pappus-Urteil.** Das frühere negative Urteil bleibt richtig: Die Secret-Sharing-Literatur behandelt große Produkte. Für Untergrenzen fällt das Urteil trotzdem anders aus. Auf der **Primärseite** (A·B′, Aʲb) ist dim Aʲb die Hilbertfunktion der Punktmenge von A. Kneser gibt dort die untere Schranke, Macaulay die obere und Vosper/Castelnuovo den Gleichheitsfall (Reed–Solomon, verdrehte Kubik). Auf der **Dualseite** (BLOCK, K-DG) hilft nichts davon, weil dort SN fehlt.
- **Zwei Lemma-Vorschläge für m = 6, 7**, Gruppe „Kette ohne K7-Ende“:
  - **MAC-K:** m + l ≤ h₂^⟨2⟩ + 4(m + 1 − h₂) mit h₂ = dim A²b. Daraus folgt l ≤ 3m − 13. Das widerspricht [7,4,2] (m = 6) und [8,4,2] (m = 7).
  - **VOS-W:** Ist W auf einem Zweiraum scharf, so ist A auf dem Träger Reed–Solomon. Das widerspricht [8,5,3] (m = 7).
  - Betroffen sind 15 Zustandszeilen, davon 6 nur im Zweig c′ = 1. Die Zweige c′ = 2, 3 bleiben offen.
- **K∞:** dim AʲB′ ≥ 3j + dim B′, unter dim E₀/B = 1. Dieses Lemma fasst W, K7 und das K7-Ende zusammen. Die drei offenen Kurzketten erfüllen es mit Gleichheit oder mit Abstand eins. Deshalb greift dort ein Satz über den Gleichheitsfall.
- **Astras Rechtecklemma** ist im Kern der Vosper-Satz für MDS-Codes (Mirandola–Zémor) zusammen mit der B4-Ableitung (V-B4).
- **Fehlanzeigen mit Begründung:**
  - m = 6, 7 bei Δ ≥ 3 ohne Sättigung: Lemma 2 scheitert an einer Grassmann-Zählung.
  - ⟨5,2,5⟩, Zustände 71 und 75: Die Blockstruktur ist ausgeschöpft.
  - Stapleton bei p = 3: Das Gegenmodell erfüllt Kneser mit Gleichheit.
  - Steigung über 6: Vosper und Freiman reichen bei dim A = 4 nur bis p_* ≤ 4. Ihre Extremalobjekte sind das lokale Auswertungsmodell.
  - Für 82/κ2 nennt Fable statt eines Schur-Satzes die Klassifikation der Matrizenräume vom Rang ≤ 2 (Trichotomie, aus dem Gedächtnis).
- **Selbstkorrektur:** „SN erzwingt Unzerlegbarkeit kleiner Produkte“ ist falsch. Gegenbeispiel: generische MDS-Codes.

## Nachgerechnet vom Begleitchat

- **Macaulay-Werte:**
  - 7 = C(4,2) + C(1,1) ergibt 10 + 1 = 11.
  - 8 = C(4,2) + C(2,1) ergibt 10 + 3 = 13.
  - 9 = C(4,2) + C(3,1) ergibt 10 + 6 = 16.
  - 10 = C(5,2) ergibt C(6,3) = 20.
- **MAC-K an den Ketten:**
  - m = 6, l = 6: 12 > 11 + 0.
  - m = 7, l = 9: 16 > max(11 + 4, 13 + 0) = 15.
  - Allgemein: h₂ = 7 gibt m + l ≤ 4m − 13, also l ≤ 3m − 13.
- **VOS-W an [8,5,3]:** m + l = 13 > dim Pol≤10 = 11.

## Zum Einordnen

- **Wo die Gegenlesung ansetzen soll:**
  - Lemma A, Schritt 2 (die Kodimensionszählung in E₀);
  - Lemma B, Schritte 3 und 4, mit dem Fall N_τ ≤ 8;
  - die Zuordnung Profil ↔ Kette ↔ l zu `ausgabe.txt`;
  - S3 über k(z).

  Die Verschärfungen über Gotzmann werden für die Anwendungen nicht gebraucht.
- **Unstimmigkeit in der Vorsortierung.** Fable meldet sie: Die Prosa in `opus-vorsortierung-4m-m6-m7.md` (Zeile 256) führt (4,7,11,1,1) bei m = 6 unter „Kette ohne K7-Ende“. Laut Programmausgabe hat das Profil κ = 1, und offen ist dort nur der Zweig c′ = 2. Die Gegenlesung soll das klären.
- **82/κ2.** Fables Trichotomie hat drei Fälle: (0,2)-Kompression, (1,1)-Kompression und den schiefen Fall. Neon schließt 82 in #1377 über eine Koszul-Alternative mit nur zwei Fällen, (A) und (B′). Ob der schiefe Fall dort mit abgedeckt ist, ist eine Frage an die Gegenlesung von #1377.
- **Methodisch.** Am weitesten trägt das Muster „Normalform durch Struktursatz, dann B4-Ableitung gegen die Normalform“. Für die Steigung über 6 fehlt der Struktursatz in der nötigen Reichweite.

**Nächster Schritt:** Gegenlesung durch Opus mit Abgleich am Programm der Vorsortierung (`erkundung/n2n/auftrag-opus-gegenlesung-fable-schur.md`).

## Nachtrag 16.12.2026, 17:35: Opus liest K∞, MAC-K und VOS-W

**Claude Code, Opus 5.5** (`erkundung/n2n/opus-gegenlesung-fable-schur.md`, #1379). Alle drei Lemmata **tragen**.
- **K∞:** Kneser ist auf dem Träger von T anzuwenden, nicht in ganz F^r. Das ist nur eine Präzisierung.
- **MAC-K:** Schritt 2 stimmt. „l ≤ 3m − 13“ gilt nur für h₂ ≤ 44, für m = 6, 7 ohne Belang. Die Gotzmann-Verschärfung ist nicht nachgelesen und wird nicht gebraucht.
- **VOS-W:** Trägt einschließlich N_τ ≤ 8, wenn τ₁ als tatsächlich angenommener Wert gewählt wird.

Am Programm geprüft: Die Voraussetzungen liegen an allen 15 Zeilen vor, und Fables Tabelle stimmt. Bei (4,7,11,1,1) hat Fable recht, die Prosa der Vorsortierung ordnete es falsch ein.

**Neue Zählung:** 9 Zustände fallen ganz. Offen bleiben **62 bei m = 6** (vorher 66, minus 1 durch Astra s0, minus 3) und **25 bei m = 7** (vorher 31). Die Gruppe „Kette ohne K7-Ende“ ist leer.

**Nebenbefund (Opus, prüfbedürftig, §8):** Im SL-Fall ersetzt die Eigenvektorform aus Rest6 §3.2 bzw. 4212 §4.4 die Schranke P5 schon bei s ≥ 1. Trägt das, fallen bei m = 6 sechs weitere Zustände, offen blieben 56. Einer Gegenlesung außerhalb von Claude vorzulegen, gebündelt mit dem nächsten Schritt bei m = 6, 7.
