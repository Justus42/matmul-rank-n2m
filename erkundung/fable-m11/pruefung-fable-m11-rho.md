Außerhalb der Stufen, ungeprüft, kein Status.

# Lesenotiz des Chats zu `fable-m11-rho-antwort.md`

Claude Fable 5.2 hat die Antwort über die Claude Console geliefert, gestellt von Justus mit dem Auftrag `fable-m11-rho.md`. Gefragt war nach rk ρ ≥ 3 bei u = 3 (m = 11). Der Chat außerhalb der Stufen hat sie am 05.12.2026 gelesen. Das ist keine Prüfung nach Abschnitt 5.

## Inhalt

- **Ergebnis:** rk ρ ≥ 3 ist nicht hergeleitet. Die Ränge 1 und 2 sind weiter offen, ein Gegenbeispiel gibt es nicht.
- **Neu:**
  - **Bestätigung der Umformung.** Ψ = Id − N und rk ρ ≥ rk Ψ stimmen. Die Identitäten für die Blöcke N_i T_j allein schließen Rang 1 jedoch nicht aus (abstraktes Modell in §1).
  - **Die Schranke 3 ist scharf (§2).** Fable gibt eine zulässige Instanz mit u = 3, rk ρ = 3 und dim D_inv = 12 an. Sie ist eine direkte Summe aus einem Neunerblock (Kurve mit x³) und einem Dreierblock. Der Rechnerbefund „stets rk ρ ≥ 4“ war ein Stichprobeneffekt.
  - **Blockungleichung (§3).** Für dichte Stellenmengen gilt dim D_inv ≥ dim D⁽¹⁾ + dim D⁽²⁾. Lässt sich Ω so in vier Tripel zerlegen, dass jede Anfangsvereinigung dicht ist, folgt dim D_inv ≥ 12. Die kleinste offene Teilaussage hat dann sechs Stellen, dim V = 4 und u = 1.
  - **Duale Beschreibung von D_inv^⊥ (§4).**
  - **Die fehlende Aussage in drei gleichwertigen Fassungen (§5).** Es genügt (L) für eine generische Richtung, das heißt H(0,U) ∩ im Θ₀ = 0.

## Kontrolle des Chats

Fables Instanz aus §2 hat der Chat mit den Funktionen aus `claudecode-m11-dinv.py` nachgerechnet, mit x_ω = 1, …, 9, p = q = 1, r = 2 über GF(2³¹ − 1). Das Skript dazu ist `pruefung-instanz.py`. Rohausgabe:

```text
dim V 8 dim Umax 3
True zulaessig
{'kappa': 12, 'd': 12, 'u': 3, 'rho': 3, 'single_t': 3, 'zeros': 6, 'Ui': (4, 4, 4), 'nozero': (False, False, False)}
```

Damit ist (u, dim D_inv, rk ρ) = (3, 12, 3) bestätigt. Alle Voraussetzungen aus D §1 prüft die Funktion `check` ausdrücklich.

## Einordnung des Chats

- **Für (11,14) ändert die Scharfheit nichts am Schluss.** Benötigt wird dim D_inv ≥ 12 gegen dim W_I ≤ 11, und dim D_inv = 12 genügt. Eine Reserve gibt es aber nicht. Herleitungen mit dem Ziel „≥ 13“ oder „rk ρ ≥ 4“ scheiden aus.
- **Die kleinste offene Instanz ist klein:** sechs Stellen, dim V = 4, u = 1. Sie eignet sich für eine gezielte Rechnersuche bzw. für eine exakte Rechnung.
- Fable ist ein Claude-Modell. Eine Lesung durch ein anderes Modell, vor allem von §3, steht aus.
