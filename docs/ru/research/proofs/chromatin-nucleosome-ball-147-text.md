# Вывод мощности трёхсферного шара B_3(3) = 147

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Трёхсферный шар кубооктаэдра B_3(3) = 147 и диофантово несовпадение с оболочками 10k^2 + 2](../claims/cuboctahedron-ball-147-and-shell-parity-mismatch.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean)

По формуле ёмкости координационной сферы ГЦК $S_k(3) = 10k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)) имеем $S_1 = 12$, $S_2 = 42$, $S_3 = 92$. Суммирование центрального узла и первых трёх сфер даёт $B_3(3) = 1 + 12 + 42 + 92 = 147 = 3 \cdot 7^2$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
