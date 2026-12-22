# Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `13/187` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

Для стандартного кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) с $12$ вершинами $\{(\pm 1, \pm 1, 0), (\pm 1, 0, \pm 1), (0, \pm 1, \pm 1)\}$:

1.  радиус описанной сферы равен $R_{\mathrm{out}} = \sqrt{2}$, длина ребра равна $a = \sqrt{2}$, а радиус вписанной сферы (касающейся $6$ квадратных граней) равен $R_{\mathrm{in}} = 1$, откуда геометрическое отношение сфер равно
    
    $$
    \kappa := \frac{R_{\mathrm{in}}}{R_{\mathrm{out}}} = \frac{1}{\sqrt{2}};
    $$

2.  отношение площади вписанной сферы $4\pi R_{\mathrm{in}}^2$ к полной площади $14$ граней ($6\square \cup 8\triangle$) кубооктаэдра равно
    
    $$
    \eta_{\mathrm{surf}} := \frac{4\pi R_{\mathrm{in}}^2}{A_{\mathrm{cuboct}}} = \frac{\pi}{d + \sqrt{d}} = \frac{\pi}{3 + \sqrt{3}} = \frac{(3 - \sqrt{3})\pi}{6}.
    $$

## Доказательство (`Text`): [Вычисление R_in, R_out, kappa = 1/sqrt(2) и eta_surf для O_2(3)](../proofs/07b-cuboctahedron-spheres-and-surface-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  **Описанная сфера $R_{\mathrm{out}}$ и длина ребра $a$:** каждая из $12$ вершин $v \in O_2(3)$ является перестановкой координат $(\pm 1, \pm 1, 0)$, поэтому расстояние от центра $(0,0,0)$ до любой вершины равно $R_{\mathrm{out}} = \sqrt{1^2 + 1^2 + 0^2} = \sqrt{2}$. Расстояние между ближайшими вершинами, например $(1, 1, 0)$ и $(1, 0, 1)$, равно $a = \sqrt{0^2 + 1^2 + 1^2} = \sqrt{2}$.

2.  **Вписанная сфера $R_{\mathrm{in}}$ и отношение $\kappa$:**
    
    - Каждая из $6$ квадратных граней лежит в одной из плоскостей $x_k = \pm 1$ ($k = 1, 2, 3$), поэтому расстояние от центра до квадратной грани равно $d_\square = 1$.
    - Каждая из $8$ треугольных граней лежит в плоскости $\pm x_1 \pm x_2 \pm x_3 = 2$, поэтому расстояние от центра до треугольной грани равно $d_\triangle = 2/\sqrt{3} > 1$.
        Следовательно, максимальная сфера, вписанная в многогранник $O_2(3)$, касается квадратных граней и имеет радиус $R_{\mathrm{in}} = \min(d_\square, d_\triangle) = 1$, откуда $\kappa = R_{\mathrm{in}} / R_{\mathrm{out}} = 1/\sqrt{2}$.

3.  **Фактор поверхности $\eta_{\mathrm{surf}}$:** площадь вписанной сферы радиуса $R_{\mathrm{in}} = 1$ равна $4\pi R_{\mathrm{in}}^2 = 4\pi$. Полная площадь $6$ квадратов со стороной $a = \sqrt{2}$ и $8$ равносторонних треугольников со стороной $a = \sqrt{2}$ равна:
    
    $$
    A_{\mathrm{cuboct}} = 6\,a^2 + 8\,\frac{\sqrt{3}}{4}\,a^2 = 6 \cdot 2 + 2\sqrt{3} \cdot 2 = 4\,(3 + \sqrt{3}).
    $$
    
    Деление даёт:
    
    $$
    \eta_{\mathrm{surf}} = \frac{4\pi}{4\,(3 + \sqrt{3})} = \frac{\pi}{3 + \sqrt{3}} = \frac{(3 - \sqrt{3})\,\pi}{6}.
    $$

## Следствия

- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](15b-fine-structure-alpha-q-sqrt2.md)
- [Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](18c-two-speeds-c0-and-c.md)
- [Геометрическая лестница Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa](25b-tsirelson-bound-2sqrt2-from-kappa.md)
- [Матрица инцидентности и кубатура Симпсона на оболочке O_2(d)](26f-simpson-cubature-on-o2d.md)
- [Матричный комплекс когомологий де Рама и обращение нильпотентных матриц](26g-de-rham-cohomology-and-nilpotent-inversion.md)
- [Горизонтная кривизна каузального пузыря Lambda_bubble](causal-bubble-horizon-lambda.md)
- [Эйлеровы инварианты трёх клеточных комплексов {2, 0, 41} и аналитический правый обратный компилятор](cellular-complex-euler-invariants-and-inverse-compiler.md)
- [Ковалентные радиусы первых трёх периодов и кратных связей](covalent-radii-periods-1-to-3.md)
- [Трёхсферный шар кубооктаэдра B_3(3) = 147 и диофантово несовпадение с оболочками 10k^2 + 2](cuboctahedron-ball-147-and-shell-parity-mismatch.md)
- [Валентные углы гидридов из кванта упаковки кубооктаэдра](hydride-bond-angles.md)
- [Ядерные магические оболочки и восьмое замыкание 184 = 2 S_3(3) на кубооктаэдре](nuclear-magic-numbers.md)
- [Операторное замыкание 21 смыслового класса кода Румера на второй сфере S_2(3) = 42](rumer-21-classes-second-shell-catalan-equivalence.md)
- [Тождественное сокращение масштаба этажа K в геометрии O_2(3), кванте действия и операторе ворот](scale-invariance-action-and-cuboctahedron.md)
- [2026-12-20: Естественные единицы, две скорости c_0/c = sqrt(2) и секунда без цезия](../diary/2026-12-20-08-natural-units-two-speeds-and-second.md)
- [Метаболический квант гидролиза АТФ и оболочечные заряды клеточного метаболизма](../next-steps/atp-metabolic-quantum-and-metabolite-shells.md)
- [Геометрия двойной спирали B-ДНК и обратимость штрихкода большой бороздки](../next-steps/b-dna-helix-geometry-and-major-groove-barcode.md)
- [Топологические фазы морфогенеза, шестислойная кортикальная колонка (42, 147, 41) и обратный компилятор фенотипа](../next-steps/morphogenesis-topologies-and-cortical-column-41.md)
- [Предсказание синтеза сверхтяжёлых ядер острова стабильности N = 184 в двухсферном канале U-238 + U-238](../predictions/island-of-stability-184.md)
- [Коридор точки ветвления лариатного сплайсинга между сферами S_1(3) = 12 и S_2(3) = 42](../predictions/splicing-branch-window-12-42.md)
- [Задача: размерная лестница квантов от действия A_0 и планковская сшивка](../problems/planck-si-units-ladder.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
