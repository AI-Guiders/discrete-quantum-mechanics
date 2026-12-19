# 08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Девятибитный регистр Z_512 и три его разложения](04a-z512-phase-ring.md)
- [04b. Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [08b. Теорема A2: локальность и центральная симметрия O_2(3)](08b-a2-locality.md)

## Утверждение

В $9$-битном пространстве Каталана $\mathbb{Z}_{512}$ существует единственный начальный вектор, согласованный с локальным ядром $N_\phi(3) = 13$ и вакуумным квантом $\mu_{\mathrm{vac}} = 1$, а именно $\mathrm{IV}(3) = 263$ ($A_{15}$).

## Доказательство (`MachineProof`): [Машинное доказательство единственности IV(3) = 263 в Lean 4 (Spec.lean)](../proofs/08c-a15-iv263-seed-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)

В `lean/MtCarrier/Spec.lean` теорема `a15_iv263_unique_9bit_catalan_seed_decomposition` исчерпывающим перебором всех $9$-битных слов доказывает единственность разложения `IV(3) = 263 = 256 + 7`, согласованного с `N_phi(3) = 13` и `muVac = 1`.

## Доказательство (`TextProof`): [Текстовое доказательство единственности начального вектора IV(3) = 263](../proofs/08c-a15-iv263-seed-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. В $9$-битном пространстве Каталана $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) старший бит задаёт полуоборот Паули $\Phi_{\mathrm{Pauli}} = 256$, а $7$-узловая нечётность границы ($13 - 6 = 7$ или маска октантов $\mathrm{mask}_8 = 7 = \mathtt{00000111}_2$) фиксирует младшую часть.
2. Единственное разложение, согласованное с вакуумным квантом $\mu_{\mathrm{vac}} = 1$ ([04b](../claims/04b-vacuum-quantum-mu-vac.md)) и $13$-узловым ядром ([08b](../claims/08b-a2-locality.md)), даёт нечётный начальный вектор:

    $$
    \mathrm{IV}(3) = 263 = 256 + 7, \qquad 263 \bmod 2 = 1.
    $$

## Следствия (где используется)

- [2026-12-19: Деление на 512, рождение 86 плакетов из IV(3)=263 и Lean 4](../diary/2026-12-19-04-quotient-remainder-512-and-lean4.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [08b. Теорема A2: локальность и центральная симметрия O_2(3)](08b-a2-locality.md) | [09a. Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md) →
