# Вывод ёмкостей подоболочек (s, p, d, f) из инвариантов O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Ёмкости атомных подоболочек (s, p, d, f) из инвариантов O_2(3)](../claims/atomic-subshells-spdf.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

1.  **Комбинаторные инварианты кубооктаэдра $O_2(3)$** ([определение](../definitions/cuboctahedron-o2-3.md)):
    
    - число вершин: $|O_2(3)| = 12$;
    - число квадратных граней: $|\square| = 6$;
    - число треугольных граней: $|\triangle| = 8$;
    - отношение квадратов скоростей: $(c_0 / c)^2 = 2$ ([18c](../claims/18c-two-speeds-c0-and-c.md)).

2.  **Подстановка для четырёх подоболочек ($\ell = 0, 1, 2, 3$):**
    
    - $s$-подоболочка ($\ell = 0$): $2(2\cdot 0 + 1) = 2 = (c_0 / c)^2$;
    - $p$-подоболочка ($\ell = 1$): $2(2\cdot 1 + 1) = 6 = |\square|$;
    - $d$-подоболочка ($\ell = 2$): $2(2\cdot 2 + 1) = 10 = |O_2(3)| - (c_0 / c)^2 = 12 - 2$;
    - $f$-подоболочка ($\ell = 3$): $2(2\cdot 3 + 1) = 14 = 2(|\triangle| - 1) = 2(8 - 1)$.

3.  **Проверка постоянства шага:** соседние значения отличаются ровно на $4 = d_{\mathrm{in}}(\square)$:
    $$p - s = 6 - 2 = 4, \qquad d - p = 10 - 6 = 4, \qquad f - d = 14 - 10 = 4,$$
    а полная сумма по четырём подоболочкам равна $2 + 6 + 10 + 14 = 32 = 2 \cdot 4^2$. Машинная проверка: `lean/MtCarrier/MendeleevPeriodicTable.lean`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
