# Конструктивное построение R и C через дерево Штерна–Броко и теорема Мальцева

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `80/187` · **Язык:** `ru-RU`

## Предпосылки

- [Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](26b-weierstrass-circle-and-division-free-fields.md)
- [Суперпозиция встречных волн, тройная дихотомия каскада и независимость моделей](29b-counterwave-dichotomy-and-model-independence.md)

Поля $\mathbb{Q}$, $\mathbb{R}$ и $\mathbb{C}$ (включая единичную окружность $S^1(\mathbb{C})$) строятся конструктивно как проективный предел рациональных интервалов:

1.  Деление интервала $[p_L/q_L, p_R/q_R]$ медиантой в дереве Штерна–Броко сохраняет определитель $\Delta(p_L, q_L, p_R, q_R) = p_R q_L - p_L q_R$, а действие матрицы $A \in M_2(\mathbb{Z})$ умножает его на $\det A$.
2.  Стереографическая параметризация Вейерштрасса на $L^1$-окружности $S_{L^1}(Q)$ биективно обращается без корней линейной матричной системой $(Q^2 + X, Q^2 - X)^{\mathsf{T}} \equiv 2Q (C, S)^{\mathsf{T}}$.
3.  По теореме Мальцева для любого сюръективного гомоморфизма $\pi : M_{\mathrm{ext}} \to M_{\mathrm{base}}$ с правым обратным сечением фактор-система $M_{\mathrm{ext}} / \ker\pi$ изоморфна $M_{\mathrm{base}}$, и их элементарные теории первого порядка тождественно совпадают:

$$
\forall\,\phi \in \mathrm{Formula}, \qquad
\bigl(\forall\,y \in M_{\mathrm{ext}},\ M_{\mathrm{ext}}, y \models \phi\bigr)
\iff
\bigl(\forall\,m \in M_{\mathrm{base}},\ M_{\mathrm{base}}, m \models \phi\bigr).
$$

## Доказательство (`Machine`): [Формальное доказательство построения R/C и дерева Штерна–Броко в Lean 4](../proofs/29c-constructive-reals-stern-brocot-and-malcev-lean4.md)

*Lean 4:* [`lean/Constructive/ModelTheoreticLimit.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ModelTheoreticLimit.lean) · `thm41_constructive_projective_real_intervals_stern_brocot_and_s1_isomorphism`

## Доказательство (`Text`): [Доказательство конструктивного построения R/C и теоремы Мальцева](../proofs/29c-constructive-reals-stern-brocot-and-malcev-text.md)

*Источник:* [`books/book5-mathematics/ru/ch05.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch05.tex)

Для медианты $(p_M, q_M) = (p_L + p_R, q_L + q_R)$ прямое вычисление даёт $\Delta(p_L, q_L, p_M, q_M) = (p_L + p_R)q_L - p_L(q_L + q_R) = p_R q_L - p_L q_R = \Delta(p_L, q_L, p_R, q_R)$, а преобразование матрицей $A \in M_2(\mathbb{Z})$ даёт $\det(A B) = (\det A)(\det B)$. Линейное обращение Вейерштрасса следует из $C + S = Q$ и $X = (C^2 - S^2)/(C^2 + S^2)$ (в однородных координатах $Q^2 \pm X_T/R_T$). Эквивалентность элементарных теорий первого порядка следует из существования правого обратного сечения для сюръекции $\pi : M_{\mathrm{ext}} \to M_{\mathrm{base}}$.

## Следствия

- [Конструктивная теория меры Жордана — Лебега как 2D-потенциал Стокса на произведении деревьев Штерна — Броко](../next-steps/constructive-jordan-lebesgue-stokes-measure.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
