# Сертификатор разложимости Плюккера–Клейна и оценка Богомольного в произвольной размерности d >= 4

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `127/201` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/HodgePluckerND.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/HodgePluckerND.lean)

Для произвольной 2-формы $F : \mathbb{N} \times \mathbb{N} \to \mathbb{Z}$ в любой размерности $d \ge 4$ и любой четвёрки координат $(i, j, k, l)$ с ограничением `restrict4 F i j k l` $= (F_{ij}, F_{ik}, F_{il}, F_{jk}, F_{jl}, F_{kl})$ и пфаффианом $I_4(F; i, j, k, l) = F_{ij} F_{kl} - F_{ik} F_{jl} + F_{il} F_{jk}$:

1.  **Простые 2-плоскости:** для любых $u, v$ выполнено $I_4(u \wedge v; i, j, k, l) = 0$.
2.  **Сертификат неразложимости:** если $I_4(F; i, j, k, l) \ne 0$ хотя бы на одной четвёрке, то $F$ непредставим как $u \wedge v$ ни при каких $u, v$.
3.  **Заряд суммы двух простых плоскостей:** $I_4(u \wedge v + p \wedge q) = (u \wedge v) \wedge (p \wedge q)$.
4.  **Самодуальное расщепление и оценка Богомольного:** $\|F^+\|^2 - \|F^-\|^2 = 4 I_4(F)$, $\|F^+\|^2 + \|F^-\|^2 = 2\|F\|^2$, откуда на каждой четвёрке и на любом конечном списке четвёрок выполнено $-\sum \|F_q\|^2 \le 2 \sum I_4(F_q) \le \sum \|F_q\|^2$.

## Доказательство (`Text`): [Доказательство критерия Плюккера–Клейна и оценки Богомольного в произвольном d >= 4](../proofs/hodge-plucker-nd-text.md)

*Lean 4:* [`lean/Constructive/HodgePluckerND.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/HodgePluckerND.lean)

1.  Ограничение `restrict4 (u ∧ v) i j k l` совпадает с 4D внешним произведением `wedgeVec` на координатах $(i, j, k, l)$. Прямое раскрытие $(u_i v_j - u_j v_i)(u_k v_l - u_l v_k) - (u_i v_k - u_k v_i)(u_j v_l - u_l v_j) + (u_i v_l - u_l v_i)(u_j v_k - u_k v_j)$ даёт тождественный $0$ (все $12$ слагаемых взаимно уничтожаются).
2.  Отсюда контрапозитивно: если $I_4(F; i, j, k, l) \ne 0$, то равенство $F = u \wedge v$ невозможно.
3.  По билинейности $I_4(F + G) = I_4(F) + I_4(G) + F \wedge G$. Подстановка $F = u \wedge v$, $G = p \wedge q$ обнуляет $I_4(F)$ и $I_4(G)$ и оставляет перекрёстное спаривание $F \wedge G$.
4.  Для самодуальной и антисамодуальной компонент $F^\pm = (f_{01} \pm f_{23},\, f_{02} \mp f_{13},\, f_{03} \pm f_{12})$ раскрытие квадратов даёт $\|F^+\|^2 - \|F^-\|^2 = 4 I_4(F)$ и $\|F^+\|^2 + \|F^-\|^2 = 2\|F\|^2$. Так как $\|F^\pm\|^2 \ge 0$, имеем $-\|F\|^2 \le 2 I_4(F) \le \|F\|^2$; индукция по списку четвёрок даёт суммарную оценку. Машинная проверка: `lean/Constructive/HodgePlaquette4D.lean` и `lean/Constructive/HodgePluckerND.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
