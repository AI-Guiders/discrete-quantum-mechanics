# Матричный моноид многовинтовых каскадов и перестановочная вилка дрейфа

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `81/189` · **Язык:** `ru-RU`

## Предпосылки

- [Моноид башни аппроксимантов Паде и диагонализация в базисе Адамара](27b-pade-tower-monoid-and-hadamard-diagonalization.md)

Для верхнетреугольных матриц переноса $M_{(P,Q,D)} = \begin{pmatrix} P & D \\ 0 & Q \end{pmatrix} \in M_2(\mathbb{Z})$ и бинарного слова шестерён из $M_{\mathrm{odd}} = \begin{pmatrix} 2 & 1 \\ 0 & 3 \end{pmatrix}$ и $M_{\mathrm{even}} = \begin{pmatrix} 2 & 0 \\ 0 & 1 \end{pmatrix}$ ($P_w = 2^A, Q_w = 3^B, P_{\mathrm{odd}} = 2^B, P_{\mathrm{even}} = 2^{A-B}$):


1.  При конкатенации каскадов $P_{\mathrm{tot}}$ и $Q_{\mathrm{tot}}$ мультипликативны, а накопленный дрейф заключён в перестановочно-инвариантной вилке:


$$
Q_w - P_{\mathrm{odd}} \le R_w \le P_{\mathrm{even}}\,(Q_w - P_{\mathrm{odd}}).
$$


2.  Матричный коммутатор $[M_{\mathrm{odd}}, M_{\mathrm{even}}] = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ даёт строго положительное приращение при транспозиции соседних разноимённых ступеней:


$$
R_{w_1 \mathbin{+\!+} [0, 1] \mathbin{+\!+} w_2} - R_{w_1 \mathbin{+\!+} [1, 0] \mathbin{+\!+} w_2} \equiv P_{\mathrm{tot}}(L(w_1))\,Q_{\mathrm{tot}}(L(w_2)) \ge 1.
$$


3.  Прямой дрейф $D_L$ и двойственный верхний дефект $E_L$ удовлетворяют закону сохранения $D_L + E_L \equiv (U_L - Q_L)q_0$ и $(U_L - P_L)D_L = (P_L - Q_L)E_L$.

## Доказательство (`Machine`): [Формальное доказательство вилки дрейфа многовинтового каскада в Lean 4](../proofs/29a-multiscrew-monoid-and-extremal-drift-envelope-lean4.md)

*Lean 4:* [`lean/Constructive/CollatzGearMonoid.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/CollatzGearMonoid.lean) · `thm31_collatz_binary_gear_word_extremal_drift_envelope_and_cycle_squeeze`

## Доказательство (`Text`): [Доказательство моноида многовинтовых каскадов и вилки дрейфа](../proofs/29a-multiscrew-monoid-and-extremal-drift-envelope-text.md)

*Источник:* [`books/book5-mathematics/ru/ch05.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch05.tex)

Гомоморфизм $(P_{\mathrm{tot}}, Q_{\mathrm{tot}}, D_{\mathrm{tot}})$ следует из умножения верхнетреугольных матриц:


$$
\begin{pmatrix} P_2 & D_2 \\ 0 & Q_2 \end{pmatrix}\begin{pmatrix} P_1 & D_1 \\ 0 & Q_1 \end{pmatrix} = \begin{pmatrix} P_1 P_2 & Q_2 D_1 + P_1 D_2 \\ 0 & Q_1 Q_2 \end{pmatrix}.
$$


Подстановка коммутатора $M_{\mathrm{odd}}M_{\mathrm{even}} - M_{\mathrm{even}}M_{\mathrm{odd}} = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ между матрицами левого и правого подслов $w_1, w_2$ даёт в правом верхнем углу произведение $P_{\mathrm{tot}}(L(w_1)) \cdot 1 \cdot Q_{\mathrm{tot}}(L(w_2)) \ge 1$, откуда экстремальные значения вилки достигаются при сортировке всех чётных и нечётных ступеней к концам слова.

## Следствия

- [Суперпозиция встречных волн, тройная дихотомия каскада и независимость моделей](29b-counterwave-dichotomy-and-model-independence.md)
- [Двухдуговой хордовый вронскиан Пиллаи, встречная склейка Безу и сохранение двойственного дрейфа нечётного ядра](two-arc-pillai-wronskian-and-dual-core-drift-splice.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
