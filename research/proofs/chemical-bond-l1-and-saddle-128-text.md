---
type: Proof
title: "Вывод L1-закона сохранения связи и седла 128"
description: "Пошаговый вывод L1-баланса |E_bond(A)| + |J_rxn(A)| = 128 b mu_x mu_y из леммы 04c и классификация знаков на трёх режимах |A| < 128, |A| = 128 и 128 < |A| <= 256."
status: stable
tags: [proof, text-proof, chemistry, chemical-bond, transition-state, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/chemical-bond-l1-and-saddle-128.md"
file: "lean/MtCarrier/ChemicalBonding.lean"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T16:10:00Z"
---

1. **Базовое $L^1$-тождество ротатора:** по лемме [04c](../claims/04c-square-face-l1-identity.md) для любой целой фазы $A \in \mathbb{Z}$ выполняется точное равенство $|C(A)| + |S(A)| = Q_\square = 128$.
2. **Умножение на положительную амплитуду связи:** при $b > 0$ и $\mu_x, \mu_y \ge \mu_{\mathrm{vac}} = 1$ фактор $W = b\,\mu_x\mu_y$ строго положителен, поэтому:
   $$|\mathcal{E}_{\mathrm{bond}}(A)| + |\mathcal{J}_{\mathrm{rxn}}(A)| = W\,|C(A)| + W\,|S(A)| = W\bigl(|C(A)| + |S(A)|\bigr) = 128\,b\,\mu_x\mu_y.$$
3. **Разбор знаков по фазовому сдвигу $|A| \in [0, 256]$:**
   - связанное состояние ($|A| < 128$): $C(A) = 128 - |A| > 0$, энергия связи положительна;
   - седловая точка / переходное состояние ($|A| = 128$): $C(128) = 0$, $|S(128)| = 128$, весь бюджет $128\,b\,\mu_x\mu_y$ переходит в реакционный поток $|\mathcal{J}_{\mathrm{rxn}}|$;
   - антисвязывающая / разрывная ветвь ($128 < |A| \le 256$): $C(A) = 128 - |A| < 0$, достигает минимума $-128$ при $|A| = 256$ ($\Phi_{\mathrm{Pauli}}$).
   Машинная проверка: `lean/MtCarrier/ChemicalBonding.lean`.
