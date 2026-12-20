# 2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия

!!! info "OKF / OSN Passport"
    - **Type:** `Note` (`Observation`) · **Status:** `stable` · **Language:** `ru-RU`
    - **Files:** [`book/sources/chapters/00-descent/sec-coords-dh-dt.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/00-descent/sec-coords-dh-dt.tex) · [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)

## Prerequisites

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](../claims/07b-cuboctahedron-spheres-and-surface.md)
- [Естественная система единиц от одной ступени действия A_0](../claims/18a-natural-units-ladder.md)
- [Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](../claims/18b-planck-si-bridge.md)
- [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](../claims/18c-two-speeds-c0-and-c.md)
- [Атомный эталон времени через период Ридберга водорода без G и цезия-133](../claims/rydberg-clock-ticks-without-g.md)

При сшивке дискретного автомата с физикой СИ удалось избавиться от трёх независимых базовых размерностей $(\mathrm{L}, \mathrm{T}, \mathrm{M})$: как только заданы шаг решётки $dh$, такт $dt$ и минимальный фазовый сдвиг $\Delta\phi_{\min} = 1/2$ рад с квантом действия $\mathcal{A}_0 = \hbar/2$, все кванты импульса, энергии, силы и массы образуют единую алгебраическую лестницу ([18a](../claims/18a-natural-units-ladder.md "")).


Ключевым геометрическим моментом стала разница между описанной сферой $R_{\mathrm{out}} = \sqrt{2}$ (куда сигнал доходит по рёбрам за один такт со скоростью $c_0$) и вписанной изотропной сферой $R_{\mathrm{in}} = 1$ (где макроприбор $\mathcal{B}_N$ видит сферический световой фронт со скоростью $c = \kappa\,c_0$, $\kappa = 1/\sqrt{2}$, [07b](../claims/07b-cuboctahedron-spheres-and-surface.md ""), [18b](../claims/18b-planck-si-bridge.md "")). При этом $c_0 > c$ не даёт сверхсветовой сигнализации в $\mathcal{T}$, так как макронаблюдатель не адресует одиночное ребро в $\mathcal{M}$ ([18c](../claims/18c-two-speeds-c0-and-c.md "")). А привязка такта $\Delta t$ к периоду ридберговской частоты водорода $N_{\mathrm{Ry}} \propto \alpha_{\mathrm{fs}}^{-12}$ задаёт атомный эталон времени без $G$ и цезия-$133$ ([водородный эталон времени](../claims/rydberg-clock-ticks-without-g.md "")).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
