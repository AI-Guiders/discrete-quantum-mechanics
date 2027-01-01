# L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `92/202` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)

Для ковалентной связи кратности $b \in \mathbb{N}$ между узлами с амплитудами $\mu_x, \mu_y$, энергией связывания $\mathcal{E}_{\mathrm{bond}}(A) := b\,\mu_x\mu_y\,C(A)$ и реакционным током $\mathcal{J}_{\mathrm{rxn}}(A) := b\,\mu_x\mu_y\,S(A)$ на кольце $\mathbb{Z}/512\mathbb{Z}$ выполняется точный $\ell_1$-закон сохранения:

$$
\bigl|\mathcal{E}_{\mathrm{bond}}(A)\bigr| + \bigl|\mathcal{J}_{\mathrm{rxn}}(A)\bigr| = 128\,b\,\mu_x\mu_y,
$$

где $|A| < 128$ отвечает связыванию ($C(A) > 0$), $|A^\ddagger| = Q_\square = 128$ — седловой точке переходного состояния ($C(128) = 0, S(128) = 128$), а $|A| > 128$ — разрыву связи ($C(A) < 0$).

## Доказательство (`Machine`): [Формальная верификация L1-закона связи и седла 128 в Lean 4](../proofs/chemical-bond-l1-and-saddle-128-lean4.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean) · `chemical_bond_holonomy_conservation_and_saddle_128`

## Доказательство (`Text`): [Вывод L1-закона сохранения связи и седла 128](../proofs/chemical-bond-l1-and-saddle-128-text.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

1.  **Базовое $L^1$-тождество ротатора:** по лемме [04c](../claims/04c-square-face-l1-identity.md) для любой целой фазы $A \in \mathbb{Z}$ выполняется точное равенство $|C(A)| + |S(A)| = Q_\square = 128$.

2.  **Умножение на положительную амплитуду связи:** при $b > 0$ и $\mu_x, \mu_y \ge \mu_{\mathrm{vac}} = 1$ фактор $W = b\,\mu_x\mu_y$ строго положителен, поэтому:
    $$|\mathcal{E}_{\mathrm{bond}}(A)| + |\mathcal{J}_{\mathrm{rxn}}(A)| = W\,|C(A)| + W\,|S(A)| = W\bigl(|C(A)| + |S(A)|\bigr) = 128\,b\,\mu_x\mu_y.$$

3.  **Разбор знаков по фазовому сдвигу $|A| \in [0, 256]$:**
    
    - связанное состояние ($|A| < 128$): $C(A) = 128 - |A| > 0$, энергия связи положительна;
    - седловая точка / переходное состояние ($|A| = 128$): $C(128) = 0$, $|S(128)| = 128$, весь бюджет $128\,b\,\mu_x\mu_y$ переходит в реакционный поток $|\mathcal{J}_{\mathrm{rxn}}|$;
    - антисвязывающая / разрывная ветвь ($128 < |A| \le 256$): $C(A) = 128 - |A| < 0$, достигает минимума $-128$ при $|A| = 256$ ($\Phi_{\mathrm{Pauli}}$).
        Машинная проверка: `lean/MtCarrier/ChemicalBonding.lean`.

## Следствия

- [Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)
- [Водородно-стекинговый порог устойчивости динуклеотидного стебля и линейное разделение октетов Румера](codon-stem-hbond-stability-and-rumer-threshold.md)
- [Дискретный закон Гесса на замкнутом цикле Z/512Z](discrete-hess-law-cycle.md)
- [Билинейные операторы многочастичного окружения](multibody-holonomy-bilinear-operators.md)
- [Селективность Хюккеля и Вудворда–Хоффмана на кольце Z_512](woodward-hoffmann-huckel-selectivity.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Бесфононная кремниевая фотовольтаика: деление синего кванта 441 -> 2 x 882 нм, замок тетрацена 128 и пассивация Паули](../next-steps/singlet-fission-silicon-photovoltaics-128-lock.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
