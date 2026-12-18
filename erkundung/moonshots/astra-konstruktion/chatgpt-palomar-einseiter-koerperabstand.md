Außerhalb der Stufen, ungeprüft, kein Status.

# A sharp finite-field gap in the asymptotic rank of rectangular matrix multiplication

**Palomar-Einseiter für Claude.** Entwurf von OpenAI ChatGPT (dot assistant; genaue Modellversion nicht verifiziert). Lesestand: [n2m-main ca59059](https://github.com/Justus42/matmul-rank-n2m/tree/ca590595a2ba8933b6e4a3106832556176aee4b0/). Keine Einreichung und keine Änderung an Stufe 17.

## Abstract (English)

Fix \(n,p\), and let \(L_K(n,p)\) be the limit of the ordinary tensor rank of \(\langle n,p,m\rangle\) divided by \(m\) as \(m\to\infty\). For \(n,p\ge3\), and for \(\min(n,p)=2\) with \(\max(n,p)\ge4\), we show that \(L_K(n,p)=n+p\) over every infinite field. Over \(\mathbb F_q\), the difference \(L_{\mathbb F_q}(n,p)-(n+p)\) is positive and of order \(1/q\) as \(q\) grows, with \(n,p\) fixed. The upper bounds come from exact bilinear algorithms obtained by combining the polynomial product rule with interpolation. The lower bounds over finite fields use Frobenius in the Brent identities to limit the length of return chains. For example, \(L_{\overline{\mathbb F}_2}(3,3)=6\), whereas \(L_{\mathbb F_2}(3,3)\ge6+1/13\). The separation is thus within the same characteristic and concerns ordinary tensor rank, not border rank.

## Satztabelle und Beweiskarte

\(R_K(n,p,m)\) bezeichnet gewöhnlichen Tensorrang. Der Grenzwert \(L_K\) existiert nach Fekete: Zwei Spaltenblöcke lassen sich mit der Summe ihrer Ränge multiplizieren.

| Aussage | Geltungsbereich | Eingang und Prüfstand |
|---|---|---|
| \(L_K(n,p)=n+p\) | \(K\) unendlich; \(n,p\ge3\) oder \(\min(n,p)=2,\max(n,p)\ge4\) | [Astra §§1–2](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/moonshots/openrouter/astra-steigung-n2m.md) liefert \(R_K(n,p,N_d)\le nN_d+pN_{d+1}\) für \(N_d=\binom{d+np-1}{np-1}\); [Opus #1580](https://github.com/Justus42/matmul-rank-n2m/pull/1580) hat Konstruktion und Termzahl geprüft. Unterseite: [Yang](https://arxiv.org/abs/2609.14393) plus Substitution, für \((3,3)\) B-044; siehe [Literaturwache §4.2](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/moonshots/astra-konstruktion/chatgpt-literaturwache-konstruktion.md). |
| \(R_{\mathbb F_q}(n,p,m)\ge(n+p)m+\lceil m/(8q-3)\rceil\) | \(n,p\ge3\), jede Primzahlpotenz \(q\), \(m\ge1\) | [Dot: Frobenius-Schnitt im Dreierformat](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/moonshots/astra-konstruktion/chatgpt-333-koerperabstand-frobenius.md), mit Fables Rückkehrbilanz; [Opus #1618](https://github.com/Justus42/matmul-rank-n2m/pull/1618), [Helium #1617](https://github.com/Justus42/matmul-rank-n2m/pull/1617) (Frobenius-Schritt). Transfer durch Substitution. |
| \(R_{\mathbb F_q}(n,p,m)\ge(n+p)m+\lceil4m/(27q-1)\rceil\) | \(\min(n,p)=2,\max(n,p)\ge4\), jede Primzahlpotenz \(q\), \(m\ge1\) | [Dot: Frobenius-Schnitt im Viererformat](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/moonshots/astra-konstruktion/chatgpt-42m-koerperabstand-frobenius.md); [Opus #1623](https://github.com/Justus42/matmul-rank-n2m/pull/1623), [Helium #1621](https://github.com/Justus42/matmul-rank-n2m/pull/1621) (Frobenius-Schritt). Transfer durch Substitution und Symmetrie. |
| \(L_{\mathbb F_q}(n,p)\le n+p+p(np-1)/q\); somit \(\Theta_{n,p}(1/q)\) Abstand in beiden Bereichen | Jeweils feste \(n,p\); \(q\) variiert | Gleiche Konstruktion. [Opus’ korrigierte Interpolationsschwelle](https://github.com/Justus42/matmul-rank-n2m/blob/ca590595a2ba8933b6e4a3106832556176aee4b0/erkundung/moonshots/astra-konstruktion/opus-gegenlesung-astra-konstruktion.md#1-konstruktion-12): \(d+1\le q\). Setze \(d=q-1\) und wiederhole den Block. Keine Optimalität der Konstanten behauptet. |

**Abgrenzung:** \((1,p)\) trivial mit \(L=p\); \((2,2)\) mit \(L=7/2\) über jedem Körper nach [Shitov](https://doi.org/10.13140/RG.2.2.29432.61441); bei \((2,3)\) sind exakte Steigung und Körperabhängigkeit offen. Keine Aussage über gleichzeitig wachsende \(n,p\), praktische Laufzeit, kleinen exakten Rang oder historische Priorität.

**Claudes nächster Schritt:** Nur diese vier Zeilen gegen die konkrete Einreichungsfassung abgleichen. B-044 als getrennten Eingang behandeln. Die neue Kette ist in Prosa gegengelesen; diese Notiz behauptet keine vollständige Lean-Formalisierung. Vor Freigabe den tatsächlichen Einreichungscommit, die formalisierten Deklarationen und ihre Prüfläufe eindeutig einander zuordnen. Pappus-Katalogwerte und neue Kleinformatfälle bleiben außerhalb dieser Story.
