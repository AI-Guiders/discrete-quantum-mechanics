---
type: Proof
title: "Вывод дискретного закона Гесса на замкнутом цикле Z/512Z"
description: "Пошаговый вывод телескопического зануления суммы приращений энергии связи вдоль любого замкнутого цикла на группе Z/512Z."
status: stable
tags: [proof, text-proof, chemistry, hess-law, catalytic-cycle, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/discrete-hess-law-cycle.md"
file: "lean/MtCarrier/ChemicalBonding.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T16:10:00Z"
---

1. **Периодичность функции состояния:** энергия связи $\mathcal{E}_{\mathrm{bond}}(\varphi) = b\,\mu_x\mu_y\,C(\varphi)$ определена на циклической группе $\mathbb{Z}/512\mathbb{Z}$, поэтому для любой фазы $\varphi$ выполняется $\mathcal{E}_{\mathrm{bond}}(\varphi + 512) = \mathcal{E}_{\mathrm{bond}}(\varphi)$; в частности, $\mathcal{E}_{\mathrm{bond}}(512) = \mathcal{E}_{\mathrm{bond}}(0)$.
2. **Телескопическая сумма по любому замкнутому маршруту $\varphi_0 \to \varphi_1 \to \dots \to \varphi_L = \varphi_0$:**
   $$\sum_{k=0}^{L-1} \bigl(\mathcal{E}_{\mathrm{bond}}(\varphi_{k+1}) - \mathcal{E}_{\mathrm{bond}}(\varphi_k)\bigr) = \mathcal{E}_{\mathrm{bond}}(\varphi_L) - \mathcal{E}_{\mathrm{bond}}(\varphi_0) = 0.$$
3. **Частный случай полного оборота ($L = 512$, $\varphi_k = k$):**
   $$\sum_{\varphi=0}^{511} \bigl(\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)\bigr) = \mathcal{E}_{\mathrm{bond}}(512) - \mathcal{E}_{\mathrm{bond}}(0) = 0.$$
   Таким образом, тепловой эффект любого замкнутого каталитического цикла на $\mathbb{Z}/512\mathbb{Z}$ строго равен нулю (дискретный закон Гесса). Машинная проверка: `lean/MtCarrier/ChemicalBonding.lean`.
