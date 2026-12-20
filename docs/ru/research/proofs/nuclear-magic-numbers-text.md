# Вывод ядерных магических чисел из полиномиальных ветвей O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Ядерные магические оболочки и восьмое замыкание 184 = 2 S_3(3) на кубооктаэдре](../claims/nuclear-magic-numbers.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

Подстановка $m = 1, 2, 3$ в тетраэдрическую ветвь $\frac{m(m+1)(m+2)}{3}$ даёт $\{2, 8, 20\}$, а подстановка $k = 4, 5, 6, 7, 8$ в спин-орбитальную ветвь $\frac{k(k^2 + d_{\mathrm{out}}(E))}{d} = \frac{k(k^2+5)}{3}$ даёт $\{28, 50, 82, 126, 184\}$. Поскольку $S_1(3) = 12$, $S_2(3) = 42$, $S_3(3) = 92$, имеем $S_1 + S_2 = 54$, $S_1 + S_2 + S_3 = 146$ и $2 \cdot 146 - 2 \cdot 54 = 2 \cdot 92 = 184 = M_{\mathrm{magic}}^{(\mathrm{high})}(8)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
