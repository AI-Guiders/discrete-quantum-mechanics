# Предсказание синтеза сверхтяжёлых ядер острова стабильности N = 184 в двухсферном канале U-238 + U-238

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Prediction`) · **Domain:** `chemistry` · **Sort:** `M->T` · **Status:** `draft` · **Language:** `ru-RU`

## Prerequisites

- [Ядерные магические оболочки и восьмое замыкание 184 = 2 S_3(3) на кубооктаэдре](../claims/nuclear-magic-numbers.md)
- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](../claims/07b-cuboctahedron-spheres-and-surface.md)
- [Когерентное схлопывание барьера реакции на угле A_coh = 139](../claims/22e-coherent-barrier-collapse-139.md)

## Что закрыто в сорте $\mathcal{M}$

Восьмое высшее магическое замыкание $N_{\mathrm{island}}(3) = M_{\mathrm{magic}}^{(\mathrm{high})}(8) = 184 = 2\,S_3(3)$ и трёхсферное тождество кубооктаэдра $2(S_1 + S_2 + S_3) - 2(S_1 + S_2) = 2 \cdot 146 - 2 \cdot 54 = 184$ с тремя протонными дополнениями $2\,S_3(3) - (K_P(3) \pm |\square(3)|) \in \{114, 120, 126\}$ строго доказаны на носителе ([ядерные магические оболочки](../claims/nuclear-magic-numbers.md), `superheavy_synthesis_recipes_and_uranium_shell_transfer_to_island_184` в `NuclearShells.lean`).

## Проверяемое ядерно-физическое предсказание $\mathcal{M} \to \mathcal{T}$ (причина статуса `draft`)

1.  В ядре $^{238}_{92}\mathrm{U}_{146}$ число протонов совпадает с $S_3(3) = 92$, а число нейтронов — с суммой первых трёх сфер $S_1 + S_2 + S_3 = 146$ (при внутреннем ядре $S_1 + S_2 = 54 = Z(\mathrm{Xe})$). В отличие от реакций горячего слияния с пучком $^{48}_{20}\mathrm{Ca}_{28}$, которые достигают $^{289}_{114}\mathrm{Fl}_{175}$ и $^{294}_{118}\mathrm{Og}_{176}$ с дефицитом $9$ и $8$ нейтронов до $N = 184$, квазимолекулярный канал $^{238}_{92}\mathrm{U}_{146} + {}^{238}_{92}\mathrm{U}_{146}$ при сбросе двух внутренних сфер $2(S_1 + S_2) = 108$ выходит непосредственно на вершину острова стабильности $N = 184$ ($^{298}_{114}\mathrm{Fl}_{184}$, $^{304}_{120}\mathrm{Ubn}_{184}$, $^{310}_{126}\mathrm{Ubh}_{184}$).
2.  Экспериментальный синтез изотопов с $N = 184$ и удержание составной системы $\mathrm{U} + \mathrm{U}$ от раннего квазиделения за счёт 12-лучевого когерентного снижения кулоновского барьера ([22e](../claims/22e-coherent-barrier-collapse-139.md)) остаются открытым лабораторным испытанием.

## Proof (`Machine`): [Формальная верификация острова стабильности N_island = 184 в Lean 4](../proofs/island-of-stability-184-lean4.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean) · `superheavy_synthesis_recipes_and_uranium_shell_transfer_to_island_184`

## Proof (`Text`): [Вывод острова стабильности N_island = 184 из уранового переноса](../proofs/island-of-stability-184-text.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

1.  **Координационные сферы ГЦК:** по формуле $S_k(3) = 10 k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)) имеем:
    $$S_1(3) = 12, \qquad S_2(3) = 42, \qquad S_3(3) = 92.$$
    Сумма трёх сфер равна:
    $$S_1(3) + S_2(3) + S_3(3) = 12 + 42 + 92 = 146 = N(^{238}_{92}\mathrm{U}).$$
    (При этом число протонов ядра $^{238}_{92}\mathrm{U}$ равно $92 = S_3(3)$, а нейтронов $238 - 92 = 146$.)

2.  **Баланс слияния двух ядер $^{238}_{92}\mathrm{U}_{146}$:**
    
    - суммарное число нейтронов до сброса: $2 \cdot 146 = 292$;
    
    - ёмкость двух внутренних сфер каждого ядра: $S_1(3) + S_2(3) = 12 + 42 = 54$, для пары ядер — $2 \cdot 54 = 108$;
    
    - остаток после сброса внутренних сфер:
        $$2 \cdot 146 - 2(S_1 + S_2) = 292 - 108 = 184 = 2 \cdot 92 = 2\,S_3(3).$$

3.  **Сравнение с пучком $^{48}\mathrm{Ca}$:** число $184$ совпадает с каноническим ядерно-физическим магическим числом нейтронов $N = 184$ (граница «острова стабильности» сверхтяжёлых ядер). Машинная проверка тождества: `lean/MtCarrier/NuclearShells.lean`.

## Dependents

- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
