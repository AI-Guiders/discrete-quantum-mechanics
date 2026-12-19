# Число намотки (сорт M)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сущность:** [Число намотки](../entities/winding-number.md)
    - **Парный сорт (T):** [Число намотки (сорт T)](winding-number-t.md)
    - **Lean 4:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [Калибровочная связность (сорт M)](gauge-connection-m.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)

**Число намотки в сорте $\mathcal{M}$** (`plaquetteWinding`) — целочисленный топологический инвариант $n_f \in \mathbb{Z}$ ориентированного плакета $f \in 8\triangle \cup 6\square$, определяемый через частные ветви $k_e \in \mathbb{Z}$ из разложения связности $(d_0 \varphi)_e = 512\,k_e + A_e$ ([определение](gauge-connection-m.md)):

$$
n_f := -(d_1 k)_f = -\sum_{e \in \partial f} k_e = \frac{(d_1 A)_f}{512} \in \mathbb{Z}.
$$

В силу точности $d_1 \circ d_0 = 0$ и нильпотентности $d_2 \circ d_1 = 0$ число намотки принимает строго целые значения и удовлетворяет дискретному закону Гаусса $\sum_{f \in \partial\mathrm{cube}} n_f \equiv 0$.

Проекция в сорт макроприбора: [Число намотки (сорт $\mathcal{T}$)](winding-number-t.md).

## Следствия (где используется)

- [12a. Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
- [Вихрь (сорт M)](vortex-m.md)
- [Число намотки (сорт T)](winding-number-t.md)
