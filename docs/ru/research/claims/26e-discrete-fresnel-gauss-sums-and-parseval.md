# Квадратичные суммы Гаусса на Z_4Q, равенство Парсеваля и интегралы Френеля

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `73/190` · **Язык:** `ru-RU`

## Предпосылки

- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)
- [Высшие разностные производные частного без полюсов](26c-quotient-derivative-tower.md)
- [Матрица инцидентности и кубатура Симпсона на оболочке O_2(d)](26f-simpson-cubature-on-o2d.md)

Для фазового кольца масштаба $b \in \mathbb{N}_+$ с параметрами $N_{\mathrm{ring}}(b) = 8b^2$, $Q(b) = 2b^2$, $\Phi_{\mathrm{half}}(b) = 4b^2$ и биссектрисой $K_P(b) = b^2$:


1.  Квадрат любого элемента выживающей нечётной оболочки $\varphi(b, k) = b(2k + 1)$ попадает в точку биссектрисы $K_P(b)$ по модулю $N_{\mathrm{ring}}(b)$, давая $\mathcal{C}_{\mathrm{Fresnel}}(b) = \mathcal{S}_{\mathrm{Fresnel}}(b) = 4b^3$ и символьное равенство Парсеваля:


$$
\|\mathbf{I}_{\mathrm{Fresnel}}(b)\|_2^2 = \mathcal{C}_{\mathrm{Fresnel}}(b)^2 + \mathcal{S}_{\mathrm{Fresnel}}(b)^2 \equiv N_{\mathrm{ring}}(b)\,Q(b)^2 = 32 b^6.
$$


2.  При спрямлении многоугольника с шагом $\Delta t = \sqrt{2\pi / N_{\mathrm{ring}}(b)}$ период кольца сокращается тождественно при любом $b$:


$$
\left(\frac{\mathcal{C}_{\mathrm{Fresnel}}(b)}{4\,Q(b)}\,\Delta t\right)^2 \equiv \frac{\pi}{8}
\quad\Longrightarrow\quad
\int_0^\infty \cos(x^2)\,\mathrm{d}x = \int_0^\infty \sin(x^2)\,\mathrm{d}x = \sqrt{\frac{\pi}{8}} = \frac{1}{2}\sqrt{\frac{\pi}{2}}.
$$

## Доказательство (`Machine`): [Формальное доказательство интегралов Френеля из сумм Гаусса в Lean 4](../proofs/26e-discrete-fresnel-gauss-sums-and-parseval-lean4.md)

*Lean 4:* [`lean/Constructive/ProjectiveFieldCalculus.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/ProjectiveFieldCalculus.lean) · `thm40_table_free_continuum_fresnel_cornu_brackets_and_gauss_sum_bridge`

## Доказательство (`Text`): [Доказательство квадратичной суммы Гаусса и интегралов Френеля](../proofs/26e-discrete-fresnel-gauss-sums-and-parseval-text.md)

*Источник:* [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Раскрытие квадрата нечётного кратного даёт тождество:


$$
\bigl(b(2k + 1)\bigr)^2 - b^2 = 4b^2\,k(k + 1) = \Phi_{\mathrm{half}}(b)\,k(k + 1).
$$


Поскольку произведение $k(k+1)$ всегда чётно, разность делится на $8b^2 = N_{\mathrm{ring}}(b)$, так что все $4b$ элементов нечётной оболочки попадают в биссектрису $K_P(b) = b^2$, где $\mathcal{C}_Q(b^2) = \mathcal{S}_Q(b^2) = b^2$. Отсюда $\mathcal{C}_{\mathrm{Fresnel}}(b) = \mathcal{S}_{\mathrm{Fresnel}}(b) = 4b^3$, что после возведения в квадрат даёт $2 \cdot 16 b^6 = 32 b^6 = N_{\mathrm{ring}}(b) Q(b)^2$ и непрерывный предел $\pi / 8$.

## Следствия

- [Конечность суммы по путям Фейнмана на решётке без УФ-расходимостей](feynman-path-sum-finiteness-2048.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
