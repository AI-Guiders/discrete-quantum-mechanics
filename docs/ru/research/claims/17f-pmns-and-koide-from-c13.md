# Углы смешивания PMNS и инвариант Коидэ из слоёв C_13

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `45/138` · **Язык:** `ru-RU`

## Предпосылки

- [Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](17b-electron-rotor-1-1-4-7.md)

## Утверждение

Слоевое разбиение $N_\varphi = 1_{\mathrm{core}} + d_{\mathrm{in}}(V) + d_{\mathrm{same}}(V) + d_{\mathrm{out}}(V) = 1 + 1 + 4 + 7 = 13$ ([17b](17b-electron-rotor-1-1-4-7.md "")) и третья координационная сфера ГЦК-решётки ($N_{\mathrm{shell}}(3) = 92$) фиксируют три угла смешивания нейтрино PMNS и инвариант Коидэ заряженных лептонов:


$$
\sin^2\theta_{12}^{\mathrm{PMNS}} = \frac{4}{13} \approx 0{,}3077, \qquad
\sin^2\theta_{23}^{\mathrm{PMNS}} = \frac{7}{13} \approx 0{,}5385, \qquad
\sin^2\theta_{13}^{\mathrm{PMNS}} = \frac{1 + 1}{92} = \frac{1}{46} \approx 0{,}02174, \qquad
Q_{\mathrm{Koide}} = \frac{d - 1}{d} = \frac{2}{3}.
$$


*Открытый шаг:* требуется вывод матрицы масс лептонов и углов смешивания нейтрино из собственных мод оператора $g$ на $\mathcal{C}_{13}$.

## Доказательство (`Machine`): [Машинная проверка углов PMNS и инварианта Коидэ (ParticleSpectrum.lean)](../proofs/17f-pmns-and-koide-from-c13-lean4.md)

*Lean 4:* [`lean/MtCarrier/ParticleSpectrum.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ParticleSpectrum.lean) · `pmns_and_koide_ratios`

## Доказательство (`Text`): [Текстовый вывод углов PMNS и инварианта Коидэ из C_13](../proofs/17f-pmns-and-koide-from-c13-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  Слоевое разбиение $13$-узлового кластера $\mathcal{C}_{13}$ по скалярному произведению ([17b](../claims/17b-electron-rotor-1-1-4-7.md "")) даёт $N_\varphi = 1_{\mathrm{core}} + d_{\mathrm{in}}(V) + d_{\mathrm{same}}(V) + d_{\mathrm{out}}(V) = 1 + 1 + 4 + 7 = 13$. Доли тангенциального и внешнего слоёв фиксируют солнечный и атмосферный углы смешивания нейтрино:
   
       $$
       \sin^2\theta_{12}^{\mathrm{PMNS}} = \frac{d_{\mathrm{same}}(V)}{N_\varphi} = \frac{4}{13} \approx 0{,}3077, \qquad
       \sin^2\theta_{23}^{\mathrm{PMNS}} = \frac{d_{\mathrm{out}}(V)}{N_\varphi} = \frac{7}{13} \approx 0{,}5385.
       $$
2.  Реакторный угол $\sin^2\theta_{13}^{\mathrm{PMNS}}$ равен отношению пары центральных состояний $(1_{\mathrm{core}} + d_{\mathrm{in}}(V) = 2)$ к полной ёмкости третьей координационной сферы кубооктаэдра $N_{\mathrm{shell}}(3)$. По решению задачи [числа узлов координационной сферы кубооктаэдра](../problems/cuboctahedron-shell-capacity-10k2-2.md "") имеем $N_{\mathrm{shell}}(3) = 10 \cdot 3^2 + 2 = 92$, откуда:
   
       $$
       \sin^2\theta_{13}^{\mathrm{PMNS}} = \frac{2}{92} = \frac{1}{46} \approx 0{,}02174.
       $$
3.  Для трёх поколений заряженных лептонов ($g \in \{0, 1, 2\}$), распределённых по $d = 3$ ортогональным осям ротора с фазами $\theta_0 + 2\pi g / 3$ и амплитудами $\sqrt{m_g} = \mu_0\bigl(1 + \sqrt{2}\cos(\theta_0 + 2\pi g / 3)\bigr)$, тождества $\sum_{g=0}^2 \cos(\theta_0 + 2\pi g / 3) = 0$ и $\sum_{g=0}^2 \cos^2(\theta_0 + 2\pi g / 3) = 3/2$ дают:
   
       $$
       Q_{\mathrm{Koide}} = \frac{\sum_{g=0}^2 m_g}{\left(\sum_{g=0}^2 \sqrt{m_g}\right)^2} = \frac{3\mu_0^2\bigl(1 + 2\cdot \frac{1}{2}\bigr)}{9\mu_0^2} = \frac{2}{3} = \frac{d - 1}{d}.
       $$

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
