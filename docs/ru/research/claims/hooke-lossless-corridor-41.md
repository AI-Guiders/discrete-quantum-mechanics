# Бездиссипативный коридор Гука ниже порога 41

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `113/187` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

На фазовом кольце $\mathbb{Z}/512\mathbb{Z}$ для любой деформации в подпороговом коридоре $0 \le d\varphi < \Delta\varphi_{\mathrm{disc}} = 41$:


$$
F_{\mathrm{el}}(1, d\varphi) = d\varphi, \qquad
U_{\mathrm{el}}(1, d\varphi) = d\varphi, \qquad
\eta_{\mathrm{int}}(d\varphi) = 0, \qquad
q_e(d\varphi) = 0,
$$


и накопленное циклическое усталостное повреждение при любом числе циклов $N_{\mathrm{cyc}}$ тождественно равно нулю.

## Доказательство (`Machine`): [Формальная верификация коридора Гука в Lean 4](../proofs/hooke-lossless-corridor-41-lean4.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean) · `nonlinear_elasticity_four_regimes_metal_fatigue_and_coupled_pendulum_operator`

## Доказательство (`Text`): [Вывод бездиссипативного коридора Гука ниже порога 41](../proofs/hooke-lossless-corridor-41-text.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

Для любого $d\varphi \in [0, 40]$ выполняется $d\varphi < \Delta\varphi_{\mathrm{disc}} = 41 < Q_\square = 128$, откуда $S(d\varphi) = d\varphi$, $|\mathrm{wrap}_{512}(d\varphi)| = d\varphi$, частное ветви $\lfloor(d\varphi + 256)/512\rfloor = 0$, а пороговый оператор трения обнуляется, что даёт нулевое циклическое накопление повреждений.

## Следствия

- [Неупругое внутреннее трение и предел прочности Q_□ = 128](inelastic-friction-and-uts-peak-128.md)
- [Классическая (ньютоновская) механика](../theories/classical-mechanics-newton.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
