# Матрица инцидентности и кубатура Симпсона на оболочке O_2(d)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `72/145` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](07b-cuboctahedron-spheres-and-surface.md)

Для матрицы инцидентности направляющих лучей координационной оболочки $O_2^d$ выполняется скалярная изотропия граммиана:


$$
E^{\mathsf{T}} E = 4(d - 1)\,I_d,
$$


а сечение оболочки $O_2^d$ вдоль любой координатной оси образует три пояса, которые в сумме с центральным весом покоя $w_0(d)$ дают параболические веса кубатуры Симпсона:


$$
\bigl(|Z_{-1}(d)|,\; |Z_0(d)| + w_0(d),\; |Z_{+1}(d)|\bigr) \equiv 2(d - 1)\,(1,\; 4,\; 1),
$$


воспроизводя точный $d$-мерный интеграл Римана на произвольном кубическом многочлене.

## Доказательство (`Machine`): [Формальное доказательство кубатуры Симпсона на O_2(d) в Lean 4](../proofs/26f-simpson-cubature-on-o2d-lean4.md)

*Lean 4:* [`lean/Constructive/RotatorQuadrature.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/RotatorQuadrature.lean) · `thm3_continuum_integration_from_cuboctahedron_archimedes_layers`

## Доказательство (`Text`): [Доказательство кубатуры Симпсона на оболочке O_2(d)](../proofs/26f-simpson-cubature-on-o2d-text.md)

*Источник:* [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Векторы $O_2^d$ вида $\pm \mathbf{e}_i \pm \mathbf{e}_j$ ($1 \le i < j \le d$) имеют ненулевую проекцию $\pm 1$ ровно на $4(d-1)$ лучах вдоль каждой оси и взаимно ортогональны по разным осям, что даёт $E^{\mathsf{T}} E = 4(d-1)I_d$. Вдоль фиксированной оси $2(d-1)$ лучей имеют проекцию $+1$, $2(d-1)$ лучей — проекцию $-1$, а остальные $4(d-1)(d-2)/2$ лучей лежат в экваториальном поясе $Z_0(d)$, что с центральным весом $w_0(d)$ даёт отношение весов $1 : 4 : 1$.

## Следствия

- [Квадратичные суммы Гаусса на Z_4Q, равенство Парсеваля и интегралы Френеля](26e-discrete-fresnel-gauss-sums-and-parseval.md)
- [Рациональные двусторонние вилки для числа pi на ротаторе](rational-pi-brackets.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
