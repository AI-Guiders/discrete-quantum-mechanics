# Бездиссипативный коридор Гука ниже порога 41

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `129/199` · **Язык:** `ru-RU`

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

1.  **Положение внутри первого квадранта:** для любого сдвига $d\varphi \in \{0, 1, \dots, 40\}$ выполняется строгое неравенство
    $$0 \le d\varphi < \Delta\varphi_{\mathrm{disc}} = 41 < Q_\square = 128 < \Phi_{\mathrm{Pauli}} = 256.$$

2.  **Линейность восстанавливающей силы:** на первом квадранте $[0, Q_\square]$ кусочно-линейный ротатор задаётся формулами $C(d\varphi) = Q_\square - d\varphi = 128 - d\varphi$ и $S(d\varphi) = d\varphi$. Следовательно, поперечная восстанавливающая сила строго пропорциональна смещению с единичным коэффициентом (закон Гука).

3.  **Отсутствие переброса ветви:** сдвинутое евклидово деление на $N_{\mathrm{ring}} = 512$ даёт:
    $$q_e(d\varphi) = \left\lfloor \frac{d\varphi + 255}{512} \right\rfloor = 0,$$
    так как $255 \le d\varphi + 255 \le 295 < 512$.

4.  **Нулевая диссипация (порог Гейзенберга):** поскольку $|\mathrm{wrap}_{512}(d\varphi)| = d\varphi < 41$, пороговый оператор энергии даёт $\hat{n}_E(d\varphi) = \lfloor d\varphi / 41 \rfloor = 0$. Внутреннее трение и накопление пластических дефектов при циклировании внутри коридора $[0, 40]$ строго равны нулю. Машинная проверка: `lean/MtCarrier/MechanicsElasticity.lean`.

## Следствия

- [Неупругое внутреннее трение и предел прочности Q_□ = 128](inelastic-friction-and-uts-peak-128.md)
- [Природная механотрансдукция на одеяле Маркова и сопряжение континуальной биомеханики тела (T) с дискретным коннектомом (M)](../next-steps/mechanotransduction-markov-blanket-and-body-connectome-bridge.md)
- [Единый мультифизический C-автомат макроогрубления B_N (libdqm) и drop-in интерфейс совместимости с MuJoCo (libmujoco-dqm)](../next-steps/unified-bn-multiphysics-c-automaton-and-mujoco-abi.md)
- [Классическая (ньютоновская) механика](../theories/classical-mechanics-newton.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
