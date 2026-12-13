Außerhalb der Stufen, ungeprüft, kein Status.

Gemini 4 Neon über Antigravity (Reasoning High), 13.12.2026, enger Auftrag aus dem Begleitchat: Einbettung 𝒟/DS ↪ K′/S für die RP-Kappe (Fables Gegenlesung, Abschnitt 1). Von Justus in den Begleitchat kopiert, unverändert übernommen; die Links zeigen auf die Arbeitskopie von Antigravity.

Viewed gegenlesung-fable-moonshot-iv-vi.md:1-45
Ran command: Locate §2 and SlopePairSpace defs (`rg -n "^#" erkundung/steigung-fuenf/chatgpt-moonshot-iv-gerichteter-ableitungsquotient.md && rg -n "DS|dS_le|qOm_le" lean/YangBounds/SlopePairSpace.lean`)
Viewed chatgpt-moonshot-iv-gerichteter-ableitungsquotient.md:42-92
Viewed SlopePairSpace.lean:150-315
Viewed SlopePairSpace.lean:615-675
Ran command: Verify definition of g in Lean (`rg -n "def g |abbrev g " lean/YangBounds/Slope*.lean`)

**trägt.**

1. **Injektive Einbettung $\mathscr D / \mathrm{DS} \hookrightarrow K' / S$:** Nach [`R328Defs.lean`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/R328Defs.lean#L50-L51) und [`DS`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopePairSpace.lean#L160) gilt $\mathscr D = \{(f, w) \in K' \times K' : (b_0 f - w)|_Y = 0\}$ und $\mathrm{DS} = \mathscr D \cap (S \times K') = \{(f, w) \in \mathscr D : f \in S\}$ (mit $S \subseteq K'$ unter `Scaled M`). Die lineare Abbildung
   $$\varphi : \mathscr D \to K' / S, \qquad (f, w) \mapsto f \bmod S,$$
   ist wohldefiniert (da $f \in K'$) und hat exakt den Kern $\ker \varphi = \{(f, w) \in \mathscr D : f \in S\} = \mathrm{DS}$. Nach dem Homomorphiesatz induziert die erste Komponente daher eine injektive Einbettung
   $$\bar\varphi : \mathscr D / \mathrm{DS} \hookrightarrow K' / S.$$
   Mit [`g`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopeErrorSpace.lean#L58) $= \dim K' - \dim S = \dim(K' / S)$ folgt unmittelbar $\dim \mathscr D - \dim \mathrm{DS} \le g$, also $\dim \mathscr D \le \dim \mathrm{DS} + g$ (charakteristikfrei).

2. **$\Delta_A \le \dim \mathrm{DS} + g$ und Schließung der RP-Kappe:** Unter `Scaled M` gilt $\dim K' = r - 3m$, $F^r = K' \oplus (b_0 J + b_1 J + b_2 J)$ und auf $Y$ ($|Y| = r - |\Omega|$) wegen $b_i|_Y = b_0|_Y a_i|_Y$ und $S \subseteq K'$ die Identität $F^Y = K'_Y + b_0|_Y K'_Y$; damit ist $\ell_0 = 2(r - 3m - u) - (r - |\Omega|) = \Delta_A - 2u$ und $\dim \mathscr D = 2u + \ell_0 = \Delta_A$, also
   $$\Delta_A = \dim \mathscr D \le \dim \mathrm{DS} + g.$$
   Zusammen mit [`dS_le`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopePairSpace.lean#L264) ($\dim \mathrm{DS} \le u + d + q_\Omega$) und [`qOm_le`](file:///home/antigravity/Justus42/matmul-rank-n2m/lean/YangBounds/SlopePairSpace.lean#L642) ($q_\Omega \le g + d$ über $F = \mathrm{RatFunc}\ k$) ergibt das direkt $u + c = \Delta_A \le u + 2g + 2d = u + y + g$, also $c \le y + g$.
