# Доказательство торсионного препятствия в H^2(Z) = Z/mZ

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Торсионное препятствие в целочисленных когомологиях (модель механизма Атьи–Хирцебруха)](../claims/hodge-torsion-obstruction.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/HodgeTorsionObstruction.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/HodgeTorsionObstruction.lean)

1.  Тождество $d_1(d_0(x)) = m \cdot 0 = 0$ выполняется для всех $m, x \in \mathbb{Z}$. Равенство `isCoboundary m d` означает `∃ y, m * y = d`, что по определению эквивалентно `m ∣ d`.
2.  Для $y = 1$ имеем $m \cdot 1 = m \cdot 1$, значит $m \cdot [1] = 0$ в $H^2(\mathbb{Z})$. Если же $m y = 1$ при $m \ge 2$, то при $y = 0$ получаем $0 = 1$, при $y \ge 1$ — $m y \ge m \ge 2 > 1$, при $y < 0$ — $m y \le 0 < 1$: противоречие.
3.  При рационализации $c$ эквивалентен $0$, если существует $k \ge 1$ с $m \mid k c$; для $m$-кручения достаточно взять $k = m$.
4.  Если $\varphi(m a) = m \varphi(a)$ является кограницей и $a \ne 0$, $m \ge 2$, то $m a \ne 0$ в $\mathbb{Z}$ (нет делителей нуля), но $\varphi(m a) = 0$ в $H^2(\mathbb{Z})$. Машинная проверка: `lean/Constructive/HodgeTorsionObstruction.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
