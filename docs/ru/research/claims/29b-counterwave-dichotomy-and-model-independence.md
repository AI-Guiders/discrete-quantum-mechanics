# Суперпозиция встречных волн, тройная дихотомия каскада и независимость моделей

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `83/136` · **Язык:** `ru-RU`

## Предпосылки

- [Моноид башни аппроксимантов Паде и диагонализация в базисе Адамара](27b-pade-tower-monoid-and-hadamard-diagonalization.md)
- [Матричный моноид многовинтовых каскадов и перестановочная вилка дрейфа](29a-multiscrew-monoid-and-extremal-drift-envelope.md)

Для встречных волн $\mathbf{W}_\pm(\delta) = \mathbf{C}_\Sigma \pm \delta\,\mathbf{A}_\Sigma$ с квадратами норм $U_{\mathrm{vec}}(\delta) = \|\mathbf{W}_+(\delta)\|_2^2$, $V_{\mathrm{vec}}(\delta) = \|\mathbf{W}_-(\delta)\|_2^2$ после прохождения через башню Паде $T_R$:


1.  Чётная часть матрицы Грама сокращается в разности, и выходная разность каскада факторизуется в тройную дихотомию:


$$
U_{\mathrm{vec}}(\delta) - V_{\mathrm{vec}}(\delta) \equiv 4\,\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle\,\delta, \qquad
P_R - Q_R \equiv 4\,\Pi_-(R)\,\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle\,\delta.
$$


2.  Обращение сдвига $\delta = 0$ модельно-теоретически независимо от аксиом встречно-волновой симметрии и матричного каскада: в коллинеарной модели ($\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle = 1$) условие $P_R = Q_R$ эквивалентно $\delta = 0$, тогда как в ортогональной модели ($\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle = 0$) равенство $P_R = Q_R$ выполняется при $\delta = 1 \ne 0$.

## Доказательство (`Machine`): [Формальное доказательство тройной дихотомии и независимости моделей в Lean 4](../proofs/29b-counterwave-dichotomy-and-model-independence-lean4.md)

*Lean 4:* [`lean/Constructive/MinkowskiCounterwaveCascade.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/MinkowskiCounterwaveCascade.lean) · `counterwave_cascade_orthogonality_dichotomy_and_independence_models`

## Доказательство (`Text`): [Доказательство тройной дихотомии каскада и независимости моделей](../proofs/29b-counterwave-dichotomy-and-model-independence-text.md)

*Источник:* [`books/book5-mathematics/ru/ch05.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch05.tex)

Билинейное разложение $\|\mathbf{C}_\Sigma \pm \delta\mathbf{A}_\Sigma\|_2^2 = \|\mathbf{C}_\Sigma\|_2^2 \pm 2\delta\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle + \delta^2\|\mathbf{A}_\Sigma\|_2^2$ при вычитании взаимно уничтожает чётные слагаемые и даёт $U_{\mathrm{vec}}(\delta) - V_{\mathrm{vec}}(\delta) = 4\langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle\delta$. Спектральная формула башни Паде $P_R - Q_R = \Pi_-(R)(U_{\mathrm{vec}} - V_{\mathrm{vec}})$ даёт тройную дихотомию $\Pi_-(R) = 0 \lor \langle\mathbf{C}_\Sigma, \mathbf{A}_\Sigma\rangle = 0 \lor \delta = 0$. Две явные модели $\mathbf{C}_\Sigma = (1,0)^{\mathsf{T}}, \mathbf{A}_\Sigma = (1,0)^{\mathsf{T}}$ и $\mathbf{C}_\Sigma = (1,1)^{\mathsf{T}}, \mathbf{A}_\Sigma = (-1,1)^{\mathsf{T}}$ с $\delta = 1$ устанавливают независимость.

## Следствия

- [Конструктивное построение R и C через дерево Штерна–Броко и теорема Мальцева](29c-constructive-reals-stern-brocot-and-malcev.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
