# Неупругое внутреннее трение и предел прочности Q_□ = 128

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `102/136` · **Язык:** `ru-RU`

## Предпосылки

- [Бездиссипативный коридор Гука ниже порога 41](hooke-lossless-corridor-41.md)
- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)

На интервале деформаций $\Delta\varphi_{\mathrm{disc}} = 41 \le d\varphi \le Q_\square = 128$ на $\mathbb{Z}/512\mathbb{Z}$:


1.  на пороге $d\varphi = 41$ активируется ненулевое внутреннее трение $\eta_{\mathrm{int}}(41) = 41$;
2.  восстанавливающая сила достигает глобального максимума прочности при $d\varphi = Q_\square = 128$:


$$
F_{\mathrm{el}}(1, 128) = S(128) = Q_\square = 128, \qquad C(128) = 0, \qquad \forall d\varphi \in \mathbb{Z}/512\mathbb{Z}: \; F_{\mathrm{el}}(1, d\varphi) \le 128.
$$

## Доказательство (`Machine`): [Формальная верификация неупругого трения и пика прочности 128 в Lean 4](../proofs/inelastic-friction-and-uts-peak-128-lean4.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean) · `nonlinear_elasticity_four_regimes_metal_fatigue_and_coupled_pendulum_operator`

## Доказательство (`Text`): [Вывод неупругого трения и пика прочности 128](../proofs/inelastic-friction-and-uts-peak-128-text.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

1.  При $d\varphi = 41 = \Delta\varphi_{\mathrm{disc}}$ открывается пороговый канал диссипации ($\eta_{\mathrm{int}}(41) = 41$).
2.  Из $\ell_1$-тождества $|C(d\varphi)| + |S(d\varphi)| = 128$ ([04c](../claims/04c-square-face-l1-identity.md "")) следует $F_{\mathrm{el}}(1, d\varphi) = S(d\varphi) \le 128$ для всех точек кольца $\mathbb{Z}/512\mathbb{Z}$, причём максимум $S(128) = 128$ достигается ровно при $C(128) = 0$.

## Следствия

- [Пост-пиковое разупрочнение на участке 128 < dphi < 256](post-peak-strain-softening-128-to-256.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
