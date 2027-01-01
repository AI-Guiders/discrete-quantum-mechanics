# Торсионное препятствие в целочисленных когомологиях (модель механизма Атьи–Хирцебруха)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `128/201` · **Язык:** `ru-RU`
    - **Файл:** [`lean/Constructive/HodgeTorsionObstruction.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/HodgeTorsionObstruction.lean)

На минимальном целочисленном комплексе $0 \to \mathbb{Z} \xrightarrow{d_0 = 0} \mathbb{Z} \xrightarrow{d_1 = m\cdot(-)} \mathbb{Z} \to 0$ ($m \ge 2$):

1.  $d_1 \circ d_0 = 0$, и в $H^2(\mathbb{Z}) = \mathbb{Z}/m\mathbb{Z}$ кограницы в точности совпадают с кратными $m$ (`isCoboundary m d ↔ m ∣ d`).
2.  Образующая $[1]$ одновременно **$m$-кручение** ($m \cdot [1] = 0$) и **строго ненулевая** в $H^2(\mathbb{Z})$ ($m \nmid 1$; в частности для $m = 2$, $\mathbb{RP}^2$).
3.  При рационализации ($\mathbb{Z} \to \mathbb{Q}$) любой класс $m$-кручения тождественно обнуляется.
4.  Ни один ненулевой элемент модуля без кручения не отображается инъективно на $m$-кручение ($m a \ne 0$, но $\varphi(m a) = 0$ в $H^2(\mathbb{Z})$).

*(Моделирует алгебраический механизм торсионного препятствия; не строит само проективное многообразие Атьи–Хирцебруха и не решает рациональную гипотезу Ходжа.)*

## Доказательство (`Text`): [Доказательство торсионного препятствия в H^2(Z) = Z/mZ](../proofs/hodge-torsion-obstruction-text.md)

*Lean 4:* [`lean/Constructive/HodgeTorsionObstruction.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/HodgeTorsionObstruction.lean)

1.  Тождество $d_1(d_0(x)) = m \cdot 0 = 0$ выполняется для всех $m, x \in \mathbb{Z}$. Равенство `isCoboundary m d` означает `∃ y, m * y = d`, что по определению эквивалентно `m ∣ d`.
2.  Для $y = 1$ имеем $m \cdot 1 = m \cdot 1$, значит $m \cdot [1] = 0$ в $H^2(\mathbb{Z})$. Если же $m y = 1$ при $m \ge 2$, то при $y = 0$ получаем $0 = 1$, при $y \ge 1$ — $m y \ge m \ge 2 > 1$, при $y < 0$ — $m y \le 0 < 1$: противоречие.
3.  При рационализации $c$ эквивалентен $0$, если существует $k \ge 1$ с $m \mid k c$; для $m$-кручения достаточно взять $k = m$.
4.  Если $\varphi(m a) = m \varphi(a)$ является кограницей и $a \ne 0$, $m \ge 2$, то $m a \ne 0$ в $\mathbb{Z}$ (нет делителей нуля), но $\varphi(m a) = 0$ в $H^2(\mathbb{Z})$. Машинная проверка: `lean/Constructive/HodgeTorsionObstruction.lean` (`0 Mathlib`, `0 Classical.choice`, `0 sorryAx`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
