# Вывод пост-пикового разупрочнения на участке 128 < dphi < 256

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Пост-пиковое разупрочнение на участке 128 < dphi < 256](../claims/post-peak-strain-softening-128-to-256.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

1.  **Определение ротатора на втором квадранте:** для $d\varphi = Q_\square + u$ при $Q_\square = 128$ и $0 < u < 128$ симплектический поворот $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ переводит первый квадрант $\bigl(128 - u,\; u\bigr)$ во второй:
    $$\begin{pmatrix} C(128 + u) \\ S(128 + u) \end{pmatrix} = \begin{pmatrix} -u \\ 128 - u \end{pmatrix} = \begin{pmatrix} 128 - d\varphi \\ 256 - d\varphi \end{pmatrix}.$$

2.  **Отрицательный наклон силы (разупрочнение):** первая конечная разность поперечной силы равна
    $$S(d\varphi + 1) - S(d\varphi) = \bigl(256 - (d\varphi + 1)\bigr) - (256 - d\varphi) = -1 < 0.$$
    При росте деформации от $d\varphi = 129$ до $d\varphi = 255$ восстанавливающая сила строго убывает от $S(129) = 127$ до $S(255) = 1$ (и достигает $S(256) = 0$ на пределе Паули).

3.  **Сохранение $L^1$-нормы:** на всём участке выполняется $|C(d\varphi)| + |S(d\varphi)| = (d\varphi - 128) + (256 - d\varphi) = 128 = Q_\square$, а продольная проекция $C(d\varphi) = 128 - d\varphi < 0$ меняет знак относительно пика $d\varphi = 128$. Машинная проверка: `lean/MtCarrier/MechanicsElasticity.lean`.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
