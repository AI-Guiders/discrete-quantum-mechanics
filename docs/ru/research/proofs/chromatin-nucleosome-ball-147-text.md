# Вывод мощности трёхсферного шара B_3(3) = 147

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Трёхсферный шар кубооктаэдра B_3(3) = 147 и диофантово несовпадение с оболочками 10k^2 + 2](../claims/cuboctahedron-ball-147-and-shell-parity-mismatch.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean)

1.  **Мощность координационных сфер ГЦК:** для $k \ge 1$ число узлов на $k$-й оболочке кубооктаэдра задаётся формулой $S_k(3) = 10 k^2 + 2$ ([определение ГЦК](../definitions/fcc-lattice.md)), а центральный узел ($k = 0$) даёт $S_0(3) = 1$.

2.  **Подстановка для $k = 0, 1, 2, 3$:**
    
    - $S_0(3) = 1$ (центр);
    - $S_1(3) = 10 \cdot 1^2 + 2 = 12$ (первая координационная сфера $O_2(3)$);
    - $S_2(3) = 10 \cdot 2^2 + 2 = 42$ (вторая сфера);
    - $S_3(3) = 10 \cdot 3^2 + 2 = 92$ (третья сфера).

3.  **Пошаговое суммирование объёма шара $B_3(3)$:**
    $$B_1(3) = 1 + 12 = 13 = N_\phi, \qquad B_2(3) = 13 + 42 = 55, \qquad B_3(3) = 55 + 92 = 147.$$

4.  **Факторизация:** $147 = 3 \cdot 49 = 3 \cdot 7^2$, причём остаток $147 \bmod 10 = 7$ отличает его от любой одиночной оболочки $10 k^2 + 2$ (см. `caspar-klug-capsid-mismatch-text.md`). Машинная проверка: `lean/MtCarrier/OntogenyMutagenesis.lean`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
