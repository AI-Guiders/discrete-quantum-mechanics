# Теорема A15: единственность начального 9-битного вектора IV(3) = 263

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `16/188` · **Язык:** `ru-RU`

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Теорема A2: локальность и центральная симметрия O_2(3)](08b-a2-locality.md)

## Утверждение

В $9$-битном пространстве Каталана $\mathbb{Z}_{512}$ существует единственный начальный вектор, согласованный с локальным ядром $N_\phi(3) = 13$ и вакуумным квантом $\mu_{\mathrm{vac}} = 1$, а именно $\mathrm{IV}(3) = 263$ ($A_{15}$).

## Доказательство (`Machine`): [Машинное доказательство единственности IV(3) = 263 в Lean 4 (Spec.lean)](../proofs/08c-a15-iv263-seed-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `a15_iv263_unique_9bit_catalan_seed_decomposition`

## Доказательство (`Text`): [Текстовое доказательство единственности начального вектора IV(3) = 263](../proofs/08c-a15-iv263-seed-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

В $9$-битном пространстве Каталана $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md "")) старший бит задаёт полуоборот Паули $\Phi_{\mathrm{Pauli}} = 256$, а $7$-узловая нечётность границы $13$-узлового ядра ($13 - 6 = 7$, маска октантов $\mathrm{mask}_8 = 7 = \mathtt{00000111}_2$) фиксирует младшую часть.


Единственное нечётное начальное слово, согласованное с вакуумным квантом $\mu_{\mathrm{vac}} = 1$ ([04b](../claims/04b-vacuum-quantum-mu-vac.md "")) и локальным ядром ([08b](../claims/08b-a2-locality.md "")), имеет вид:


$$
\mathrm{IV}(3) = 263 = 256 + 7, \qquad 263 \bmod 2 = 1.
$$

## Следствия

- [Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2](23a-iv263-t2-86-vortex-plaquettes.md)
- [Двухэпоховое прохождение затравки IV(3) = 263 через полупериодное горлышко Паули t = 256 (CE-C-04)](iv263-two-epoch-pauli-bottleneck.md)
- [2026-12-19: Деление на 512, рождение 86 плакетов из IV(3)=263 и Lean 4](../diary/2026-12-19-04-quotient-remainder-512-and-lean4.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
