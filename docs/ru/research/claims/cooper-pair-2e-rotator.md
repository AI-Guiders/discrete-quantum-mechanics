# Куперовский 2e-ротатор на фазовом кольце Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `100/202` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

Для $2e$-ротатора куперовской пары с удвоенной фазой на кольце $\mathbb{Z}/512\mathbb{Z}$ продольная и поперечная проекции удовлетворяют:

$$
C_{2e}(0) = +128, \qquad C_{2e}(128) = -128, \qquad S_{2e}(128) = 0, \qquad C_{2e}(256) = +128, \qquad S_{2e}(256) = 0.
$$

## Доказательство (`Computational`): [CE-M-05: проверка эффекта Ааронова–Бома для 1e и 2e на сиде VACUUM_BOIL](../proofs/aharonov-bohm-cooper-pair-experimental.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*План эксперимента:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)

*Параметры:* сид `VACUUM_BOIL` · параметры `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждены кривые Ааронова–Бома:

- одиночный заряд $1e$: $I(0) = I(512) = 52$, $I(256) = 0$;
- куперовская пара $2e$: $I(128) = 0$, $I(256) = 52$ (`PASS`).

## Доказательство (`Machine`): [Формальная верификация куперовского 2e-ротатора в Lean 4](../proofs/cooper-pair-2e-rotator-lean4.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean) · `generative_materials_cooper_pairing_and_superconductor_shells_operator`

## Доказательство (`Text`): [Вывод куперовского 2e-ротатора на фазовом кольце Z/512Z](../proofs/cooper-pair-2e-rotator-text.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean)

1.  **Удвоение заряда и фазы на $\mathbb{Z}/512\mathbb{Z}$:** для одиночного носителя $1e$ калибровочный сдвиг при обходе потока равен $d\varphi \in \mathbb{Z}_{512}$, с периодом $N_{\mathrm{ring}} = 512$ (соответствующим кванту потока $\Phi_0 = h/e$) и минимумом при $d\varphi = 256$. Для связанной куперовской пары заряда $2e$ аргумент кусочно-линейного ротатора удваивается:
    $$C_{2e}(d\varphi) = C(2\,d\varphi \bmod 512), \qquad S_{2e}(d\varphi) = S(2\,d\varphi \bmod 512).$$

2.  **Прямая подстановка в ключевые точки четверти кольца ($Q_\square = 128$, $\Phi_{\mathrm{Pauli}} = 256$):**
    
    - при $d\varphi = 0$: $2 \cdot 0 = 0 \implies C_{2e}(0) = +128,\; S_{2e}(0) = 0$ (начальный максимум);
    - при $d\varphi = 128$ (четверть кольца, $\pi/2$ для $1e$): $2 \cdot 128 = 256 \implies C_{2e}(128) = -128,\; S_{2e}(128) = 0$ (первый деструктивный минимум);
    - при $d\varphi = 256$ (полупериод Паули, $\pi$ для $1e$): $2 \cdot 256 = 512 \equiv 0 \pmod{512} \implies C_{2e}(256) = +128,\; S_{2e}(256) = 0$ (полное конструктивное возрождение).

3.  **Период $h / 2e$:** для произвольного $d\varphi$ выполняется $2(d\varphi + 256) = 2 d\varphi + 512 \equiv 2 d\varphi \pmod{512}$, следовательно, $C_{2e}$ и $S_{2e}$ строго периодичны с периодом $256 = N_{\mathrm{ring}} / 2$ (вдвое меньше периода одиночного электрона). Машинная проверка: `lean/MtCarrier/SuperconductorBioCad.lean`.

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
