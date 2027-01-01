# Предел разрушения Паули и скачок дислокации Бюргерса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `159/202` · **Язык:** `ru-RU`

## Предпосылки

- [Пост-пиковое разупрочнение на участке 128 < dphi < 256](post-peak-strain-softening-128-to-256.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

На границе полуоборота Паули $\Phi_{\mathrm{Pauli}} = 256$ кольца $\mathbb{Z}/512\mathbb{Z}$:

$$
F_{\mathrm{el}}(1, 256) = 0, \qquad U_{\mathrm{el}}(1, 256) = 256, \qquad q_e(256) = 0,
$$

а при переходе через полуоборот ($d\varphi = 257$) происходит топологический скачок ветви (рождение единичной дислокации Бюргерса):

$$
q_e(257) = +1.
$$

## Доказательство (`Machine`): [Формальная верификация предела Паули и скачка Бюргерса в Lean 4](../proofs/pauli-fracture-ceiling-and-burgers-jump-lean4.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean) · `nonlinear_elasticity_four_regimes_metal_fatigue_and_coupled_pendulum_operator`

## Доказательство (`Text`): [Вывод предела Паули и скачка дислокации Бюргерса](../proofs/pauli-fracture-ceiling-and-burgers-jump-text.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

1.  **Состояние на полуобороте Паули ($d\varphi = 256$):** на границе второго квадранта ($128 \le d\varphi \le 256$) кусочно-линейный ротатор принимает значения:
    $$C(256) = 128 - 256 = -128, \qquad S(256) = 256 - 256 = 0.$$
    Таким образом, поперечная восстанавливающая сила обращается в нуль, а упругая энергия $L^1$-потенциала достигает максимума $U_{\mathrm{el}}(1, 256) = Q_\square - C(256) = 128 - (-128) = 256$.

2.  **Частное ветви до разрыва ($d\varphi = 256$):** сдвинутое евклидово деление на $N_{\mathrm{ring}} = 512$ (главный интервал $(-256, +256]$) даёт:
    $$q_e(256) = \left\lfloor \frac{256 + 255}{512} \right\rfloor = \left\lfloor \frac{511}{512} \right\rfloor = 0, \qquad r_e(256) = +256.$$

3.  **Топологический скачок при $d\varphi = 257$:** на следующем тике числитель пересекает $512$:
    $$q_e(257) = \left\lfloor \frac{257 + 255}{512} \right\rfloor = \left\lfloor \frac{512}{512} \right\rfloor = +1, \qquad r_e(257) = 257 - 512 = -255.$$
    Остаток $r_e$ скачком переходит в отрицательную полуокружность, а рёберное частное $q_e$ увеличивается ровно на $+1$, что фиксирует единичный квант дислокации Бюргерса. Машинная проверка: `lean/MtCarrier/MechanicsElasticity.lean`.

## Следствия

- [Единый мультифизический C-автомат макроогрубления B_N (libdqm) и drop-in интерфейс совместимости с MuJoCo (libmujoco-dqm)](../next-steps/unified-bn-multiphysics-c-automaton-and-mujoco-abi.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
