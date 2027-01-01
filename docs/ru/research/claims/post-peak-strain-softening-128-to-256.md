# Пост-пиковое разупрочнение на участке 128 < dphi < 256

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `157/201` · **Язык:** `ru-RU`

## Предпосылки

- [Неупругое внутреннее трение и предел прочности Q_□ = 128](inelastic-friction-and-uts-peak-128.md)

На пост-пиковом участке $Q_\square = 128 < d\varphi < \Phi_{\mathrm{Pauli}} = 256$ продольная проекция отрицательна ($C(129) = -1 < 0$), а восстанавливающая сила убывает с единичным отрицательным наклоном:

$$
F_{\mathrm{el}}(1, 129) = 127, \qquad F_{\mathrm{el}}(1, 255) = 1, \qquad F_{\mathrm{el}}(1, d\varphi) = 256 - d\varphi.
$$

## Доказательство (`Machine`): [Формальная верификация пост-пикового разупрочнения в Lean 4](../proofs/post-peak-strain-softening-128-to-256-lean4.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean) · `nonlinear_elasticity_four_regimes_metal_fatigue_and_coupled_pendulum_operator`

## Доказательство (`Text`): [Вывод пост-пикового разупрочнения на участке 128 < dphi < 256](../proofs/post-peak-strain-softening-128-to-256-text.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

1.  **Определение ротатора на втором квадранте:** для $d\varphi = Q_\square + u$ при $Q_\square = 128$ и $0 < u < 128$ симплектический поворот $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ переводит первый квадрант $\bigl(128 - u,\; u\bigr)$ во второй:
    $$\begin{pmatrix} C(128 + u) \\ S(128 + u) \end{pmatrix} = \begin{pmatrix} -u \\ 128 - u \end{pmatrix} = \begin{pmatrix} 128 - d\varphi \\ 256 - d\varphi \end{pmatrix}.$$

2.  **Отрицательный наклон силы (разупрочнение):** первая конечная разность поперечной силы равна
    $$S(d\varphi + 1) - S(d\varphi) = \bigl(256 - (d\varphi + 1)\bigr) - (256 - d\varphi) = -1 < 0.$$
    При росте деформации от $d\varphi = 129$ до $d\varphi = 255$ восстанавливающая сила строго убывает от $S(129) = 127$ до $S(255) = 1$ (и достигает $S(256) = 0$ на пределе Паули).

3.  **Сохранение $L^1$-нормы:** на всём участке выполняется $|C(d\varphi)| + |S(d\varphi)| = (d\varphi - 128) + (256 - d\varphi) = 128 = Q_\square$, а продольная проекция $C(d\varphi) = 128 - d\varphi < 0$ меняет знак относительно пика $d\varphi = 128$. Машинная проверка: `lean/MtCarrier/MechanicsElasticity.lean`.

## Следствия

- [Предел разрушения Паули и скачок дислокации Бюргерса](pauli-fracture-ceiling-and-burgers-jump.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
