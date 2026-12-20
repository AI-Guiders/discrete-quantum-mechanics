# Пост-пиковое разупрочнение на участке 128 < dphi < 256

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `123/136` · **Язык:** `ru-RU`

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

На втором квадранте кольца $\mathbb{Z}/512\mathbb{Z}$ ($128 < d\varphi < 256$) кусочно-линейный ротатор с четвертью $Q_\square = 128$ задаёт $C(d\varphi) = 128 - d\varphi < 0$ и $S(d\varphi) = 256 - d\varphi$, что даёт убывание восстанавливающей силы с единичным отрицательным наклоном от $127$ (при $d\varphi = 129$) до $1$ (при $d\varphi = 255$).

## Следствия

- [Предел разрушения Паули и скачок дислокации Бюргерса](pauli-fracture-ceiling-and-burgers-jump.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
