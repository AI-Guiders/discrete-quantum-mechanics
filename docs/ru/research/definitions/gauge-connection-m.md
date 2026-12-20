# Калибровочная связность (сорт M)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файлы:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Сущность:** [Калибровочная связность](../entities/gauge-connection.md)
    - **Парный сорт (T):** [Калибровочная связность (сорт T)](gauge-connection-t.md)

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)
- [Кограничные операторы d_0, d_1, d_2 (комплекс де Рама)](../operators/coboundary-operators.md)

**Калибровочная связность в сорте $\mathcal{M}$** — целочисленная $1$-коцепь $A_e \in (-256, +256] \subset \mathbb{Z}$ (`edgeConnection`) на ориентированных рёбрах $e = (x \to y)$ решётки $\Lambda_{\mathrm{FCC}}$, определяемая сдвинутым евклидовым делением кограницы $(d_0 \varphi)_e = \varphi(y) - \varphi(x)$ на $N_{\mathrm{ring}} = 512$:


$$
(d_0 \varphi)_e = 512\,k_e + A_e, \qquad k_e = \left\lfloor \frac{(d_0 \varphi)_e + 255}{512} \right\rfloor \in \mathbb{Z}, \qquad A_{-e} = -A_e.
$$


Величина $A_e$ задаёт кратчайшую ориентированную дугу фазового переноса на циферблате $\mathbb{Z}_{512}$ и инвариантна относительно глобального сдвига $\varphi \mapsto \varphi + c$, а неполное частное $k_e$ фиксирует число переходов через разрез ветви $|A_e| = 256$.


Проекция в сорт макроприбора: [Калибровочная связность (сорт $\mathcal{T}$)](gauge-connection-t.md "").

## Следствия

- [Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
- [Дискретный закон Фарадея на гранях решётки](../claims/12e-discrete-faraday-law.md)
- [Вторая пара Максвелла как тождество скачков ветви k_e и n_f](../claims/12f-discrete-ampere-gauss-electric.md)
- [Корпускулярно-волновой дуализм из сдвинутого деления на 512](../claims/wave-particle-duality-quotient-remainder.md)
- [Калибровочная связность (сорт T)](gauge-connection-t.md)
- [Голономия (сорт M)](holonomy-m.md)
- [Число намотки (сорт M)](winding-number-m.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
