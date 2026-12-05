Außerhalb der Stufen, ungeprüft, kein Status.

# Lesung zu chatgpt-36 (Zwischenstand zu (A9.10), Abbruch)

Gegenstand: `erkundung/steigung-150-31/quadratisch/chatgpt-36-m11-a910.md` (ChatGPT, GPT 6.2 Sol, Prompt vom Chat, Auftrag C36). Die Datei ist unverändert abgelegt, so wie Justus sie übergeben hat. Justus hat den Auftrag nach etwa zehn Stunden Laufzeit abgebrochen. Die Datei ist der Zwischenbericht, den er danach angefordert hat. Gelesen am 05.12.2026 vom Chat außerhalb der Stufen. Das ist keine Prüfung nach Abschnitt 5.

**Ergebnis:** Für (A9.10) gibt es weder ein Gegenbeispiel noch eine Herleitung. Der Zwischenbericht enthält zwei brauchbare Punkte:

1. **Korrektur an der Vorbemerkung des Chats.** Der Chat hatte im Auftrag geschrieben, der gewöhnliche Spaltenrang zwölf „kann nie greifen“, weil dim 𝒟(U_H) ≤ 11 gelte. Das stimmt nur im vollständigen Verfahren, (36.2). Die Voraussetzungen von (A9.10) selbst enthalten diese Schranke nicht. Ein Beweis durch Widerspruch kann deshalb gerade zeigen, dass schon die isolierten Ω-Daten dim 𝒟 ≥ 12 erzwingen. Dieser Weg ist zulässig. ChatGPT hat hier recht, die Vorbemerkung war zu stark.
2. **Ansatz (36.3)–(36.4).** Die H-Paare liegen möglicherweise schon im Raum der inversen Paare: 𝒟(U_H) = D_inv. Das ist nicht kontrolliert. Wenn es stimmt, hängt die Überdeckungsfrage nur noch an der Inversen der Paarabbildung.

**Offen dargelegt:** In seinen Arbeitsmeldungen hatte ChatGPT exakte Rechnungen erwähnt. Dafür gibt es weder Code noch Ausgabe, und der Bericht nennt diese Meldungen selbst „zu weitgehend“. Ein numerischer Befund in die eine oder andere Richtung liegt damit nicht vor.

## Nachgerechnet

Nichts Neues zum Nachrechnen. Die Inklusion (36.2) folgt aus A9 §4. Die logische Unterscheidung in §1 ist richtig.

## Einordnung

(A9.10) ist eine Rangaussage für Matrixbüschel über einem Raum mit vielen Bedingungen. Ein frei laufendes Chatfenster hat dafür zehn Stunden lang kein reproduzierbares Ergebnis geliefert. Für einen weiteren Versuch sollte der Auftrag aus zwei Teilen bestehen. Zuerst soll ein Skript zulässige Ω-Daten konstruieren, mit Code und Ausgabe. Danach kommt der Rang von D_inv. Vorher wäre (36.4) zu klären.

## Formales

Die Datei beginnt mit der Statuszeile. Jeder Absatz trägt eine Marke. Die Wörter „bewiesen“ und „gelöst“ kommen nicht vor. Der Lesestand nennt den Main-SHA.
