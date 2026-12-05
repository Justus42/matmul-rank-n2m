Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Begleitchats zu `chatgpt-spaltenlemma.md`

**übernommen (Quelle)** — Kernaussagen: (1) Über jedem Körper gilt 3k ≤ R(m+k) − R(m) ≤ R(k) (Ausgabeprojektion bzw. Konkatenation). (2) Für einen festen Körper sind gleichwertig: R = 5m für alle m ≥ 3; R(m+1) ≥ R(m) + 5; R(m+5) ≥ R(m) + 25; und schon R ≥ 5m − o(m), weil ein einziges R(n) < 5n über Konkatenation R(tn) ≤ 5tn − t erzwänge. (3) Dichotomie für formatgetreue Restriktionen, die eine Spalte entfernen. (4) An den optimalen HK-Verfahren für m = 5 und 8 löscht keine solche Restriktion über GF(2) unmittelbar mehr als vier Summanden; die direkte Extraktionsstrategie scheitert also schon an optimalen Verfahren, die Rangungleichung selbst ist davon nicht berührt. (5) Kleinster offener Test: R(⟨3,2,9⟩) ≥ 45.

**hergeleitet (Prosa)** — Vom Chat nachgerechnet bzw. nachvollzogen: das Skript aus §5 mit Node lokal ausgeführt; Ausgabe identisch (900 bzw. 2304 Brent-Prüfungen, Maximum 4 in beiden Fällen). Die Gleichwertigkeit in (2) trägt: Aus R(n) ≤ 5n − 1 folgt R(tn)/(tn) ≤ 5 − 1/n, also widerspricht jedes R ≥ 5m − o(m). Damit genügt asymptotisch die Steigung 5 mit sublinearem Fehler; eine frühere Aussage des Chats im Gespräch („Steigung 5 reicht nicht“) war falsch.

**offen** — Nicht nachgerechnet: die Dichotomie (§2.4) und das Löschkriterium (§2.5). Der vorgeschlagene nächste Test (vier Löschungen plus Rangfaktorisierung je α-Typ) ist nicht ausgeführt.
