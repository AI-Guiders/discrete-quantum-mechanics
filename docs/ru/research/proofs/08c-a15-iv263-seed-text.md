# Текстовое доказательство единственности начального вектора IV(3) = 263

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](../claims/08c-a15-iv263-seed.md)
    - **Вид доказательства:** `TextProof`
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. В $9$-битном пространстве Каталана $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md)) старший бит задаёт полуоборот Паули $\Phi_{\mathrm{Pauli}} = 256$, а $7$-узловая нечётность границы ($13 - 6 = 7$ или маска октантов $\mathrm{mask}_8 = 7 = \mathtt{00000111}_2$) фиксирует младшую часть.
2. Единственное разложение, согласованное с вакуумным квантом $\mu_{\mathrm{vac}} = 1$ ([04b](../claims/04b-vacuum-quantum-mu-vac.md)) и $13$-узловым ядром ([08b](../claims/08b-a2-locality.md)), даёт нечётный начальный вектор:

    $$
    \mathrm{IV}(3) = 263 = 256 + 7, \qquad 263 \bmod 2 = 1.
    $$
