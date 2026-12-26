# Единый мультифизический C-автомат макроогрубления B_N (libdqm) и drop-in интерфейс совместимости с MuJoCo (libmujoco-dqm)

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Hypothesis`) · **Domain:** `condensed-matter` · **Sort:** `M->T` · **Status:** `draft` · **Language:** `ru-RU`

## Prerequisites

- [Точная коммутативность оператора измерения B_N при конечном N >= 1](../claims/14-measurement-commutativity-bn.md)
- [Бездиссипативный коридор Гука ниже порога 41](../claims/hooke-lossless-corridor-41.md)
- [Предел разрушения Паули и скачок дислокации Бюргерса](../claims/pauli-fracture-ceiling-and-burgers-jump.md)
- [Гидродинамический предел Навье–Стокса в сорте T](../claims/navier-stokes-hydrodynamic-limit.md)
- [Дискретный закон Фарадея на гранях решётки](../claims/12e-discrete-faraday-law.md)
- [Природная механотрансдукция на одеяле Маркова и сопряжение континуальной биомеханики тела (T) с дискретным коннектомом (M)](mechanotransduction-markov-blanket-and-body-connectome-bridge.md)

В силу точной коммутативности оператора макроогрубления $\mathcal{B}_N$ с кограничными операторами $d_0, d_1, d_2$ и шагом времени $\Delta_t$ ([коммутативность $\mathcal{B}_N$](../claims/14-measurement-commutativity-bn.md)) вместо лоскутного набора несовместимых континуальных солверов (отдельно шарнирные твёрдые тела, рейкасты, CFD и разрушение) строится единый целочисленный мультифизический движок на `C` под лицензией `Apache-2.0`:

1.  **`libdqm` (ядро целочисленного поля на макрорешётке $O_2(3)$):** один локальный шаг автомата в зависимости от фазового режима ячеек без переключения солверов воспроизводит:
    
    - упругую динамику твёрдых тел и кутикулы в коридоре Гука $< 41$ ([коридор Гука](../claims/hooke-lossless-corridor-41.md));
    - пластику, трещины, дислокации и ударные волны взрывов при переходе через $128..256$ ([предел разрушения Паули](../claims/pauli-fracture-ceiling-and-burgers-jump.md));
    - вихревую аэродинамику, акустику и перенос примесей/запахов ([предел Навье — Стокса](../claims/navier-stokes-hydrodynamic-limit.md));
    - распространение электромагнитного фронта и волновую оптику ([дискретный закон Фарадея](../claims/12e-discrete-faraday-law.md)).

2.  **`libmujoco-dqm` (совместимый C-фасад и `mjPlugin` под `Apache-2.0`):** сохраняет внешний C-интерфейс `MuJoCo` (`mj_step` / `mjPlugin`), вокселизуя `MJCF`-тела (роботов, `NeuroMechFly`) как упругие кластеры внутри единого океана `libdqm` и замыкая честную механотрансдукцию $\mathcal{T} \leftrightarrow \mathcal{M}$ ([механотрансдукция на одеяле Маркова](mechanotransduction-markov-blanket-and-body-connectome-bridge.md)) со светом, воздухом и разрушением материалов в одной сцене.

## Открытый шаг (причина статуса `draft`)

После Нового года спроектировать минимальный C ABI `libdqm` + `libmujoco-dqm` (`Apache-2.0`), схему упаковки макроячейки $\mathcal{B}_N$ на `CPU SIMD / GPU` и протокол встраивания `MJCF`-геометрии в решётку $O_2(3)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
