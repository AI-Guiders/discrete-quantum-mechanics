# Корпускулярно-волновой дуализм из сдвинутого деления на 512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `182/188` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Калибровочная связность (сорт M)](../definitions/gauge-connection-m.md)
- [Оператор евклидова расщепления голономии (ветвь k_e и остаток A_e)](../operators/holonomy-branch-split-operator.md)

Для любой разности фаз $\delta = \varphi_y - \varphi_x \in (-512, 512)$ на рёбрах решётки $\Lambda_{\mathrm{FCC}}$ единственное сдвинутое деление с остатком на $N_{\mathrm{ring}} = 512$:


$$
\delta = 512\,q(\delta) + r(\delta), \qquad
q(\delta) \in \{-1, 0, +1\}, \qquad
r(\delta) \in (-256, +256],
$$


расщепляет перенос по ребру на два сопряжённых канала без отдельных постулатов:


1.  **Волновой канал ($r(\delta)$):** главный остаток деления, интерферирующий вдоль $12$ направлений $O_2(3)$ через проекции $C(r)$ и $S(r)$.
2.  **Корпускулярный канал ($q(\delta)$):** дискретное частное переноса ветви (бит переноса $9$-битного сумматора), порождающее неделимые топологические кванты $n_f \in \mathbb{Z}$.

## Доказательство (`Machine`): [Формальная верификация сдвинутого деления на 512 в Lean 4](../proofs/wave-particle-duality-quotient-remainder-lean4.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · `quotient_remainder_512_spec, quotient_remainder_three_regimes`

## Доказательство (`Text`): [Вывод корпускулярно-волнового дуализма из сдвинутого деления на 512](../proofs/wave-particle-duality-quotient-remainder-text.md)

*Lean 4:* [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)

Для сдвинутого евклидова деления $q(\delta) = \lfloor (\delta + 255) / 512 \rfloor$ и $r(\delta) = \delta - 512\,q(\delta)$:


1.  при $\delta \in (-256, 256]$ имеем $q(\delta) = 0$ и $r(\delta) = \delta$ (чисто волновой режим без переброса ветви);
2.  при $\delta > 256$ имеем $q(\delta) = +1$ и $r(\delta) = \delta - 512 \in (-256, 0]$;
3.  при $\delta \le -256$ имеем $q(\delta) = -1$ и $r(\delta) = \delta + 512 \in (0, 256]$.


Сумма по контуру $\sum_{e \in \partial f} r(\delta_e) = -512 \sum_{e \in \partial f} q(\delta_e) = 512\,n_f$ ([12a](../claims/12a-a10-flux-quantization.md "")) связывает волновую циркуляцию с целым корпускулярным квантом потока.

## Следствия

- [Двухщелевая интерференция в пороговом и дифракционном режимах](double-slit-interference-threshold.md)

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
