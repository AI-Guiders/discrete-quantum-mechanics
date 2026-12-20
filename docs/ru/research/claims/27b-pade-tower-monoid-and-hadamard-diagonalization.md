# Моноид башни аппроксимантов Паде и диагонализация в базисе Адамара

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `77/136` · **Язык:** `ru-RU`

## Предпосылки

- [Изотропный дискриминантный конус и жордановы образующие в SL_2(Z)](27a-sl2z-isotropic-cone-and-jordan-triptych.md)

Для симметричных матриц этажей башни аппроксимантов Паде $T_r = \begin{pmatrix} 1 & r - 1 \\ r - 1 & 1 \end{pmatrix} \in M_2(\mathbb{Z})$ и произведения $T_{\mathcal{R}} = T_{r_M}\cdots T_{r_1}$, действующего на вектор $(U, V)^{\mathsf{T}}$ с разностью $C = U - V$:


1.  Конкатенация списков этажей задаёт гомоморфизм моноидов $T_{\mathcal{R}_1 \mathbin{+\!+} \mathcal{R}_2} = T_{\mathcal{R}_2}\,T_{\mathcal{R}_1}$.
2.  Все матрицы $T_r$ коммутируют и имеют общий собственный базис Адамара $\mathbf{e}_+ = (1, 1)^{\mathsf{T}}$, $\mathbf{e}_- = (1, -1)^{\mathsf{T}}$ с собственными значениями $r$ и $2 - r$, откуда:


$$
P_{\mathcal{R}}(U, V) + Q_{\mathcal{R}}(U, V) \equiv \Pi_+(\mathcal{R})\,(U + V), \qquad
P_{\mathcal{R}}(U, V) - Q_{\mathcal{R}}(U, V) \equiv \Pi_-(\mathcal{R})\,C.
$$

## Доказательство (`Machine`): [Формальное доказательство моноида и башни Паде в Lean 4](../proofs/27b-pade-tower-monoid-and-hadamard-diagonalization-lean4.md)

*Lean 4:* [`lean/Constructive/PillaiDiophantine.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/PillaiDiophantine.lean) · `thm7_pillai_recursive_descent_hankel_wronskian_farey_bezout_and_pade_thue_tower`

## Доказательство (`Text`): [Доказательство моноида башни Паде и диагонализации в базисе Адамара](../proofs/27b-pade-tower-monoid-and-hadamard-diagonalization-text.md)

*Источник:* [`books/book5-mathematics/ru/ch03.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch03.tex)

Гомоморфизм $T_{\mathcal{R}_1 \mathbin{+\!+} \mathcal{R}_2} = T_{\mathcal{R}_2}\,T_{\mathcal{R}_1}$ следует из ассоциативности умножения матриц в $M_2(\mathbb{Z})$. Непосредственная проверка даёт:


$$
T_r \begin{pmatrix} 1 \\ 1 \end{pmatrix} = \begin{pmatrix} r \\ r \end{pmatrix} = r\,\mathbf{e}_+, \qquad
T_r \begin{pmatrix} 1 \\ -1 \end{pmatrix} = \begin{pmatrix} 2 - r \\ r - 2 \end{pmatrix} = (2 - r)\,\mathbf{e}_-.
$$


Поскольку все $T_r$ симметричны и диагонализуются в одном и том же ортогональном базисе $\{\mathbf{e}_+, \mathbf{e}_-\}$, они попарно коммутируют, а проекции $\mathbf{e}_\pm^{\mathsf{T}} T_{\mathcal{R}} (U, V)^{\mathsf{T}}$ умножают $(U \pm V)$ на произведения собственных чисел $\Pi_\pm(\mathcal{R})$.

## Следствия

- [Бескорневое кубическое сжатие Паде и закон ухода на соседний этаж](27c-root-free-cubic-pade-and-adjacent-escape.md)
- [Матричный моноид многовинтовых каскадов и перестановочная вилка дрейфа](29a-multiscrew-monoid-and-extremal-drift-envelope.md)
- [Суперпозиция встречных волн, тройная дихотомия каскада и независимость моделей](29b-counterwave-dichotomy-and-model-independence.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
