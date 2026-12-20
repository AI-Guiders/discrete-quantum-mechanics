# Химическая связь, седло переходного состояния |A^‡| = 128 и закон Гесса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `69/120` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)

## Утверждение

Для ковалентной связи кратности $b \in \mathbb{N}$ между узлами с амплитудами $\mu_x, \mu_y$ и фазовой разностью $A \in \mathbb{Z}$ определим энергию связывания $\mathcal{E}_{\mathrm{bond}}(A) := b\,\mu_x\mu_y\,C(A)$ и реакционный ток $\mathcal{J}_{\mathrm{rxn}}(A) := b\,\mu_x\mu_y\,S(A)$. Тогда:


1.  во всём фазовом кольце $\mathbb{Z}_{512}$ выполняется точный $\ell_1$-закон сохранения:
   
       $$
       \bigl|\mathcal{E}_{\mathrm{bond}}(A)\bigr| + \bigl|\mathcal{J}_{\mathrm{rxn}}(A)\bigr| = 128\,b\,\mu_x\mu_y,
       $$
   
       причём $|A| < 128$ отвечает области связывания ($C(A) > 0$), $|A^\ddagger| = Q_\square = 128$ — седловой точке переходного состояния ($C(128) = 0$, $S(128) = 128$), а $|A| > 128$ — разрыву связи ($C(A) < 0$);
2.  суммарная энтальпия $\sum_{\varphi = 0}^{511} \bigl(\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)\bigr)$ вдоль любого замкнутого каталитического цикла тождественно равна нулю (дискретный закон Гесса).

## Доказательство (`Machine`): [Формальная верификация закона связи, седла 128 и закона Гесса в Lean 4](../proofs/22d-chemical-bond-saddle-128-and-hess-law-lean4.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean) · `chemical_bond_holonomy_conservation_and_saddle_128, hess_law_and_catalytic_cycle_zero_enthalpy`

## Доказательство (`Text`): [Вывод закона сохранения связи |E_bond| + |J_rxn| = 128 b mu_x mu_y и закона Гесса](../proofs/22d-chemical-bond-saddle-128-and-hess-law-text.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

По лемме [04c](../claims/04c-square-face-l1-identity.md "") для любого целого сдвига $A \in \mathbb{Z}$ выполняется точное $\ell_1$-тождество $|C(A)| + |S(A)| = 128$. Умножая обе части на $b\,\mu_x\mu_y > 0$, получаем закон сохранения:


$$
\bigl|\mathcal{E}_{\mathrm{bond}}(A)\bigr| + \bigl|\mathcal{J}_{\mathrm{rxn}}(A)\bigr| = b\,\mu_x\mu_y\,\bigl(|C(A)| + |S(A)|\bigr) = 128\,b\,\mu_x\mu_y.
$$


При $|A| < 128$ имеем $C(A) = 128 - |A| > 0$ (связывание), при $|A^\ddagger| = 128$ проекция связывания обнуляется ($C(128) = 0$) при максимальном токе ($S(128) = 128$), а при $|A| \in (128, 256]$ имеем $C(A) < 0$ (антисвязывание).


На замкнутом каталитическом цикле по всему $512$-периодическому кольцу ([04a](../claims/04a-z512-phase-ring.md "")) суммарная энтальпия телескопически сокращается в силу $\mathcal{E}_{\mathrm{bond}}(512) = \mathcal{E}_{\mathrm{bond}}(0)$:


$$
\sum_{\varphi = 0}^{511} \bigl(\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)\bigr) = \mathcal{E}_{\mathrm{bond}}(512) - \mathcal{E}_{\mathrm{bond}}(0) = 0.
$$

## Следствия

- [Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)
- [Постоянный разностный вронскиан химической связи на Z/512Z](chemical-bond-wronskian.md)
- [Билинейные операторы многочастичного окружения и инвариантность масштаба](multibody-holonomy-bilinear-operators.md)
- [Селективность Хюккеля и Вудворда–Хоффмана на кольце Z_512](woodward-hoffmann-huckel-selectivity.md)
- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
