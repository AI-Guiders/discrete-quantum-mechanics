---
type: Claim
title: "Сбалансированный троичный 4-тритный кодек в коридоре Гейзенберга [-40, +40], бабочка Грея и запорный экран 833"
description: "Коридор мёртвой зоны Гейзенберга [-40, +40] взаимно однозначно кодирует 3^4 = 81 = 2*41 - 1 четырёхтритное слово с нулевым излучением (n_E = 0) и линейным откликом S_3(dphi) = dphi, кольцо Z_512 изоморфно бабочке Грея Z_4^Gray x| Z_128, а экран D_shield,max = 833 * 8192 = 6 823 936 защищает баллистический волновод с потолком тока 524 288."
status: stable
tags: [claim, theorem, model-theory, balanced-ternary, subthreshold-codec, gray-code, radiation-shield, waveguide, dqm]
domain: model-theory
sort: M
osn_kind: Theorem
wikidata: "Q2346165"
formula_id: "g09-014"
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/11c-a8-heisenberg-deadband-41.md
  - claims/landauer-bypass-and-maxwell-demon-o2-3.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:38:00Z"
---

1. **Сбалансированный троичный $4$-тритный кодек без потерь:** подпороговый коридор $[-40, +40]$ мёртвой зоны $\Delta\varphi_{\mathrm{disc}}(3) = 41$ ([11c](11c-a8-heisenberg-deadband-41.md)) содержит ровно $|\mathcal{E}_{\mathrm{Heis}}(3)| = 2 \cdot 41 - 1 = 81 = 3^4 = \mathrm{mod\_bits}(3)^2$ состояний и находится в точной биекции с $4$-тритными словами $(t_3, t_2, t_1, t_0) \in \{-1, 0, +1\}^4$:

$$
\Delta\varphi = 27\,t_3 + 9\,t_2 + 3\,t_1 + t_0 \in [-40, +40] \quad\Longrightarrow\quad \hat{n}_E(\Delta\varphi) \equiv 0, \qquad \mathcal{S}_3(\Delta\varphi) \equiv \Delta\varphi.
$$

2. **Бабочка ротатора в коде Грея:** на всех $512$ точках кольца $\mathbb{Z}/512\mathbb{Z}$ проекции $(\mathcal{C}_3, \mathcal{S}_3)$ побитово совпадают с безветвевой квадрантной бабочкой Грея $\mathbb{Z}_{512} \cong \mathbb{Z}_4^{\mathrm{Gray}} \ltimes \mathbb{Z}_{128}$ (`grayButterflyRotatorPairOp`).
3. **Внутренний запорный экран и потолок баллистического волновода:** при синфазном запирании на потолке $\mu = 64$ импеданс экрана равен $D_{\mathrm{shield,\max}}(3) = 833\,\varepsilon(3) = 6\,823\,936$ (гася внешние удары с $\lfloor 64 z_{\mathrm{rad}} / 6\,823\,936 \rfloor < 41$ в нуль рассеяния $\Phi_{\mathrm{scatter}} = 0$), а максимальный беспотерьный ток волновода равен $\mathcal{J}_{\max}(3) = K_P(3)^2 Q_\square(3) = 64^2 \cdot 128 = 524\,288$.
