# Естественные координаты дискретного сорта M (dh, dt и регистр ячейки)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/00-descent/sec-coords-dh-dt.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/00-descent/sec-coords-dh-dt.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [04a. Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)
- [11c. Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](../claims/11c-a8-heisenberg-deadband-41.md)

В дискретном сорте $\mathcal{M}$ различают две группы естественных координат:


1.  **Внешние координаты:** пара элементарных приращений шага решётки и такта времени
   
       $$
       dh := \Delta x, \qquad dt := \Delta t,
       $$
   
       отношение которых задаёт тактовую скорость переноса по связи $c_0 = dh/dt$ (в безразмерном счёте автомата полагают $dh = dt = 1$).
2.  **Внутренние координаты регистра ячейки:** тройка целых чисел $(\mu, k_\varphi, \varphi_{\mathrm{f}})$ — эквивалентно пара $(\mu, \varphi_{\mathrm{disc}}) \in \mathbb{Z}_{64} \times \mathbb{Z}_{512}$ — для каждой спинорной компоненты ([04a](../claims/04a-z512-phase-ring.md "")). Невозбуждённому фону вакуума отвечает нулевой подпороговый остаток $\varphi_{\mathrm{f}} = 0$ и сетка секторов $\varphi_{\mathrm{disc}} = 41\,k_\varphi$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")).

## Следствия (где используется)

- [18a. Естественная система единиц от одной ступени действия A_0](../claims/18a-natural-units-ladder.md)
- [19. Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](../claims/19-bohm-pressure-lemma.md)
- [Тактовая скорость звена c_0 (сорт M)](speed-of-light-m.md)
