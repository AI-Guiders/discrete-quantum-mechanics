# 2026-12-19: Деление на 512, рождение 86 плакетов из IV(3)=263 и Lean 4

!!! info "OKF / OSN Passport"
    - **Type:** `Note` (`Observation`) · **Status:** `stable` · **Language:** `ru-RU`
    - **Files:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex) · [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean)

## Prerequisites

- [Теорема A15: единственность начального 9-битного вектора IV(3) = 263](../claims/08c-a15-iv263-seed.md)
- [Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
- [Теорема A11: топологическая устойчивость вихрей](../claims/12b-a11-vortex-stability.md)

Самый яркий сдвиг в понимании электродинамики случился, когда вместо отдельных постулатов для заряда и закона Гаусса к разности фаз $(d_0 \varphi)_e$ применили сдвинутое целочисленное деление на $512$: остаток $A_e \in (-256, +256]$ стал гладкой волновой связностью, а неполное частное $k_e \in \mathbb{Z}$ — счётчиком переброса ветви.


Когда на втором такте $t = 2$ из начального вектора $\mathrm{IV}(3) = 263$ ([08c](../claims/08c-a15-iv263-seed.md "")) без единого вещественного числа и без симулятора «на бумаге» родились $86$ вихревых плакетов, замкнутых в $10$ колец ([12a](../claims/12a-a10-flux-quantization.md "")), корпускулярность и закон Гаусса оказались буквальной арифметикой остатков. Чтобы исключить любую скрытую подгонку или вещественную арифметику, весь расчёт и $71$ теорема ядра были формально доказаны в Lean 4 (`lean/MtCarrier/`) без аксиомы выбора и `sorry`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
