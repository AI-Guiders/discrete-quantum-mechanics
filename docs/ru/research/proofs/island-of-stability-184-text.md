# Вывод острова стабильности N_island = 184 из уранового переноса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M->T` · **Статус:** `draft` · **Язык:** `ru-RU`
    - **Доказывает:** [Предсказание синтеза сверхтяжёлых ядер острова стабильности N = 184 в двухсферном канале U-238 + U-238](../predictions/island-of-stability-184.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

В ГЦК-решётке ([определение](../definitions/fcc-lattice.md)) первые три координационные сферы имеют ёмкости $S_1 = 12$, $S_2 = 42$, $S_3 = 92$, их сумма равна $146 = N(^{238}\mathrm{U})$. При слиянии двух ядер $^{238}_{92}\mathrm{U}_{146}$ и сбросе внутренних сфер $2(S_1 + S_2) = 108$ остаётся $2 \cdot 146 - 108 = 184 = 2\,S_3(3)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
