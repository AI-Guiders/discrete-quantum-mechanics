# Остров стабильности N_island = 184 из двухсферного уранового переноса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Prediction`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `draft` · **Порядок в DAG:** `134/183` · **Язык:** `ru-RU`

## Предпосылки

- [Ядерные магические оболочки на кубооктаэдрическом носителе](nuclear-magic-numbers.md)
- [Гранецентрированная кубическая решётка Lambda_FCC](../definitions/fcc-lattice.md)

В ядре $^{238}_{92}\mathrm{U}_{146}$ число протонов равно $Z(\mathrm{U}) = S_3(3) = 92$, а число нейтронов — сумме первых трёх координационных сфер $N(^{238}\mathrm{U}) = S_1 + S_2 + S_3 = 12 + 42 + 92 = 146$. При двухсферном слиянии $^{238}_{92}\mathrm{U}_{146} + {}^{238}_{92}\mathrm{U}_{146}$ сброс внутренних сфер $2(S_1 + S_2) = 108$ оставляет магическое число нейтронов острова стабильности:


$$
N_{\mathrm{island}} = 2\,N(^{238}\mathrm{U}) - 2\,(S_1 + S_2) = 2\,S_3(3) = 184.
$$


## Открытый шаг (причина статуса `draft`)

Само магическое число $N = 184 = \mathrm{nuclearMagicHighOp}(3, 8)$ выведено в операторе ядерных оболочек, однако двухсферный канал передачи нуклонов в реакции $^{238}\mathrm{U} + {}^{238}\mathrm{U}$ и экспериментальный синтез изотопов с $N = 184$ остаются проверяемым ядерно-физическим предсказанием (требуется расчёт кулоновского барьера и ширины квазиделения).

## Доказательство (`Machine`): [Формальная верификация острова стабильности N_island = 184 в Lean 4](../proofs/island-of-stability-184-lean4.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean) · `superheavy_synthesis_recipes_and_uranium_shell_transfer_to_island_184`

## Доказательство (`Text`): [Вывод острова стабильности N_island = 184 из уранового переноса](../proofs/island-of-stability-184-text.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

В ГЦК-решётке ([определение](../definitions/fcc-lattice.md "")) первые три координационные сферы имеют ёмкости $S_1 = 12$, $S_2 = 42$, $S_3 = 92$, их сумма равна $146 = N(^{238}\mathrm{U})$. При слиянии двух ядер $^{238}_{92}\mathrm{U}_{146}$ и сбросе внутренних сфер $2(S_1 + S_2) = 108$ остаётся $2 \cdot 146 - 108 = 184 = 2\,S_3(3)$.

## Следствия

- [2026-12-20: Химия оболочек 10k^2 + 2, седло 128, биометаллы и окна жизни](../diary/2026-12-20-11-chemistry-saddle-128-and-life-windows.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
