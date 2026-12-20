# 2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Note` (`Observation`) · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)
    - **Источник в монографии:** [`book/sources/chapters/00-descent/sec-coords-dh-dt.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/00-descent/sec-coords-dh-dt.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [07b. Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](../claims/07b-cuboctahedron-spheres-and-surface.md)
- [18a. Естественная система единиц от одной ступени действия A_0](../claims/18a-natural-units-ladder.md)
- [18b. Планковская сшивка естественных единиц с системой СИ через kappa = 1/sqrt(2)](../claims/18b-planck-si-bridge.md)
- [18c. Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](../claims/18c-two-speeds-c0-and-c.md)
- [18d. Эталон секунды дискретной модели без атома цезия-133 и G](../claims/18d-second-without-cesium.md)

При сшивке дискретного автомата с физикой СИ удалось избавиться от трёх независимых базовых размерностей $(\mathrm{L}, \mathrm{T}, \mathrm{M})$: как только заданы шаг решётки $dh$, такт $dt$ и минимальный фазовый сдвиг $\Delta\phi_{\min} = 1/2$ рад с квантом действия $\mathcal{A}_0 = \hbar/2$, все кванты импульса, энергии, силы и массы образуют единую алгебраическую лестницу ([18a](../claims/18a-natural-units-ladder.md)).

Ключевым геометрическим моментом стала разница между описанной сферой $R_{\mathrm{out}} = \sqrt{2}$ (куда сигнал доходит по рёбрам за один такт со скоростью $c_0$) и вписанной изотропной сферой $R_{\mathrm{in}} = 1$ (где макроприбор $\mathcal{B}_N$ видит сферический световой фронт со скоростью $c = \kappa\,c_0$, $\kappa = 1/\sqrt{2}$, [07b](../claims/07b-cuboctahedron-spheres-and-surface.md), [18b](../claims/18b-planck-si-bridge.md)). При этом $c_0 > c$ не даёт сверхсветовой сигнализации в $\mathcal{T}$, так как макронаблюдатель не адресует одиночное ребро в $\mathcal{M}$ ([18c](../claims/18c-two-speeds-c0-and-c.md)). А $16$ каскадных оборотов $\mathbb{Z}_{512}$ с геометрическим фактором $20/17$ воспроизвели длительность секунды без обращения к атому цезия-$133$ и $G$ с точностью лучше $0{,}017\%$ ([18d](../claims/18d-second-without-cesium.md)).
