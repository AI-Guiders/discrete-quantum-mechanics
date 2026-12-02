# **Проективное исчисление над полем $\mathbb{Q}(i,\sqrt{2})$: Дискретная экспонента Эйлера на $\mathbb{Z}_{4Q}$, константный вронскиан и замкнутые квадратуры в Lean 4**

!!! abstract "Аннотация / Abstract"

    В первой статье серии строится точное, свободное от полюсов проективное разностное, вариационное и интегральное исчисление в однородных координатах над числовыми полями $\mathbb{Q}(i)$ и $\mathbb{Q}(\sqrt{2})$, параметризованное циклическим фазовым кольцом $\mathbb{Z}_{4Q}$. В классическом анализе универсальная тригонометрическая подстановка Вейерштрасса имеет полюс в точке полуоборота, тогда как в кусочно-линейной $L^1$-тригонометрии производные терпят разрыв в четырёх вершинах алмаза, а прямое умножение вычетов по составному модулю $4Q$ содержит делители нуля. Показано, что представление дискретной экспоненты Эйлера на замкнутом $L^1$-алмазе с последующим проективным подъёмом Вейерштрасса в однородные координаты над $\mathbb{Q}(i)$ и $\mathbb{Q}(\sqrt{2})$ одновременно устраняет оба препятствия: знаменатель Вейерштрасса строго положителен во всех фазах и отделён от нуля, а одношаговый разностный вронскиан тождественно равен четверть-периоду $Q$ во всех точках кольца, включая угловые вершины. На этой основе построена индуктивная башня высших разностных производных $D^n f$ всех порядков $n \in \mathbb{N}$ со строго положительными знаменателями (дискретный алгебраический аналог бесконечной дифференцируемости без полюсов), точной формулой Тейлора и Ньютона без остаточного члена и вариационной производной Эйлера–Лагранжа на моноидах составных траекторий. В качестве следствий получены замкнутые целочисленные значения дискретных кольцевых сумм (интегралов) типа Френеля, Якоби, Дирихле, Парсеваля и Бесселя на $\mathbb{Z}_{512}$, а также точная 13-точечная трёхмерная кубатурная формула Симпсона на кубооктаэдре $O_2(3)$ радиуса $\sqrt{2} \in \mathbb{Q}(\sqrt{2})$. Все определения и теоремы формально верифицированы в системе доказательства теорем **Lean 4** без неконструктивных аксиом (`0 sorryAx`, `0 Classical.choice`).

\[Scale=0.90\]

## Введение и исторический обзор {#sec:intro}

Построение замкнутого дифференциального и интегрального исчисления, не содержащего иррациональных корней, трансцендентных рядов и координатных сингулярностей, опирается на четыре классические математические традиции, которые развивались независимо друг от друга:

1.  **Проективная параметризация рациональной окружности и устранение полюса Вейерштрасса (Диофант, Брахмагупта, Плюккер, Вейерштрасс).** В стандартных курсах анализа универсальная тригонометрическая подстановка Вейерштрасса записывается в одной аффинной координате $t$ через отношение

    <a id="eq:classical-weierstrass-affine"></a>

    $$
    t \;=\; \tan\frac{\theta}{2} \;=\; \frac{S}{C}, \tag{1}
    $$

    переводящее точку в пару рациональных функций

    <a id="eq:classical-weierstrass-circle"></a>

    $$
    \cos\theta \;=\; \frac{1 - t^2}{1 + t^2},
     \qquad
     \sin\theta \;=\; \frac{2t}{1 + t^2}. \tag{2}
    $$

    Поскольку при $C = 0$ ($\theta = \pi$) координата $t$ обращается в бесконечность, аффинная формула [(2)](#eq:classical-weierstrass-circle) имеет полюс и требует склейки двух координатных карт. В проективной алгебраической геометрии этот полюс исчезает при переходе к однородным координатам $(C: S) \in \mathbb{P}^1(\mathbb{Q})$ и проективному отображению

    <a id="eq:projective-weierstrass-map"></a>

    $$
    (C: S) \;\longmapsto\; \bigl(C^2 - S^2 \;:\; 2CS \;:\; C^2 + S^2\bigr), \tag{3}
    $$

    которое регулярно всюду, так как квадратичная форма $C^2 + S^2$ анизотропна над полем $\mathbb{Q}$. Однако классы проективной эквивалентности

    $$
    (C: S) \;\sim\; (\lambda C: \lambda S)
    $$

    не имели канонического конечного циклического сечения с равномерным шагом по фазе.

2.  **Исчисление конечных разностей и факториальные ряды Тейлора и Ньютона (Грегори 1670, Ньютон 1687, Тейлор 1715, Буль 1860 \[[Boole1860](#bib:Boole1860)\]).** Оператор прямой разности

    <a id="eq:intro-forward-diff"></a>

    $$
    (Df)(x) \;=\; f(x+1) - f(x) \tag{4}
    $$

    и его итерации $D^n f$ дают точное полиномиальное разложение по падающим факториалам без ошибки усечения, но в классическом анализе применялись лишь к полиномам на разомкнутой прямой $\mathbb{Z}$, а не к рациональным проективным функциям на замкнутом фазовом цикле $\mathbb{Z}_{4Q}$.

3.  **Кусочно-линейная $L^1$-тригонометрия на алмазе Минковского (Минковский, Краузе 1986 \[[Krause1986](#bib:Krause1986)\], Томпсон 2011–2012 \[[Thompson2011](#bib:Thompson2011), [Thompson2012](#bib:Thompson2012)\]).** Параметризация $L^1$-алмаза

    <a id="eq:intro-l1-diamond"></a>

    $$
    |C| + |S| \;=\; Q \tag{5}
    $$

    длиной дуги задаёт естественный циклический фазовый регистр $\varphi \in \mathbb{Z}_{4Q}$. Однако в работах \[[Thompson2011](#bib:Thompson2011), [Thompson2012](#bib:Thompson2012)\] оставались нерешёнными три принципиальных препятствия:

    1.  кусочные производные терпели разрыв в четырёх вершинах алмаза и теряли связь с евклидовой окружностью;

    2.  переходы между квадрантами требовали ветвящихся степеней мнимой единицы;

    3.  интегральное исчисление, подъём на евклидову окружность и классические неэлементарные интегралы (Френеля, Якоби, Бесселя, Дирихле) оставались открытыми.

4.  **Инвариантные трёхмерные кубатурные формулы на кубооктаэдре $O_2(3)$ (Страуд 1971 \[[Stroud1971](#bib:Stroud1971)\], С. Л. Соболев 1974 \[[Sobolev1974](#bib:Sobolev1974)\]).** Теория инвариантных кубатурных формул \[[Sobolev1974](#bib:Sobolev1974), [Stroud1971](#bib:Stroud1971)\] установила сферическую изотропию трёхмерного интегрирования по 12 вершинам кубооктаэдра и началу координат, но трактовала узлы и веса в вещественной арифметике с плавающей точкой, не связывая $O_2(3)$ с квадратичным полем $\mathbb{Q}(\sqrt{2})$ и дискретной экспонентой Эйлера на $\mathbb{Z}_{4Q}$.

В настоящей работе указанные четыре традиции объединяются выбором замкнутого $L^1$-алмаза [(5)](#eq:intro-l1-diamond) на $\mathbb{Z}_{4Q}$ в качестве канонического глобального калибровочного сечения проективной прямой $\mathbb{P}^1(\mathbb{Q})$. Для трёхмерной кубатуры в Разделе [Гл. 4](#sec:continuum-emergence) мы рассматриваем целочисленную оболочку кубооктаэдра при размерности $d = 3$:

<a id="eq:cuboct-shell-def"></a>

$$
O_2(d) \;=\; \bigl\{\,e = (e_x, e_y, e_z) \in \{-1, 0, +1\}^3 \;\big|\; e_x^2 + e_y^2 + e_z^2 = d - 1\,\bigr\}, \tag{6}
$$

комбинаторные инварианты которой (число треугольных граней $N_{\mathrm{tri}}(d)$, квадратных граней $N_{\mathrm{sq}}(d)$, вершин $|V_{O_2}(d)|$, степеней граней и квадрат евклидовой длины вершины $|e|_2^2$) при $d = 3$ имеют вид:

<a id="eq:cuboct-triangles"></a><a id="eq:cuboct-squares"></a><a id="eq:cuboct-vertices"></a><a id="eq:cuboct-din"></a><a id="eq:cuboct-dout"></a><a id="eq:cuboct-norm2"></a>

$$
\begin{aligned}
 N_{\mathrm{tri}}(d) &= 2^d = 8, \\
 N_{\mathrm{sq}}(d) &= 2d = 6, \\
 |V_{O_2}(d)| &= 2d(d-1) = 12, \\
 d_{\mathrm{in}}(\square) &= 4, \\
 d_{\mathrm{out}}(E)(d) &= 2^d - d = 5, \\
 |e|_2^2 &= e_x^2 + e_y^2 + e_z^2 = d - 1 = 2. \end{aligned} \tag{7}
$$

Поскольку евклидов радиус каждой вершины $e \in O_2(3)$ равен $|e|_2 = \sqrt{2}$, нормированные направляющие векторы вершин $e / |e|_2 = \frac{1}{\sqrt{2}}(e_x, e_y, e_z)$ и лемнискатический модуль $k = 1/|e|_2 = \frac{\sqrt{2}}{2}$ принадлежат квадратичному полю $\mathbb{Q}(\sqrt{2})$, тогда как плоские вращения Вейерштрасса действуют в поле Гаусса $\mathbb{Q}(i)$. Соответствующее фазовое кольцо $\mathbb{Z}_{N_{\mathrm{ring}}(d)}$ при $d = 3$ определяется параметрами:

<a id="eq:ring-quarter"></a><a id="eq:ring-half"></a><a id="eq:ring-full"></a><a id="eq:ring-bisector"></a>

$$
\begin{aligned}
 Q_\square(d) &= 2^{N_{\mathrm{tri}}(d) - 1} = 128, \\
 \Phi_{\mathrm{half}}(d) &= 2\,Q_\square(d) = 256, \\
 N_{\mathrm{ring}}(d) &= 4\,Q_\square(d) = 512, \\
 K_P(d) &= \frac{N_{\mathrm{ring}}(d)}{N_{\mathrm{tri}}(d)} = 64. \end{aligned} \tag{8}
$$

Все определения и теоремы настоящей статьи формализованы в модуле системы **Lean 4** \[[Moura2021](#bib:Moura2021)\].

## Дискретная экспонента Эйлера, константный вронскиан и однородная арифметика в полях $\mathbb{Q}(i)$ и $\mathbb{Q}(\sqrt{2})$ {#sec:wronskian-euler}

Для произвольного четверть-периода $Q = Q_\square(d) \ge 1$, полупериода $\Phi_{\mathrm{half}}(d) = 2Q$ и полного периода $N_{\mathrm{ring}}(d) = 4Q$ определим симметричную свёртку целого аргумента $x \in \mathbb{Z}$ в интервал $(-\Phi_{\mathrm{half}}(d),\, \Phi_{\mathrm{half}}(d)]$:

<a id="eq:wrap-ring"></a>

$$
\mathrm{wrap}_d(x) \;:=\; \Phi_{\mathrm{half}}(d) - \bigl((\Phi_{\mathrm{half}}(d) - x) \bmod N_{\mathrm{ring}}(d)\bigr). \tag{9}
$$

С её помощью кусочно-линейные проекции косинуса и синуса на $\mathbb{Z}_{4Q}$ задаются без ветвлений формулами:

<a id="eq:proj-c"></a><a id="eq:proj-s"></a>

$$
\begin{aligned}
 \mathcal{C}_d(\varphi) &:= Q_\square(d) - |\mathrm{wrap}_d(\varphi)|, \\
 \mathcal{S}_d(\varphi) &:= \mathcal{C}_d\bigl(\varphi - Q_\square(d)\bigr). \end{aligned} \tag{10}
$$

<a id="def:euler-exp-wronskian"></a>
!!! info "Определение 1 (Дискретная экспонента Эйлера и одношаговый разностный вронскиан)"

    *Дискретной экспонентой Эйлера* на циклическом фазовом кольце $\mathbb{Z}_{N_{\mathrm{ring}}(d)}$ называется упорядоченная пара проекций

    <a id="eq:euler-exp-pair"></a>

    $$
    \mathcal{E}_d(\varphi) \;:=\; \bigl(\mathcal{C}_d(\varphi),\, \mathcal{S}_d(\varphi)\bigr) \;\in\; \mathbb{Z}^2. \tag{11}
    $$

    *Одношаговым разностным вронскианом* пары $(\mathcal{C}_d, \mathcal{S}_d)$ называется величина

    <a id="eq:rotator-wronskian"></a>

    $$
    \mathcal{W}_d(\varphi) \;:=\; \mathcal{C}_d(\varphi)\,\mathcal{S}_d(\varphi+1) - \mathcal{S}_d(\varphi)\,\mathcal{C}_d(\varphi+1)
     \;=\; \mathcal{C}_d(\varphi)\,\Delta\mathcal{S}_d(\varphi) - \mathcal{S}_d(\varphi)\,\Delta\mathcal{C}_d(\varphi), \tag{12}
    $$

    где $\Delta f(\varphi) = f(\varphi+1) - f(\varphi)$ — оператор прямой первой разности.

Каждой фазе $\varphi \in \mathbb{Z}_{N_{\mathrm{ring}}(d)}$ сопоставим однородную проективную тройку Вейерштрасса на евклидовой окружности $X^2 + Y^2 = R^2$:

<a id="eq:weierstrass-x"></a><a id="eq:weierstrass-y"></a><a id="eq:weierstrass-r"></a>

$$
\begin{aligned}
 X_d(\varphi) &:= \mathcal{C}_d(\varphi)^2 - \mathcal{S}_d(\varphi)^2, \\
 Y_d(\varphi) &:= 2\,\mathcal{C}_d(\varphi)\,\mathcal{S}_d(\varphi), \\
 R_d(\varphi) &:= \mathcal{C}_d(\varphi)^2 + \mathcal{S}_d(\varphi)^2. \end{aligned} \tag{13}
$$

<a id="thm:main-1"></a>
!!! note "Теорема 1 (Дискретное тождество Эйлера, многооборотная периодичность и константный вронскиан)"

    Для произвольного четверть-периода $Q \in \mathbb{Z}$, внутриквадрантной фазы $m \in \mathbb{Z}$, числа полных оборотов $k_{\mathrm{turns}} \in \mathbb{Z}$ и горизонта интегрирования $L \in \mathbb{N}$ дискретная экспонента Эйлера $\mathcal{E}_Q = (\mathcal{C}_Q, \mathcal{S}_Q)$ на $\mathbb{Z}_{4Q}$ удовлетворяет следующим законам:

    1.  **Многооборотная периодичность и постоянство $L^1$-нормы:**

        <a id="eq:rotator-period"></a><a id="eq:rotator-l1"></a>

        $$
        \begin{aligned}
         \mathcal{E}_Q(\varphi + 4Q\,k_{\mathrm{turns}}) &= \mathcal{E}_Q(\varphi), \\
         |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)| &\equiv Q. \end{aligned} \tag{14}
        $$

    2.  **Поворот на четверть периода и дискретное тождество Эйлера $e^{i\pi} + 1 = 0$:**

        <a id="eq:rotator-quarter-turn"></a><a id="eq:rotator-euler-identity"></a>

        $$
        \begin{aligned}
         \mathcal{E}_Q(\varphi + Q) &= \bigl(-\mathcal{S}_Q(\varphi),\, +\mathcal{C}_Q(\varphi)\bigr), \\
         \mathcal{E}_Q(\varphi + 2Q) + \mathcal{E}_Q(\varphi) &= (0,\, 0). \end{aligned} \tag{15}
        $$

    3.  **Тождественное постоянство одношагового вронскиана:** во всех четырёх квадрантах и во всех четырёх угловых вершинах $L^1$-алмаза разностный вронскиан тождественно равен константе $Q$:

        <a id="eq:constant-wronskian-all-512"></a>

        $$
        \mathcal{W}_Q(\varphi) \;=\; (Q - m)(m + 1) - m(Q - m - 1) \;\equiv\; Q
         \qquad (\forall Q, m \in \mathbb{Z}). \tag{16}
        $$

    4.  **Вынесение поточечно-постоянных инвариантов за знак дискретного интеграла:** для любого поточечно-постоянного инварианта $g(\varphi) \equiv c_{\mathrm{inv}}$ и произвольного множителя $c_{\mathrm{sq}} \in \mathbb{Z}$ на любом интервале длины $L \in \mathbb{N}$ выполняются равенства:

        <a id="eq:constant-extraction"></a><a id="eq:linear-factor-extraction"></a>

        $$
        \begin{aligned}
         \sum_{\varphi=0}^{L-1} g(\varphi) &= c_{\mathrm{inv}}\sum_{\varphi=0}^{L-1} 1 \;=\; L\cdot c_{\mathrm{inv}}, \\
         \sum_{\varphi=0}^{L-1} c_{\mathrm{sq}}\,f(\varphi) &= c_{\mathrm{sq}}\sum_{\varphi=0}^{L-1} f(\varphi). \end{aligned} \tag{17}
        $$

???+ success "Доказательство"

    Докажем утверждения (i)–(iv) последовательно.

    Пункт (i). По определению [(9)](#eq:wrap-ring) сдвиг аргумента $x$ на целое кратное полного периода $4Q\,k_{\mathrm{turns}}$ не меняет вычет по модулю $4Q$:

    $$
    \bigl(2Q - (\varphi + 4Q\,k_{\mathrm{turns}})\bigr) \bmod 4Q \;=\; (2Q - \varphi) \bmod 4Q,
    $$

    откуда $\mathrm{wrap}_Q(\varphi + 4Q\,k_{\mathrm{turns}}) = \mathrm{wrap}_Q(\varphi)$ и, следовательно, выполняется [(14)](#eq:rotator-period). Внутри каждого из четырёх квадрантов с локальной фазой $m \in [0, Q]$ проекции принимают знаковые значения $\pm(Q - m)$ и $\pm m$, сумма модулей которых равна

    $$
    |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)| \;=\; (Q - m) + m \;\equiv\; Q,
    $$

    что доказывает [(14)](#eq:rotator-l1).

    Пункт (ii). Из определения синуса [(10)](#eq:proj-s) непосредственно следует

    $$
    \mathcal{S}_Q(\varphi + Q) \;=\; \mathcal{C}_Q(\varphi + Q - Q) \;=\; \mathcal{C}_Q(\varphi).
    $$

    Сдвиг фазы на полупериод $+2Q$ отражает модуль симметричной свёртки относительно середины квадранта:

    $$
    |\mathrm{wrap}_Q(\varphi + 2Q)| \;=\; 2Q - |\mathrm{wrap}_Q(\varphi)|.
    $$

    Подставляя это соотношение в [(10)](#eq:proj-c), получаем антипериодичность косинуса и синуса:

    $$
    \begin{aligned}
     \mathcal{C}_Q(\varphi + 2Q) &= Q - \bigl(2Q - |\mathrm{wrap}_Q(\varphi)|\bigr) \;=\; -\bigl(Q - |\mathrm{wrap}_Q(\varphi)|\bigr) \;=\; -\mathcal{C}_Q(\varphi), \\
     \mathcal{S}_Q(\varphi + 2Q) &= \mathcal{C}_Q(\varphi + Q) \;=\; -\mathcal{C}_Q(\varphi - Q) \;=\; -\mathcal{S}_Q(\varphi),
    \end{aligned}
    $$

    откуда следуют оба тождества [(15)](#eq:rotator-quarter-turn) и [(15)](#eq:rotator-euler-identity).

    Пункт (iii). В Квадранте I ($0 \le m < Q$) соседние состояния равны

    $$
    \begin{aligned}
     \mathcal{E}_Q(m) &= (Q - m,\, m), \\
     \mathcal{E}_Q(m + 1) &= (Q - m - 1,\, m + 1).
    \end{aligned}
    $$

    Подставляя их в определение вронскиана [(12)](#eq:rotator-wronskian) и раскрывая скобки в кольце $\mathbb{Z}$, находим:

    $$
    \begin{aligned}
     \mathcal{W}_Q(m) &= (Q - m)(m + 1) - m(Q - m - 1) \\
     &= (Qm + Q - m^2 - m) - (Qm - m^2 - m) \\
     &\equiv Q.
    \end{aligned}
    $$

    В угловой вершине алмаза $m = Q$, где разность $\Delta\mathcal{C}_Q$ меняет знак с -1 на +1, имеем

    $$
    \begin{aligned}
     \mathcal{E}_Q(Q) &= (0,\, Q), \\
     \mathcal{E}_Q(Q + 1) &= (-1,\, Q - 1).
    \end{aligned}
    $$

    Поскольку излом наклона $\Delta\mathcal{C}_Q$ умножается на обращающуюся в этой вершине в нуль координату $\mathcal{C}_Q(Q) = 0$, вронскиан в вершине сохраняет то же самое значение:

    $$
    \mathcal{W}_Q(Q) \;=\; 0\cdot(Q - 1) - Q\cdot(-1) \;=\; Q.
    $$

    В силу симметрии четверти оборота [(15)](#eq:rotator-quarter-turn) то же равенство выполняется во всех четырёх вершинах $(Q,0)$, $(0,Q)$, $(-Q,0)$ и $(0,-Q)$.

    Пункт (iv). При $g(\varphi) = c_{\mathrm{inv}}$ для всех $\varphi \in \mathbb{Z}$ индукция по верхнему пределу $L \in \mathbb{N}$ с шагом

    $$
    \sum_{\varphi=0}^{L} c_{\mathrm{inv}} \;=\; \sum_{\varphi=0}^{L-1} c_{\mathrm{inv}} + c_{\mathrm{inv}} \;=\; L\cdot c_{\mathrm{inv}} + c_{\mathrm{inv}} \;=\; (L + 1)\,c_{\mathrm{inv}}
    $$

    доказывает [(17)](#eq:constant-extraction), а дистрибутивность умножения в $\mathbb{Z}$ даёт [(17)](#eq:linear-factor-extraction). ◻

<a id="thm:main-1b"></a>
!!! note "Теорема 2 (Тождество окружности Вейерштрасса и шаговые законы Брахмагупты)"

    Для любых целочисленных проекций $\mathcal{C}_0, \mathcal{S}_0, \mathcal{C}_1, \mathcal{S}_1 \in \mathbb{Z}$ координаты Вейерштрасса [(13)](#eq:weierstrass-x)–[(13)](#eq:weierstrass-r) удовлетворяют тождеству евклидовой окружности

    <a id="eq:weierstrass-circle-id"></a>

    $$
    X_0^2 + Y_0^2 \;=\; (\mathcal{C}_0^2 - \mathcal{S}_0^2)^2 + (2\mathcal{C}_0\mathcal{S}_0)^2 \;=\; (\mathcal{C}_0^2 + \mathcal{S}_0^2)^2 \;=\; R_0^2, \tag{18}
    $$

    а для скалярного произведения $\mathcal{I} = \mathcal{C}_0\mathcal{C}_1 + \mathcal{S}_0\mathcal{S}_1$ и вронскиана $\mathcal{W} = \mathcal{C}_0\mathcal{S}_1 - \mathcal{S}_0\mathcal{C}_1$ двух состояний выполняются три шаговых соотношения Вейерштрасса:

    <a id="eq:brahmagupta-step-1"></a><a id="eq:brahmagupta-step-2"></a><a id="eq:brahmagupta-step-3"></a>

    $$
    \begin{aligned}
     R_0 R_1 - \mathcal{I}^2 &= \mathcal{W}^2, \\
     X_0 Y_1 - Y_0 X_1 &= 2\,\mathcal{W}\,\mathcal{I}, \\
     X_0 X_1 + Y_0 Y_1 &= \mathcal{I}^2 - \mathcal{W}^2. \end{aligned} \tag{19}
    $$

???+ success "Доказательство"

    Раскрывая квадраты в левой части [(18)](#eq:weierstrass-circle-id), получаем:

    $$
    \begin{aligned}
     X_0^2 + Y_0^2 &= (\mathcal{C}_0^4 - 2\mathcal{C}_0^2\mathcal{S}_0^2 + \mathcal{S}_0^4) + 4\mathcal{C}_0^2\mathcal{S}_0^2 \\
     &= \mathcal{C}_0^4 + 2\mathcal{C}_0^2\mathcal{S}_0^2 + \mathcal{S}_0^4 \\
     &= (\mathcal{C}_0^2 + \mathcal{S}_0^2)^2 \;=\; R_0^2.
    \end{aligned}
    $$

    Соотношение [(19)](#eq:brahmagupta-step-1) следует из двухквадратного тождества Брахмагупты–Фибоначчи:

    $$
    \begin{aligned}
     R_0 R_1 &= (\mathcal{C}_0^2 + \mathcal{S}_0^2)(\mathcal{C}_1^2 + \mathcal{S}_1^2) \\
     &= (\mathcal{C}_0\mathcal{C}_1 + \mathcal{S}_0\mathcal{S}_1)^2 + (\mathcal{C}_0\mathcal{S}_1 - \mathcal{S}_0\mathcal{C}_1)^2 \\
     &= \mathcal{I}^2 + \mathcal{W}^2.
    \end{aligned}
    $$

    Для вывода [(19)](#eq:brahmagupta-step-2) и [(19)](#eq:brahmagupta-step-3) рассмотрим в гауссовом кольце $\mathbb{Z}[i]$ элементы $z_0 = \mathcal{C}_0 + i\mathcal{S}_0$ и $z_1 = \mathcal{C}_1 + i\mathcal{S}_1$. Тогда

    $$
    \begin{aligned}
     \bar{z}_0 z_1 &= (\mathcal{C}_0 - i\mathcal{S}_0)(\mathcal{C}_1 + i\mathcal{S}_1) \;=\; \mathcal{I} + i\mathcal{W}, \\
     z_0^2 &= X_0 + iY_0, \\
     z_1^2 &= X_1 + iY_1.
    \end{aligned}
    $$

    Возводя равенство $\bar{z}_0 z_1 = \mathcal{I} + i\mathcal{W}$ в квадрат, получаем:

    $$
    (X_0 X_1 + Y_0 Y_1) + i(X_0 Y_1 - Y_0 X_1) \;=\; \bar{z}_0^2 z_1^2 \;=\; (\mathcal{I} + i\mathcal{W})^2 \;=\; (\mathcal{I}^2 - \mathcal{W}^2) + i(2\mathcal{W}\mathcal{I}).
    $$

    Приравнивание вещественных и мнимых частей даёт [(19)](#eq:brahmagupta-step-2) и [(19)](#eq:brahmagupta-step-3). ◻

<a id="thm:main-1c"></a>
!!! note "Теорема 3 (Основная теорема дискретного анализа Ньютона–Лейбница для первообразных сумм)"

    Для любой функции $f\colon \mathbb{Z} \to \mathbb{Z}$ с первообразной суммой

    <a id="eq:antiderivative-sum-def"></a>

    $$
    \Phi_f(L) \;:=\; \sum_{\varphi=0}^{L-1} f(\varphi) \tag{20}
    $$

    и для любых $d, L \in \mathbb{N}$ и числа оборотов $k_{\mathrm{turns}} \in \mathbb{Z}$ выполняются тождества:

    <a id="eq:newton-leibniz-general"></a><a id="eq:newton-leibniz-c"></a><a id="eq:newton-leibniz-s"></a><a id="eq:full-turn-zero"></a><a id="eq:half-wave-area"></a>

    $$
    \begin{aligned}
     \Delta\Phi_f(L) &= \sum_{\varphi=0}^{L} f(\varphi) - \sum_{\varphi=0}^{L-1} f(\varphi) \;=\; f(L), \\
     \Delta\Phi_{\mathcal{C}}(d, L) &= \mathcal{C}_d(L), \\
     \Delta\Phi_{\mathcal{S}}(d, L) &= \mathcal{S}_d(L), \\
     k_{\mathrm{turns}}\,\Phi_{\mathcal{C}}(3, 512) &= k_{\mathrm{turns}}\,\Phi_{\mathcal{S}}(3, 512) \;=\; 0, \\
     k_{\mathrm{turns}}\,\Phi_{\mathcal{S}}(3, 256) &= 16\,384\,k_{\mathrm{turns}}. \end{aligned} \tag{21}
    $$

???+ success "Доказательство"

    Из рекуррентного определения суммы [(20)](#eq:antiderivative-sum-def) имеем

    $$
    \Delta\Phi_f(L) \;=\; \Phi_f(L + 1) - \Phi_f(L) \;=\; \biggl(\sum_{\varphi=0}^{L-1} f(\varphi) + f(L)\biggr) - \sum_{\varphi=0}^{L-1} f(\varphi) \;=\; f(L),
    $$

    что доказывает [(21)](#eq:newton-leibniz-general)–[(21)](#eq:newton-leibniz-s). На полном периоде $N_{\mathrm{ring}}(3) = 512 = 4Q$ ($Q = 128$) разбиение диапазона суммирования на 256 антиподальных пар $(\varphi,\, \varphi + 256)$ для $\varphi \in [0, 255]$ даёт

    $$
    \sum_{\varphi=0}^{511} \mathcal{E}_3(\varphi) \;=\; \sum_{\varphi=0}^{255} \bigl(\mathcal{E}_3(\varphi) + \mathcal{E}_3(\varphi + 256)\bigr) \;=\; (0,\, 0)
    $$

    в силу тождества Эйлера [(15)](#eq:rotator-euler-identity), откуда следует [(21)](#eq:full-turn-zero). На положительной полуволне $\varphi \in [0, 255]$ ($2Q = 256$) группировка пар $(m,\, Q + m)$ при $m \in [0, Q - 1]$ даёт

    $$
    \mathcal{S}_Q(m) + \mathcal{S}_Q(Q + m) \;=\; m + (Q - m) \;=\; Q,
    $$

    откуда сумма по полуволне равна

    $$
    \Phi_{\mathcal{S}}(3, 256) \;=\; \sum_{m=0}^{Q-1} Q \;=\; Q^2 \;=\; 128^2 \;=\; 16\,384,
    $$

    что доказывает [(21)](#eq:half-wave-area). ◻

<a id="rem:quarter-square"></a>
!!! tip "Замечание 1 (Четверть-квадратное умножение)"

    Вместе с Теоремой [Теорема 3](#thm:main-1c) в состав `thm1` включено тождество четверть-квадратного умножения

    <a id="eq:quarter-square-mul"></a>

    $$
    (x + y)^2 - (x - y)^2 \;=\; 4xy \qquad (\forall x, y \in \mathbb{Z}), \tag{22}
    $$

    сводящее билинейные произведения координат Вейерштрасса и вронскиана к разности квадратов сумм и разностей.

<a id="thm:main-34-field"></a>
!!! note "Теорема 4 (Однородная проективная арифметика полей $\mathbb{Q}(i)$ и $\mathbb{Q}(\sqrt{2})$)"

    В отличие от кольца вычетов $\mathbb{Z}_{4Q}$ по составному модулю $4Q$ (имеющего делители нуля), однородные тройки $(X, Y, R) \in \mathbb{Z}^3$ ($R \ge 1$) и $(a, b, D) \in \mathbb{Z}^3$ ($D \ge 1$) задают точную проективную арифметику в числовых полях $\mathbb{Q}(i)$ и $\mathbb{Q}(\sqrt{2})$, а каждая точка $(C, S) = (\mathcal{C}_Q(\varphi), \mathcal{S}_Q(\varphi))$ на $L^1$-алмазе $|C| + |S| = Q \ge 1$ и её рациональный подъём $(X_T, Y_T, R_T) = (C^2 - S^2, 2CS, C^2 + S^2)$ вкладываются в мультипликативную группу $\mathbb{Q}(i)^\times$ ненулевых обратимых элементов поля $\mathbb{Q}(i)$ (`thm34`, `thm35`, `thm38`):

    1.  **Строгая положительность нормы на $L^1$-алмазе и замкнутость в $\mathbb{Q}(i)^\times$:** при $|C| + |S| = Q \ge 1$ выполняются неравенства

        <a id="eq:diamond-norm-positivity"></a><a id="eq:weierstrass-denom-pos"></a>

        $$
        \begin{aligned}
         2\bigl(C^2 + S^2\bigr) &= (C + S)^2 + (C - S)^2 \;\ge\; Q^2 \;\ge\; 1, \\
         R_T(\varphi) &= C^2 + S^2 \;\ge\; 1 \;>\; 0, \end{aligned} \tag{23}
        $$

        а в силу мультипликативности нормы Брахмагупты–Фибоначчи

        <a id="eq:brahmagupta-no-zero-divisors"></a>

        $$
        (C_1 C_2 - S_1 S_2)^2 + (C_1 S_2 + S_1 C_2)^2 \;=\; (C_1^2 + S_1^2)(C_2^2 + S_2^2) \;\ge\; 1 \tag{24}
        $$

        гауссово произведение любых двух точек $L^1$-алмаза отлично от нуля и обратимо в $\mathbb{Q}(i)$.

    2.  **Аксиомы поля и мультипликативный обратный в $\mathbb{Q}(i)$:** на однородных тройках $(X, Y, R) \in \mathbb{Z}^3$, представляющих элемент $(X + iY)/R \in \mathbb{Q}(i)$, операции сложения и умножения

        <a id="eq:gauss-field-add"></a><a id="eq:gauss-field-mul"></a>

        $$
        \begin{aligned}
         (X_1, Y_1, R_1) \oplus (X_2, Y_2, R_2) &:= \bigl(X_1 R_2 + X_2 R_1,\; Y_1 R_2 + Y_2 R_1,\; R_1 R_2\bigr), \\
         (X_1, Y_1, R_1) \otimes (X_2, Y_2, R_2) &:= \bigl(X_1 X_2 - Y_1 Y_2,\; X_1 Y_2 + Y_1 X_2,\; R_1 R_2\bigr) \end{aligned} \tag{25}
        $$

        коммутативны, ассоциативны и дистрибутивны, противоположный по сложению элемент $(-X, -Y, R)$ даёт $(X, Y, R) \oplus (-X, -Y, R) = (0, 0, R^2)$, а мультипликативный обратный

        <a id="eq:gauss-field-inv-def"></a>

        $$
        \texttt{gaussFieldInv}(X, Y, R) \;:=\; \bigl(RX,\; -RY,\; X^2 + Y^2\bigr) \tag{26}
        $$

        при $R \ge 1$ и $X^2 + Y^2 \ge 1$ удовлетворяет тождеству проективной единицы:

        <a id="eq:gauss-field-inverse"></a>

        $$
        (X, Y, R) \otimes \bigl(RX,\; -RY,\; X^2 + Y^2\bigr) \;=\; \bigl(R(X^2 + Y^2),\; 0,\; R(X^2 + Y^2)\bigr) \;\sim\; (1, 0, 1). \tag{27}
        $$

    3.  **Аксиомы поля в $\mathbb{Q}(\sqrt{m})$ ($m = d - 1$) для произвольной размерности $d$ и круговое замыкание $\mathbb{Q}(i, \sqrt{2}) = \mathbb{Q}(\zeta_8)$ при $d = 3$ (`thm34`, `thm39`):** для произвольного параметра размерности $m = d - 1 \in \mathbb{Z}$ на однородных тройках $(a, b, D) \in \mathbb{Z}^3$, представляющих элемент $(a + b\sqrt{m})/D \in \mathbb{Q}(\sqrt{m})$, операции

        <a id="eq:sqrt2-field-add"></a><a id="eq:sqrt2-field-mul"></a>

        $$
        \begin{aligned}
         (a_1, b_1, D_1) \oplus_{\sqrt{m}} (a_2, b_2, D_2) &:= \bigl(a_1 D_2 + a_2 D_1,\; b_1 D_2 + b_2 D_1,\; D_1 D_2\bigr), \\
         (a_1, b_1, D_1) \otimes_{\sqrt{m}} (a_2, b_2, D_2) &:= \bigl(a_1 a_2 + m\,b_1 b_2,\; a_1 b_2 + b_1 a_2,\; D_1 D_2\bigr) \end{aligned} \tag{28}
        $$

        коммутативны, ассоциативны и дистрибутивны, квадратичная норма Пелля мультипликативна:

        <a id="eq:pell-norm-mult"></a>

        $$
        (a_1 a_2 + m\,b_1 b_2)^2 - m\,(a_1 b_2 + b_1 a_2)^2 \;=\; (a_1^2 - m\,b_1^2)(a_2^2 - m\,b_2^2), \tag{29}
        $$

        а мультипликативный обратный $\texttt{quadFieldInv}_m(a, b, D):= (Da,\, -Db,\, a^2 - m\,b^2)$ при $a^2 - m\,b^2 \ne 0$ даёт

        <a id="eq:sqrt2-field-inverse"></a>

        $$
        (a, b, D) \otimes_{\sqrt{m}} \bigl(Da,\; -Db,\; a^2 - m\,b^2\bigr) \;=\; \bigl(D(a^2 - m\,b^2),\; 0,\; D(a^2 - m\,b^2)\bigr) \;\sim\; (1, 0, 1). \tag{30}
        $$

        При $d = 3$ ($m = 2$) композит полей $\mathbb{Q}(i)$ и $\mathbb{Q}(\sqrt{2})$ образует круговое биквадратичное поле $\mathbb{Q}(i, \sqrt{2}) = \mathbb{Q}(\zeta_8)$ из однородных пятёрок $(a, b, c, d_{\mathrm{im}}, D) \in \mathbb{Z}^5$, представляющих $\bigl((a + b\sqrt{2}) + i(c + d_{\mathrm{im}}\sqrt{2})\bigr)/D$, в котором первообразный корень 8-й степени из единицы

        <a id="eq:zeta8-def"></a>

        $$
        \zeta_8 \;:=\; \frac{\sqrt{2} + i\sqrt{2}}{2} \;\longleftrightarrow\; (0,\; 1,\; 0,\; 1,\; 2) \tag{31}
        $$

        совпадает с нормированным вектором биссектрисы стационарной фазы Френеля $\psi = K_P(3) = 64$, где $\mathcal{E}_3(64) = (64, 64)$, и удовлетворяет точным соотношениям в $\mathbb{Q}(i, \sqrt{2})$:

        <a id="eq:zeta8-sq"></a><a id="eq:zeta8-pow4"></a><a id="eq:zeta8-pow8"></a><a id="eq:zeta8-norm"></a>

        $$
        \begin{aligned}
         \zeta_8^2 &= (0,\; 0,\; 4,\; 0,\; 4) \;\sim\; i, \\
         \zeta_8^4 &= (-16,\; 0,\; 0,\; 0,\; 16) \;\sim\; -1, \\
         \zeta_8^8 &= (256,\; 0,\; 0,\; 0,\; 256) \;\sim\; +1, \\
         \zeta_8\,\bar{\zeta}_8 &= (4,\; 0,\; 0,\; 0,\; 4) \;\sim\; +1. \end{aligned} \tag{32}
        $$

    4.  **Оператор производной $Df$, закон вронскиана для производной частного и вариационная производная Эйлера–Лагранжа (`thm35`):** для любых функций $f, g\colon \mathbb{Z} \to \mathbb{Z}$ оператор производной $(Df)(x) = f(x+1) - f(x)$ удовлетворяет линейности, правилу Лейбница, формуле второй производной и закону вронскиана для числителя производной частного $D(f/g)$:

        <a id="eq:deriv-lin"></a><a id="eq:deriv-leibniz"></a><a id="eq:deriv-second"></a><a id="eq:deriv-quotient-wronskian"></a>

        $$
        \begin{aligned}
         D(af + bg)(x) &= a\,Df(x) + b\,Dg(x), \\
         D(f\cdot g)(x) &= f(x+1)\,Dg(x) + Df(x)\,g(x), \\
         D(Df)(x) &= f(x+2) - 2f(x+1) + f(x), \\
         f(x+1)g(x) - f(x)g(x+1) &= g(x)\,Df(x) - f(x)\,Dg(x) \;=\; -\mathcal{W}(f, g)(x). \end{aligned} \tag{33}
        $$

        Для функционала действия составной траектории $(L_1, w, L_2)$ вида

        <a id="eq:cascade-action-def"></a>

        $$
        \mathcal{S}(D_w) \;=\; Q_2\bigl(Q_w D_1 + P_1 D_w\bigr) + P_1 P_w D_2 \tag{34}
        $$

        вариация активного участка $D_w \mapsto D_w'$ при закреплённых краевых множителях $(P_w, Q_w)$ равна

        <a id="eq:variational-euler-lagrange"></a>

        $$
        \delta\mathcal{S} \;=\; \mathcal{S}(D_w') - \mathcal{S}(D_w) \;=\; P_1\,(D_w' - D_w)\,Q_2, \tag{35}
        $$

        причём при $P_1, Q_2 \ge 1$ стационарность $\delta\mathcal{S} = 0$ равносильна $D_w' = D_w$.

    5.  **Индуктивная башня высших разностных производных $D^n f$ всех порядков $n \in \mathbb{N}$ (дискретный алгебраический аналог класса $C^\infty$) и точный ряд Тейлора и Ньютона (`thm38`):** термин «дискретная $C^\infty$-башня» употребляется здесь строго как алгебраический аналог бесконечной дифференцируемости на решётке $\mathbb{Z}$ (существование конечных разностей всех порядков $n \in \mathbb{N}$ без обращения знаменателей в нуль, в отличие от топологической гладкости на континуальных многообразиях). Индуктивная башня производных

        <a id="eq:field-deriv-n-def"></a>

        $$
        (D^0 f)(x) \;:=\; f(x),
         \qquad
         (D^{n+1} f)(x) \;:=\; (D^n f)(x+1) - (D^n f)(x) \tag{36}
        $$

        удовлетворяет полугрупповому закону композиции

        <a id="eq:field-deriv-composition"></a>

        $$
        D^m\bigl(D^n f\bigr)(x) \;=\; \bigl(D^{m+n} f\bigr)(x)
         \qquad (\forall m, n \in \mathbb{N}), \tag{37}
        $$

        обращает в нуль производные квадратичного многочлена $f_2(x) = c_2 x^2 + c_1 x + c_0$ при всех порядках $n \ge 3$ и кубического многочлена $f_3(x) = c_3 x^3 + c_2 x^2 + c_1 x + c_0$ при всех порядках $n \ge 4$, восстанавливает $f_2(x+h)$ и $f_3(x+h)$ точными конечными рядами Тейлора и Ньютона без остаточного члена:

        <a id="eq:taylor-newton-quad"></a><a id="eq:taylor-newton-cubic"></a>

        $$
        \begin{aligned}
         2\,f_2(x+h) &= 2\,f_2(x) + 2h\,Df_2(x) + h(h-1)\,D^2f_2(x), \\
         6\,f_3(x+h) &= 6\,f_3(x) + 6h\,Df_3(x) + 3h(h-1)\,D^2f_3(x) + h(h-1)(h-2)\,D^3f_3(x), \end{aligned} \tag{38}
        $$

        и задаёт замкнутую проективную формулу $n$-й производной отношения $D^n(f/g)(x) = N_n(x) / G_n(x)$ во всех порядках $n \in \mathbb{N}$ (`thm38`, `thm39`), где для однородного знаменателя Вейерштрасса $g(t) = R_3(t) = \mathcal{C}_3(t)^2 + \mathcal{S}_3(t)^2$ безусловно (для всех $n \in \mathbb{N}$ и $x \in \mathbb{Z}$) выполняется $1 \le g(t)$ и $1 \le G_n(x)$:

        <a id="eq:quotient-deriv-n-base"></a><a id="eq:quotient-deriv-n-numer"></a><a id="eq:c-infinity-denom-pos"></a>

        $$
        \begin{aligned}
         N_0(x) &:= f(x), \qquad G_0(x) \;:=\; g(x), \\
         N_{n+1}(x) &:= N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1), \\
         G_n(x) &:= \prod_{j=0}^{n} g(x+j) \;\ge\; 1, \end{aligned} \tag{39}
        $$

        удовлетворяющую тождеству сдвига знаменателя и проективному закону шага дифференцирования без деления:

        <a id="eq:quotient-denom-shift"></a><a id="eq:quotient-deriv-step-cancel"></a>

        $$
        \begin{aligned}
         G_n(x+1)\,g(x) &= g(x+n+1)\,G_n(x) \;=\; G_{n+1}(x), \\
         \bigl(N_n(x+1)\,G_n(x) - N_n(x)\,G_n(x+1)\bigr)\,g(x) &= N_{n+1}(x)\,G_n(x). \end{aligned} \tag{40}
        $$

???+ success "Доказательство"

    Докажем пункты (i)–(v) по порядку.

    Пункт (i). Раскрытие квадратов даёт тождество параллелограмма:

    $$
    (C + S)^2 + (C - S)^2 \;=\; (C^2 + 2CS + S^2) + (C^2 - 2CS + S^2) \;=\; 2(C^2 + S^2).
    $$

    На $L^1$-алмазе $|C| + |S| = Q \ge 1$ числа $C$ и $S$ имеют либо одинаковые знаки (тогда $|C + S| = |C| + |S| = Q$), либо противоположные знаки (тогда $|C - S| = |C| + |S| = Q$). В обоих случаях одно из слагаемых $(C + S)^2$ или $(C - S)^2$ равно $Q^2 \ge 1$, а второе неотрицательно как квадрат целого числа. Это даёт [(23)](#eq:diamond-norm-positivity) и [(23)](#eq:weierstrass-denom-pos). Равенство [(24)](#eq:brahmagupta-no-zero-divisors) есть тождество Брахмагупты–Фибоначчи; поскольку произведение двух целых чисел $\ge 1$ также $\ge 1$, произведение двух точек алмаза никогда не обращается в нуль.

    Пункты (ii)–(iii). Коммутативность, ассоциативность и дистрибутивность операций [(25)](#eq:gauss-field-add)–[(25)](#eq:gauss-field-mul) и [(28)](#eq:sqrt2-field-add)–[(28)](#eq:sqrt2-field-mul), а также мультипликативность нормы Пелля [(29)](#eq:pell-norm-mult) проверяются прямым раскрытием скобок в кольце многочленов над $\mathbb{Z}$. Вычислим произведение в левой части [(27)](#eq:gauss-field-inverse) по правилу [(25)](#eq:gauss-field-mul):

    $$
    \begin{aligned}
     (X, Y, R) \otimes \bigl(RX,\; -RY,\; X^2 + Y^2\bigr)
     &= \bigl(X(RX) - Y(-RY),\; X(-RY) + Y(RX),\; R(X^2 + Y^2)\bigr) \\
     &= \bigl(R(X^2 + Y^2),\; 0,\; R(X^2 + Y^2)\bigr).
    \end{aligned}
    $$

    Так как первая и третья компоненты совпадают и равны $R(X^2 + Y^2) \ge 1$, полученная тройка проективно эквивалентна единице $(1, 0, 1)$. Аналогично по правилу [(28)](#eq:sqrt2-field-mul) в поле $\mathbb{Q}(\sqrt{m})$ при любом $m \in \mathbb{Z}$ имеем:

    $$
    \begin{aligned}
     (a, b, D) \otimes_{\sqrt{m}} \bigl(Da,\; -Db,\; a^2 - m\,b^2\bigr)
     &= \bigl(a(Da) + m\,b(-Db),\; a(-Db) + b(Da),\; D(a^2 - m\,b^2)\bigr) \\
     &= \bigl(D(a^2 - m\,b^2),\; 0,\; D(a^2 - m\,b^2)\bigr) \;\sim\; (1, 0, 1).
    \end{aligned}
    $$

    Для элемента $\zeta_8 = (0, 1, 0, 1, 2)$ в $\mathbb{Q}(i, \sqrt{2})$ при $m = 2$ прямое перемножение по закону $((a_1 + b_1\sqrt{2}) + i(c_1 + d_1\sqrt{2}))((a_2 + b_2\sqrt{2}) + i(c_2 + d_2\sqrt{2}))$ даёт $\zeta_8^2 = ((0 + 2) - (0 + 2),\, 0,\, 0 + 0,\, 2 + 2\cdot 0,\, 4)$ — с учётом $(b_1 d_2 + d_1 b_2)(\sqrt{2})^2 = 2(1\cdot 1 + 1\cdot 1) = 4$ в мнимой части получаем $\zeta_8^2 = (0, 0, 4, 0, 4) \sim i$, откуда последовательным возведением в квадрат следуют [(32)](#eq:zeta8-pow4)–[(32)](#eq:zeta8-norm).

    Пункт (iv). Прибавляя и вычитая слагаемое $f(x+1)g(x)$ в определении разности произведения, получаем правило Лейбница [(33)](#eq:deriv-leibniz):

    $$
    \begin{aligned}
     D(f\cdot g)(x) &= f(x+1)g(x+1) - f(x)g(x) \\
     &= f(x+1)\bigl(g(x+1) - g(x)\bigr) + \bigl(f(x+1) - f(x)\bigr)g(x) \\
     &= f(x+1)\,Dg(x) + Df(x)\,g(x).
    \end{aligned}
    $$

    Раскрывая правую часть [(33)](#eq:deriv-quotient-wronskian), находим:

    $$
    \begin{aligned}
     g(x)\,Df(x) - f(x)\,Dg(x) &= g(x)\bigl(f(x+1) - f(x)\bigr) - f(x)\bigl(g(x+1) - g(x)\bigr) \\
     &= f(x+1)g(x) - f(x)g(x+1) \;=\; -\mathcal{W}(f, g)(x).
    \end{aligned}
    $$

    При вычитании $\mathcal{S}(D_w)$ из $\mathcal{S}(D_w')$ в [(34)](#eq:cascade-action-def) краевые слагаемые $Q_2 Q_w D_1$ и $P_1 P_w D_2$ взаимно уничтожаются, оставляя

    $$
    \delta\mathcal{S} \;=\; Q_2 P_1 (D_w' - D_w) \;=\; P_1\,(D_w' - D_w)\,Q_2,
    $$

    что доказывает [(35)](#eq:variational-euler-lagrange).

    Пункт (v). Закон композиции [(37)](#eq:field-deriv-composition) доказывается индукцией по $m \in \mathbb{N}$: при $m = 0$ обе части равны $D^n f$, а шаг индукции $m \to m + 1$ следует из [(36)](#eq:field-deriv-n-def). Для квадратичного многочлена $f_2(x) = c_2 x^2 + c_1 x + c_0$ прямым вычислением находим:

    $$
    \begin{aligned}
     (Df_2)(x) &= 2c_2 x + c_2 + c_1, \\
     (D^2 f_2)(x) &= 2c_2 \;=\; \mathrm{const}, \\
     (D^3 f_2)(x) &= 2c_2 - 2c_2 \;=\; 0,
    \end{aligned}
    $$

    откуда по [(37)](#eq:field-deriv-composition) $(D^{k+3} f_2)(x) = D^k(D^3 f_2)(x) = 0$ при всех $k \in \mathbb{N}$. Аналогично для кубического многочлена $f_3(x)$ имеем $(D^3 f_3)(x) = 6c_3 = \mathrm{const}$ и $(D^{k+4} f_3)(x) = 0$, а подстановка выражений для $Df_3(x)$, $D^2 f_3(x)$ и $D^3 f_3(x)$ в правую часть [(38)](#eq:taylor-newton-cubic) даёт тождественно $6 f_3(x+h)$. Наконец, индукцией по $n \in \mathbb{N}$ проверим тождество сдвига знаменателя [(40)](#eq:quotient-denom-shift): при $n = 0$ обе части равны $g(x+1)g(x) = G_1(x)$, а при переходе $n \to n + 1$ имеем

    $$
    \begin{aligned}
     G_{n+1}(x+1)\,g(x) &= \bigl(g(x+n+2)\,G_n(x+1)\bigr)\,g(x) \\
     &= g(x+n+2)\,\bigl(G_n(x+1)\,g(x)\bigr) \\
     &= g(x+n+2)\,G_{n+1}(x) \;=\; G_{n+2}(x).
    \end{aligned}
    $$

    Умножая числитель прямой разности дробей $N_n(x+1)/G_n(x+1) - N_n(x)/G_n(x)$ на $g(x)$ и подставляя $G_n(x+1)g(x) = g(x+n+1)G_n(x)$, выносим общий множитель $G_n(x)$:

    $$
    \begin{aligned}
     \bigl(N_n(x+1)\,G_n(x) - N_n(x)\,G_n(x+1)\bigr)\,g(x)
     &= N_n(x+1)\,g(x)\,G_n(x) - N_n(x)\,\bigl(G_n(x+1)\,g(x)\bigr) \\
     &= \bigl(N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1)\bigr)\,G_n(x) \\
     &= N_{n+1}(x)\,G_n(x),
    \end{aligned}
    $$

    что доказывает [(40)](#eq:quotient-deriv-step-cancel), а при $g(t) \ge 1$ индукция по $n \in \mathbb{N}$ даёт [(39)](#eq:c-infinity-denom-pos). ◻

## Замкнутое вычисление дискретных кольцевых сумм (интегралов) типа Френеля, Якоби, Дирихле, Парсеваля и Бесселя {#sec:integrals-archimedes}

В континуальной дифференциальной дифференциальном расширении Лиувилля несобственные интегралы дифракции Френеля, эллиптические интегралы, интегральный синус Дирихле и интегралы Бесселя не выражаются в элементарных функциях. На конечном фазовом кольце $\mathbb{Z}_{N_{\mathrm{ring}}(d)}$ их дискретные кольцевые аналоги (конечные суммы Римана по полному периоду или квадранту кольца) вычисляются в замкнутом целочисленном виде с помощью двух операторов:

1.  Двухтактовая симплектическая разностная рекуррентность Верле

    <a id="eq:verlet-recurrence"></a>

    $$
    \varphi(t+1) - 2\varphi(t) + \varphi(t-1) \;=\; \Phi_{\mathrm{accel}} \tag{41}
    $$

    имеет точное квадратично-фазовое решение

    <a id="eq:verlet-parabola"></a>

    $$
    \varphi(t) \;=\; \varphi_0 + \omega_0 t + \Phi_{\mathrm{accel}}\,\frac{t(t-1)}{2}, \tag{42}
    $$

    которое порождает элементарный круговой базис Лиувилля при нулевом ускорении ($\Phi_{\mathrm{accel}} = 0$) и квадратично-фазовый базис типа Френеля и Эйри при постоянном ненулевом ускорении ($\Phi_{\mathrm{accel}} \ne 0$).

2.  На двух сцепленных кольцах при лемнискатическом модуле Гаусса $k^2 = 1/|e|_2^2 = 1/2$ ($k = \sqrt{2}/2 \in \mathbb{Q}(\sqrt{2})$) дискретная триада типа Якоби определяется равенствами:

    <a id="eq:jacobi-sn"></a><a id="eq:jacobi-cn"></a><a id="eq:jacobi-dn"></a>

    $$
    \begin{aligned}
     \mathrm{sn}_Q(\varphi) &:= \mathcal{S}_Q(\varphi), \\
     \mathrm{cn}_Q(\varphi) &:= \mathcal{C}_Q(\varphi), \\
     2\,\mathrm{dn}_Q(\varphi) &:= 2Q - |\mathcal{S}_Q(\varphi)|. \end{aligned} \tag{43}
    $$

Определим пять канонических дискретных кольцевых сумм (кольцевых аналогов классических интегралов Френеля, Якоби, Дирихле, Парсеваля и Бесселя):

<a id="eq:def-fresnel-c"></a><a id="eq:def-fresnel-s"></a><a id="eq:def-elliptic"></a><a id="eq:def-dirichlet"></a><a id="eq:def-parseval"></a><a id="eq:def-bessel"></a>

$$
\begin{aligned}
 \mathcal{C}_{\mathrm{Fresnel}}(d) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d(\varphi^2), \\
 \mathcal{S}_{\mathrm{Fresnel}}(d) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{S}_d(\varphi^2), \\
 \mathcal{I}_{\mathrm{ell}}(d; a, b) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\bigl(a\,|\mathcal{C}_d(\varphi)| + b\,|\mathcal{S}_d(\varphi)|\bigr), \\
 \mathrm{Si}_d(\Phi) &:= \sum_{\varphi=1}^{\Phi}\mathrm{tdiv}\bigl(\mathcal{S}_d(\varphi),\, \varphi\bigr), \\
 \mathcal{I}_{\mathrm{Parseval}}(d) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d(\varphi)^2 \;=\; \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{S}_d(\varphi)^2, \\
 \mathcal{J}_{0,d}(k) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d\bigl(k\,\mathcal{S}_d(\varphi)\bigr), \end{aligned} \tag{44}
$$

где $\mathrm{tdiv}(a, b)$ обозначает целочисленное деление с усечением к нулю.

<a id="thm:main-2"></a>
!!! note "Теорема 5 (Инварианты дискретной лемнискатической триады типа Якоби и параметрические)"

    Для всех $Q, m, k_{\mathrm{turns}}, a, b \in \mathbb{Z}$ и любого горизонта суммирования $L \in \mathbb{N}$ дискретная триада типа Якоби [(43)](#eq:jacobi-sn)–[(43)](#eq:jacobi-dn) на $\mathbb{Z}_{4Q}$ удовлетворяет поточечным законам сохранения:

    <a id="eq:jacobi-inv-1"></a><a id="eq:jacobi-inv-2"></a>

    $$
    \begin{aligned}
     |\mathrm{sn}_Q(\varphi)| + |\mathrm{cn}_Q(\varphi)| &= m + (Q - m) \;\equiv\; Q, \\
     2\,\mathrm{dn}_Q(\varphi) + |\mathrm{sn}_Q(\varphi)| &= (2Q - m) + m \;\equiv\; 2Q, \end{aligned} \tag{45}
    $$

    интегральным тождествам на произвольном интервале длины $L \in \mathbb{N}$:

    <a id="eq:jacobi-int-1"></a><a id="eq:jacobi-int-2"></a>

    $$
    \begin{aligned}
     \sum_{\varphi=0}^{L-1}\bigl(|\mathrm{sn}_Q(\varphi)| + |\mathrm{cn}_Q(\varphi)|\bigr) &= L\,Q, \\
     \sum_{\varphi=0}^{L-1}\bigl(2\,\mathrm{dn}_Q(\varphi) + |\mathrm{sn}_Q(\varphi)|\bigr) &= 2\,L\,Q, \end{aligned} \tag{46}
    $$

    и замкнутым формулам при $d = 3$ ($Q_\square(3) = 128$):

    <a id="eq:parametric-elliptic-full"></a><a id="eq:parametric-elliptic-quad"></a>

    $$
    \begin{aligned}
     k_{\mathrm{turns}}\,\mathcal{I}_{\mathrm{ell}}(3;\, a, b) &= 32\,768\,k_{\mathrm{turns}}(a + b), \\
     \sum_{\varphi=0}^{127}\bigl(a\,\mathcal{C}_3(\varphi) + b\,\mathcal{S}_3(\varphi)\bigr) &= 8256\,a + 8128\,b. \end{aligned} \tag{47}
    $$

???+ success "Доказательство"

    Равенства [(45)](#eq:jacobi-inv-1) и [(45)](#eq:jacobi-inv-2) получаются прямой подстановкой локальных проекций $|\mathrm{sn}_Q| = m$, $|\mathrm{cn}_Q| = Q - m$ и $2\,\mathrm{dn}_Q = 2Q - m$. Поскольку правые части [(45)](#eq:jacobi-inv-1) и [(45)](#eq:jacobi-inv-2) постоянны по фазе, вынесение константы за знак суммы по Теореме [Теорема 1](#thm:main-1)(iv) [(17)](#eq:constant-extraction) даёт [(46)](#eq:jacobi-int-1) и [(46)](#eq:jacobi-int-2). На полном кольце $N_{\mathrm{ring}}(3) = 512$ каждая из норм $|\mathcal{C}_3|$ и $|\mathcal{S}_3|$ равна сумме двух положительных полуволн [(21)](#eq:half-wave-area):

    $$
    \sum_{\varphi=0}^{511} |\mathcal{C}_3(\varphi)| \;=\; \sum_{\varphi=0}^{511} |\mathcal{S}_3(\varphi)| \;=\; 2\,Q_\square(3)^2 \;=\; 2\times 128^2 \;=\; 32\,768,
    $$

    что по линейности даёт [(47)](#eq:parametric-elliptic-full). На первом квадранте $\varphi \in [0, 127]$ имеем $\mathcal{C}_3(m) = 128 - m$ и $\mathcal{S}_3(m) = m$, откуда по формуле арифметической прогрессии:

    $$
    \begin{aligned}
     \sum_{m=0}^{127} \mathcal{C}_3(m) &= \sum_{m=0}^{127} (128 - m) \;=\; \frac{128\cdot 129}{2} \;=\; 8256, \\
     \sum_{m=0}^{127} \mathcal{S}_3(m) &= \sum_{m=0}^{127} m \;=\; \frac{127\cdot 128}{2} \;=\; 8128,
    \end{aligned}
    $$

    что доказывает [(47)](#eq:parametric-elliptic-quad). ◻

<a id="thm:main-2b"></a>
!!! note "Теорема 6 (Замкнутые дискретные кольцевые суммы типа Френеля, Дирихле, Парсеваля и Бесселя)"

    При $d = 3$ для любых $c_{\mathrm{sq}}, k_{\mathrm{turns}} \in \mathbb{Z}$ дискретные кольцевые суммы [(44)](#eq:def-fresnel-c)–[(44)](#eq:def-bessel) принимают следующие точные значения:

    1.  **Кольцевые суммы с квадратичной фазой типа Френеля:**

        <a id="eq:fresnel-closed"></a>

        $$
        \sum_{\varphi=0}^{511} c_{\mathrm{sq}}\,\mathcal{C}_3(\varphi^2) \;=\; \sum_{\varphi=0}^{511} c_{\mathrm{sq}}\,\mathcal{S}_3(\varphi^2) \;=\; 2048\,c_{\mathrm{sq}}, \tag{48}
        $$

        где вся ненулевая сумма сосредоточена на 32 точках биссектрисы стационарной фазы $\psi = K_P(3) = 64$.

    2.  **Ортогональность гармоник, дискретная сумма типа Дирихле и разложение Парсеваля для произвольного $Q$ (`thm2`, `thm39`):** проекции косинуса и синуса строго ортогональны на полном периоде кольца, сумма Дирихле постоянна на втором квадранте, а сумма энергии Парсеваля для любого четверть-периода $Q \in \mathbb{Z}$ раскладывается на главный континуальный член $8Q^3$ и точную дискретную поправку Эйлера–Маклорена $4Q$:

        <a id="eq:ortho-cs-zero"></a><a id="eq:dirichlet-closed"></a><a id="eq:parseval-general-q"></a><a id="eq:parseval-closed"></a>

        $$
        \begin{aligned}
         \sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\,\mathcal{S}_3(\varphi) &= 0, \\
         \mathrm{Si}_3(128) &= \mathrm{Si}_3(256) \;=\; 128, \\
         6\,\mathcal{I}_{\mathrm{Parseval}}(Q) &= 4Q\,(2Q^2 + 1) \;=\; 8Q^3 + 4Q, \\
         6\,k_{\mathrm{turns}}\,\mathcal{I}_{\mathrm{Parseval}}(3) &= k_{\mathrm{turns}}\,N_{\mathrm{ring}}(3)\bigl(2\,Q_\square(3)^2 + 1\bigr) \;=\; 16\,777\,728\,k_{\mathrm{turns}}, \end{aligned} \tag{49}
        $$

        откуда при $Q = Q_\square(3) = 128$ получаем $\mathcal{I}_{\mathrm{Parseval}}(3) = 2\,796\,288$.

    3.  **Дискретная кольцевая сумма типа Бесселя и её точный корень:**

        <a id="eq:bessel-k0"></a><a id="eq:bessel-k1"></a><a id="eq:bessel-k4"></a>

        $$
        \begin{aligned}
         \mathcal{J}_{0,3}(0) &= 65\,536, \\
         \mathcal{J}_{0,3}(1) &= 32\,768, \\
         \mathcal{J}_{0,3}\bigl(d_{\mathrm{in}}(\square)\bigr) &= \mathcal{J}_{0,3}(4) \;=\; 0. \end{aligned} \tag{50}
        $$

???+ success "Доказательство"

    Докажем пункты (i)–(iii) последовательно.

    Пункт (i). Разобьём 512 вычетов $\varphi \in \{0, 1, \dots, 511\}$ по степени делимости на 2:

    -   Для нечётных $\varphi = 2k + 1$ (256 точек) и чётных $\varphi \equiv 2, 4, 6 \pmod 8$ (192 точки) сдвиг аргумента на +128 или +64 смещает квадратичную фазу $\varphi^2 \pmod{512}$ ровно на полупериод +256. По тождеству Эйлера [(15)](#eq:rotator-euler-identity) эти 448 слагаемых попарно сокращаются в нуль:

        $$
        \mathcal{E}_3(\psi + 256) + \mathcal{E}_3(\psi) \;=\; (0,\, 0).
        $$

    -   Для $\varphi \equiv 0 \pmod{16}$ (32 точки вида $\varphi = 16k$) квадрат делится на 256, причём 16 точек с чётным $k$ дают $\varphi^2 \equiv 0 \pmod{512}$ ($\mathcal{C}_3(0) = +128$), а 16 точек с нечётным $k$ дают $\varphi^2 \equiv 256 \pmod{512}$ ($\mathcal{C}_3(256) = -128$), так что их сумма также равна нулю.

    -   Для оставшихся 32 точек $\varphi \equiv 8 \pmod{16}$, имеющих вид $\varphi = 8(2k + 1)$ при $k \in \{0, \dots, 31\}$, квадрат равен

        $$
        \varphi^2 \;=\; 64\,(2k + 1)^2 \;=\; 64\,\bigl(8\,\tfrac{k(k+1)}{2} + 1\bigr) \;\equiv\; 64 \pmod{512}.
        $$

        Все эти 32 точки попадают в неподвижную биссектрису стационарной фазы $\psi = K_P(3) = 64$, где $\mathcal{C}_3(64) = \mathcal{S}_3(64) = 64$, что даёт

        $$
        \mathcal{C}_{\mathrm{Fresnel}}(3) \;=\; \mathcal{S}_{\mathrm{Fresnel}}(3) \;=\; 32 \times 64 \;=\; 2048.
        $$

    Умножение на константу $c_{\mathrm{sq}}$ по [(17)](#eq:linear-factor-extraction) даёт [(48)](#eq:fresnel-closed).

    Пункт (ii). Поскольку $\mathcal{C}_Q(-\varphi) = \mathcal{C}_Q(\varphi)$ чётен, а $\mathcal{S}_Q(-\varphi) = -\mathcal{S}_Q(\varphi)$ нечётен (а на полюсах $\varphi = 0$ и $\varphi = 2Q$ произведение $\mathcal{C}_Q\mathcal{S}_Q$ равно нулю), попарное сложение точек $\varphi$ и $4Q - \varphi$ даёт [(49)](#eq:ortho-cs-zero). На первом квадранте $1 \le \varphi \le 128$ выполняется $\mathcal{S}_3(\varphi) = \varphi$, поэтому $\mathrm{tdiv}(\mathcal{S}_3(\varphi), \varphi) = \mathrm{tdiv}(\varphi, \varphi) = 1$ и

    $$
    \mathrm{Si}_3(128) \;=\; \sum_{\varphi=1}^{128} 1 \;=\; 128.
    $$

    На втором квадранте $129 \le \varphi \le 256$ имеем $0 \le \mathcal{S}_3(\varphi) = 256 - \varphi < \varphi$, поэтому целочисленное частное с усечением к нулю равно $\mathrm{tdiv}(256 - \varphi, \varphi) = 0$, откуда $\mathrm{Si}_3(256) = \mathrm{Si}_3(128) = 128$, что доказывает [(49)](#eq:dirichlet-closed).

    Для суммы Парсеваля [(44)](#eq:def-parseval) при произвольном четверть-периоде $Q \ge 1$ сумма квадратов по четырём квадрантам длины $Q$ состоит из двух пиков $\pm Q$ и четырёх сумм квадратов от 1 до $Q - 1$:

    $$
    \mathcal{I}_{\mathrm{Parseval}}(Q) \;=\; 2\,Q^2 + 4\sum_{m=1}^{Q-1} m^2 \;=\; 2\,Q^2 + \frac{4(Q - 1)Q(2Q - 1)}{6} \;=\; \frac{4Q(2Q^2 + 1)}{6},
    $$

    откуда $6\,\mathcal{I}_{\mathrm{Parseval}}(Q) = 4Q(2Q^2 + 1) = 8Q^3 + 4Q$, что доказывает [(49)](#eq:parseval-general-q) (где $8Q^3 / (6\cdot 4Q\cdot Q^2) = 1/3$ есть континуальный интеграл $\int_0^1 (1-2t)^2\,\mathrm{d}t$, а $4Q$ — точный дискретный остаток трапеций). Подстановка $Q = 128$ ($4Q = 512$, $2Q^2 + 1 = 32\,769$) даёт [(49)](#eq:parseval-closed).

    Пункт (iii). При $k = 0$ имеем $\mathcal{C}_3(0) = 128$ во всех 512 точках, откуда $\mathcal{J}_{0,3}(0) = 512 \times 128 = 65\,536$. При $k = 1$, поскольку $|\mathcal{S}_3(\varphi)| \le 128$, имеем $\mathcal{C}_3(\mathcal{S}_3(\varphi)) = 128 - |\mathcal{S}_3(\varphi)| = |\mathcal{C}_3(\varphi)|$, сумма которого по кольцу равна $2\,Q^2 = 32\,768$. При $k = 4$, когда $\varphi$ пробегает каждый квадрант длины 128, величина $4\,\mathcal{S}_3(\varphi)$ с постоянным шагом $\pm 4$ пробегает полный период 512, на котором сумма $\mathcal{C}_3$ равна нулю по [(21)](#eq:full-turn-zero). Это доказывает [(50)](#eq:bessel-k0)–[(50)](#eq:bessel-k4). ◻

## Многомерная кубатура Римана на оболочках $O_2(d)$ при произвольном $d$ и рациональные вилки для $\pi$ {#sec:continuum-emergence}

<a id="rem:q-sqrt2-cuboctahedron-closure"></a>
!!! tip "Замечание 2 (Замкнутость связки $\mathbb{Q}(\sqrt{d-1}) \leftrightarrow O_{d-1}(d)$ при произвольной размерности $d \ge 2$ и проекция на единичную сферу $S^{d-1}$)"

    В произвольной размерности $d \ge 2$ каждая вершина $e = (e_1, \dots, e_d) \in O_{d-1}(d) \subset \{-1, 0, +1\}^d$ удовлетворяет равенству $\sum_{i=1}^d e_i^2 = d - 1 =: m$ и лежит на евклидовой сфере радиуса $|e|_2 = \sqrt{d - 1} = \sqrt{m}$ (при $d = 3$, $m = 2$ оболочка $O_2(3)$ есть 12-вершинный кубооктаэдр радиуса $\sqrt{2}$). В однородной проективной арифметике поля $\mathbb{Q}(\sqrt{m})$ из Теоремы [Теорема 4](#thm:main-34-field)(iii) (`thm39`) радиальная проекция вершины $e \in O_{d-1}(d)$ на единичную сферу $S^{d-1}$ записывается без выхода в $\mathbb{R}$ целочисленными тройками $(a, b, D) \in \mathbb{Z}^3$, представляющими $(a + b\sqrt{m})/D$:

    <a id="eq:unit-sphere-sqrt2-triple"></a>

    $$
    \hat{e}_i \;=\; \frac{e_i}{\sqrt{m}} \;=\; \frac{0 + e_i\sqrt{m}}{m} \;\longleftrightarrow\; (0,\, e_i,\, m) \;\in\; \mathbb{Z}^3
     \qquad (i = 1, \dots, d). \tag{51}
    $$

    Возведение каждой компоненты в квадрат по правилу умножения [(28)](#eq:sqrt2-field-mul) в поле $\mathbb{Q}(\sqrt{m})$ даёт

    <a id="eq:unit-sphere-sqrt2-square"></a>

    $$
    (0,\, e_i,\, m) \otimes_{\sqrt{m}} (0,\, e_i,\, m) \;=\; \bigl(0\cdot 0 + m\,e_i^2,\; 0\cdot e_i + e_i\cdot 0,\; m\cdot m\bigr) \;=\; \bigl(m\,e_i^2,\; 0,\; m^2\bigr), \tag{52}
    $$

    откуда сумма квадратов всех $d$ направляющих косинусов при общем знаменателе $D = m^2$ тождественно равна проективной единице на $S^{d-1}$ при любой размерности $d \ge 2$:

    <a id="eq:unit-sphere-sqrt2-norm1"></a>

    $$
    \biggl(m\sum_{i=1}^{d} e_i^2,\; 0,\; m^2\biggr) \;=\; (m^2,\; 0,\; m^2) \;\sim\; (1,\; 0,\; 1). \tag{53}
    $$

    Аналогично на 2-координатной оболочке $O_2(d) = \{e \in \{-1, 0, +1\}^d \mid \sum_{i=1}^d e_i^2 = 2\}$ из $|V_{O_2}(d)| = 2d(d-1)$ вершин сечение вдоль любой оси $e_1 \in \{-1, 0, +1\}$ при произвольном $d \ge 2$ образует три пояса размеров

    <a id="eq:belt-sizes-general-d"></a>

    $$
    \bigl(|Z_{-1}(d)|,\; |Z_0(d)|,\; |Z_{+1}(d)|\bigr) \;=\; \bigl(2(d-1),\; 2(d-1)(d-2),\; 2(d-1)\bigr), \tag{54}
    $$

    сумма которых равна $2d(d-1) = |V_{O_2}(d)|$, а при добавлении к началу координат $\mathbf{0} \in \mathbb{Z}^d$ центрального веса $w_0(d) = 2(d-1)(6-d)$ послойные веса вдоль любой оси собираются в точные параболические веса Симпсона при любой размерности $d \ge 2$ (`thm39`):

    <a id="eq:simpson-weights-general-d"></a>

    $$
    \bigl(2(d-1),\; 2(d-1)(d-2) + 2(d-1)(6-d),\; 2(d-1)\bigr) \;=\; \bigl(2(d-1),\; 8(d-1),\; 2(d-1)\bigr) \;=\; 2(d-1)\times(1,\, 4,\, 1) \tag{55}
    $$

    суммарного веса $12(d-1)$. При $d = 3$ пояса [(54)](#eq:belt-sizes-general-d) становятся равновеликими $(4, 4, 4)$, а центральный вес $w_0(3) = 12$ совпадает с числом вершин $|V_{O_2}(3)| = 12$.

Для любой трёхмерной функции $F\colon \mathbb{Z}^3 \to \mathbb{Z}$ определим 13-точечный кубатурный оператор «центр плюс оболочка» на кубооктаэдре $O_2(d)$, приписывающий началу координат $(0, 0, 0)$ вес $|V_{O_2}(d)| = 12$ наравне с суммой по 12 вершинам оболочки $O_2(d)$:

<a id="eq:cuboct-3d-integrator"></a>

$$
\mathcal{I}_{O_2(d)}(F) \;:=\; |V_{O_2}(d)|\cdot F(0, 0, 0) \;+\; \sum_{e \in O_2(d)} F(e_x, e_y, e_z). \tag{56}
$$

<a id="thm:main-3"></a>
!!! note "Теорема 7 (Равновеликое разбиение на пояса и функциональная 3D-кубатура на кубооктаэдре)"

    При $d = 3$ для любых функций $F, G\colon \mathbb{Z}^3 \to \mathbb{Z}$ произвольной степени и любых коэффициентов $c_0, c_x, c_y, c_z, c_{xy}, c_{xz}, c_{yz} \in \mathbb{Z}$ выполняются следующие утверждения:

    1.  **Равновеликое разбиение на пояса и веса Симпсона:** проекция 12 вершин кубооктаэдра $O_2(3)$ на любую координатную ось $e_x \in \{-1, 0, +1\}$ разбивает оболочку на три равновеликих пояса по 4 вершины

        <a id="eq:equizonal-444"></a>

        $$
        \bigl(|Z_{-1}|,\, |Z_0|,\, |Z_{+1}|\bigr) \;=\; (4,\, 4,\, 4), \tag{57}
        $$

        которые в сумме с центральным узлом веса 12 в операторе [(56)](#eq:cuboct-3d-integrator) образуют одномерные параболические веса Симпсона суммарного веса 24:

        <a id="eq:simpson-weights-4-16-4"></a>

        $$
        (4,\, 4 + 12,\, 4) \;=\; (4,\, 16,\, 4) \;=\; 4\times(1,\, 4,\, 1). \tag{58}
        $$

    2.  **Аддитивность и аннигиляция нечётных функций произвольного порядка:** функционал $\mathcal{I}_{O_2(3)}$ линеен и тождественно обнуляет любую центрально-нечётную и любую отражательно-нечётную функцию:

        <a id="eq:functional-additivity"></a><a id="eq:functional-central-odd"></a><a id="eq:functional-axis-odd"></a>

        $$
        \begin{aligned}
         \mathcal{I}_{O_2(3)}(F + G) &= \mathcal{I}_{O_2(3)}(F) + \mathcal{I}_{O_2(3)}(G), \\
         \mathcal{I}_{O_2(3)}\bigl(F(\mathbf{e}) - F(-\mathbf{e})\bigr) &= 0, \\
         \mathcal{I}_{O_2(3)}\bigl(F(e_x, e_y, e_z) - F(-e_x, e_y, e_z)\bigr) &= 0. \end{aligned} \tag{59}
        $$

    3.  **Точная трёхмерная кубатура Римана и законы изотропии 2-го и 4-го моментов:** на любой чётной квадратичной и биквадратной форме (с учётом $e_i^4 = e_i^2$ на $O_2(3)$) оператор [(56)](#eq:cuboct-3d-integrator) равен

        <a id="eq:unified-even-cubature"></a>

        $$
        \mathcal{I}_{O_2(3)}\!\bigl(c_0 + c_x e_x^2 + c_y e_y^2 + c_z e_z^2 + c_{xy} e_x^2 e_y^2 + c_{xz} e_x^2 e_z^2 + c_{yz} e_y^2 e_z^2\bigr)
         \;=\; 24\,c_0 + 8(c_x + c_y + c_z) + 4(c_{xy} + c_{xz} + c_{yz}), \tag{60}
        $$

        воспроизводя точный трёхмерный континуальный интеграл Римана для любого кубического многочлена $P(x, y, z)$:

        <a id="eq:riemann-3d-exact"></a>

        $$
        \mathcal{I}_{O_2(3)}(P) \;=\; 3\iiint_{[-1,1]^3} P(x, y, z)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z \;=\; 24\,c_0 + 8(c_x + c_y + c_z), \tag{61}
        $$

        а также сферическую изотропию второго момента и закон четвёртого момента для любого волнового вектора $\mathbf{k} = (k_1, k_2, k_3) \in \mathbb{Z}^3$:

        <a id="eq:cuboct-isotropy-2"></a><a id="eq:cuboct-isotropy-4"></a>

        $$
        \begin{aligned}
         \sum_{e \in O_2(3)} (\mathbf{k}\cdot e)^2 &= 8\,|\mathbf{k}|^2, \\
         \sum_{e \in O_2(3)} (\mathbf{k}\cdot e)^4 &= 8\sum_{i=1}^3 k_i^4 + 24\sum_{1\le i<j\le 3} k_i^2 k_j^2 \;=\; 12\,|\mathbf{k}|^4 - 4\sum_{i=1}^3 k_i^4. \end{aligned} \tag{62}
        $$

???+ success "Доказательство"

    Докажем пункты (i)–(iii) последовательно.

    Пункт (i). Двенадцать вершин оболочки $O_2(3) = \{e \in \{-1, 0, +1\}^3 \mid e_x^2 + e_y^2 + e_z^2 = 2\}$ разбиваются по значению координаты $e_x \in \{-1, 0, +1\}$ на три непересекающихся слоя:

    $$
    \begin{aligned}
     Z_{-1} &= \bigl\{(-1, -1, 0),\; (-1, +1, 0),\; (-1, 0, -1),\; (-1, 0, +1)\bigr\}, \\
     Z_{0} &= \bigl\{(0, -1, -1),\; (0, -1, +1),\; (0, +1, -1),\; (0, +1, +1)\bigr\}, \\
     Z_{+1} &= \bigl\{(+1, -1, 0),\; (+1, +1, 0),\; (+1, 0, -1),\; (+1, 0, +1)\bigr\}.
    \end{aligned}
    $$

    Каждый слой содержит ровно 4 вершины, что даёт [(57)](#eq:equizonal-444). Прибавление веса начала координат $|V_{O_2}(3)| = 12$ к экваториальному слою $e_x = 0$ даёт послойные веса $(4, 16, 4) = 4\times(1, 4, 1)$, доказывая [(58)](#eq:simpson-weights-4-16-4).

    Пункт (ii). Линейность [(59)](#eq:functional-additivity) следует из почленного сложения конечных сумм в [(56)](#eq:cuboct-3d-integrator). Поскольку инверсия $\mathbf{e} \mapsto -\mathbf{e}$ и отражение $e_x \mapsto -e_x$ являются биекциями множества $O_2(3)$ на себя и оставляют начало координат $(0, 0, 0)$ неподвижным, суммы разностей $F(\mathbf{e}) - F(-\mathbf{e})$ и $F(e_x, e_y, e_z) - F(-e_x, e_y, e_z)$ попарно сокращаются, давая [(59)](#eq:functional-central-odd) и [(59)](#eq:functional-axis-odd).

    Пункт (iii). Вычислим действие оператора $\mathcal{I}_{O_2(3)}$ на базисных чётных мономах:

    -   На константе 1:

        $$
        \mathcal{I}_{O_2(3)}(1) \;=\; 12\cdot 1 + 12\cdot 1 \;=\; 24.
        $$

    -   На квадрате координаты $e_i^2 \in \{0, 1\}$ ($i \in \{x, y, z\}$), который равен 0 в центре и в 4 вершинах экваториального пояса $e_i = 0$ и равен 1 в 8 вершинах поясов $e_i = \pm 1$:

        $$
        \mathcal{I}_{O_2(3)}(e_i^2) \;=\; 12\cdot 0 + 8\cdot 1 \;=\; 8.
        $$

    -   На попарном произведении $e_i^2 e_j^2$ ($i \ne j$), которое равно 1 ровно на 4 вершинах, лежащих в координатной плоскости $(i, j)$:

        $$
        \mathcal{I}_{O_2(3)}(e_i^2 e_j^2) \;=\; 12\cdot 0 + 4\cdot 1 \;=\; 4.
        $$

    По линейности [(59)](#eq:functional-additivity) это даёт формулу [(60)](#eq:unified-even-cubature). Сравнивая её с континуальными интегралами Римана по кубу $[-1, 1]^3$ объёма 8:

    $$
    \begin{aligned}
     3\iiint_{[-1,1]^3} 1\,\mathrm{d}V &= 3 \times 8 \;=\; 24, \\
     3\iiint_{[-1,1]^3} x^2\,\mathrm{d}V &= 3 \times \biggl(4\int_{-1}^{1} x^2\,\mathrm{d}x\biggr) \;=\; 3 \times \frac{8}{3} \;=\; 8,
    \end{aligned}
    $$

    и учитывая, что все нечётные мономы интегрируются в нуль по [(59)](#eq:functional-central-odd)–[(59)](#eq:functional-axis-odd), получаем [(61)](#eq:riemann-3d-exact). Наконец, раскрывая $(\mathbf{k}\cdot e)^2 = \sum_i k_i^2 e_i^2 + 2\sum_{i<j} k_i k_j e_i e_j$ и $(\mathbf{k}\cdot e)^4$ и подставляя в [(60)](#eq:unified-even-cubature) при $c_0 = 0$, получаем [(62)](#eq:cuboct-isotropy-2) и [(62)](#eq:cuboct-isotropy-4). ◻

<a id="thm:main-3b"></a>
!!! note "Теорема 8 (Рациональные вилки $\pi(n)$)"

    Для всех $Q, p, q, X, Y, x, y \in \mathbb{Z}$ выполняются следующие соотношения:

    1.  **Оценка радиуса Вейерштрасса и рациональные вилки $\pi(n)$ через куб вронскиана:** на $L^1$-алмазе $|C| + |S| = Q$ радиус Вейерштрасса ограничен снизу неравенством

        <a id="eq:parallelogram-radius-bound"></a>

        $$
        2\,R_Q(\varphi) \;=\; Q^2 + \bigl(|\mathcal{C}_Q(\varphi)| - |\mathcal{S}_Q(\varphi)|\bigr)^2 \;\ge\; Q^2, \tag{63}
        $$

        а на $n$-угольнике Вейерштрасса с шагом $s = N_{\mathrm{ring}}(3)/n$ разность описанной и вписанной рациональных оценок числа $\pi$ выражается через сумму кубов шагового вронскиана:

        <a id="eq:pi-wronskian-cube-gap"></a>

        $$
        \pi_{\mathrm{out}}(n) - \pi_{\mathrm{in}}(n) \;=\; \sum_{j=0}^{n/2-1}\frac{W_s(js)^3}{I_s(js)\,R_3(js)\,R_3((j+1)s)} \;>\; 0, \tag{64}
        $$

        причём вилки строго монотонно сжимаются с ростом $n$:

        <a id="eq:pi-nested-chain"></a>

        $$
        \pi_{\mathrm{in}}(8) = 2 \;<\; \pi_{\mathrm{in}}(16) = \frac{14}{5} \;<\; \pi_{\mathrm{in}}(32) = \frac{6486}{2125} \;<\; \pi_{\mathrm{out}}(32) = \frac{2209}{693} \;<\; \pi_{\mathrm{out}}(16) = \frac{10}{3} \;<\; \pi_{\mathrm{out}}(8) = 4, \tag{65}
        $$

        а комбинация Гюйгенса и Снеллиуса при $n = 16$ равна

        <a id="eq:huygens-snellius-16"></a>

        $$
        \pi_3(16) \;:=\; \frac{1}{3}\bigl(\pi_{\mathrm{in}}(16) + 2\,\pi_{\mathrm{out}}(16)\bigr) \;=\; \frac{142}{45}. \tag{66}
        $$

    2.  **Закон дефекта рационального синуса параболы Верле и масштабирование нормы 3D-поворотов Эйлера:** для параболы Верле $P(p, q) = 2pq - p^2$ числитель $\mathrm{Num}(p, q) = 4\,P(p, q)$ и знаменатель $\mathrm{Denom}(p, q) = 5q^2 - P(p, q)$ рационального синуса удовлетворяют тождеству

        <a id="eq:verlet-sine-defect"></a>

        $$
        \mathrm{Denom}(p, q) - \mathrm{Num}(p, q) \;=\; \bigl(5q^2 - (2pq - p^2)\bigr) - 4(2pq - p^2) \;=\; 5(q - p)^2 \;\ge\; 0, \tag{67}
        $$

        а каждый плоский поворот Вейерштрасса в трёх координатных плоскостях масштабирует квадрат евклидовой нормы по закону

        <a id="eq:euler-norm-scaling"></a>

        $$
        (Xx - Yy)^2 + (Yx + Xy)^2 \;=\; (X^2 + Y^2)(x^2 + y^2). \tag{68}
        $$

???+ success "Доказательство"

    Докажем пункты (i) и (ii).

    Пункт (i). Подставляя $Q = |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)|$ в тождество параллелограмма, получаем [(63)](#eq:parallelogram-radius-bound). На каждом $j$-м звене $n$-угольника с шагом $s$ положим для краткости $R_0:= R_3(js)$, $R_1:= R_3((j+1)s)$, $I_s:= I_s(js)$ и $W_s:= W_s(js)$. Тогда элемент описанного тангенса равен $W_s / I_s$, а элемент вписанной хорды синуса равен $(W_s I_s)/(R_0 R_1)$. Вычитая второе из первого и подставляя шаговое тождество Брахмагупты $R_0 R_1 - I_s^2 = W_s^2$ из Теоремы [Теорема 2](#thm:main-1b) [(19)](#eq:brahmagupta-step-1), находим:

    $$
    \frac{W_s}{I_s} - \frac{W_s I_s}{R_0 R_1} \;=\; \frac{W_s(R_0 R_1 - I_s^2)}{I_s R_0 R_1} \;=\; \frac{W_s^3}{I_s R_0 R_1} \;>\; 0.
    $$

    Суммирование по полуокружности $j \in \{0, \dots, n/2 - 1\}$ даёт [(64)](#eq:pi-wronskian-cube-gap). Прямое вычисление конечных рациональных сумм при $n = 8, 16, 32$ и приведение дробей к общему знаменателю подтверждают цепочку неравенств [(65)](#eq:pi-nested-chain) и равенство [(66)](#eq:huygens-snellius-16):

    $$
    \pi_3(16) \;=\; \frac{1}{3}\biggl(\frac{14}{5} + \frac{20}{3}\biggr) \;=\; \frac{1}{3}\cdot\frac{42 + 100}{15} \;=\; \frac{142}{45}.
    $$

    Пункт (ii). Раскрывая скобки в левой части [(67)](#eq:verlet-sine-defect), имеем:

    $$
    5q^2 - 5(2pq - p^2) \;=\; 5(q^2 - 2pq + p^2) \;=\; 5(q - p)^2 \;\ge\; 0.
    $$

    Наконец, равенство [(68)](#eq:euler-norm-scaling) есть тождество Брахмагупты–Фибоначчи для произведения сумм двух квадратов. ◻

## Формальная верификация в Lean 4 {#sec:lean4}

Формальное доказательство Теорем [Теорема 1](#thm:main-1)–[Теорема 8](#thm:main-3b) содержится в самодостаточном модуле в открытом репозитории <https://github.com/AI-Guiders/scientific-papers> и включает следующие верифицированные теоремы (`0 sorryAx`, `0 Classical.choice`):

-   (Теоремы [Теорема 1](#thm:main-1), [Теорема 2](#thm:main-1b), [Теорема 3](#thm:main-1c));

-   (Теорема [Теорема 4](#thm:main-34-field)(i)–(iii));

-   (Теорема [Теорема 4](#thm:main-34-field)(iv));

-   (Теорема [Теорема 4](#thm:main-34-field)(v));

-   (Теорема [Теорема 4](#thm:main-34-field)(iii), (v), Теорема [Теорема 6](#thm:main-2b)(ii), Замечание [Замечание 2](#rem:q-sqrt2-cuboctahedron-closure));

-   (Теоремы [Теорема 5](#thm:main-2), [Теорема 6](#thm:main-2b));

-   (Теоремы [Теорема 7](#thm:main-3), [Теорема 8](#thm:main-3b)).

## Литература / References {.unnumbered}

-   **\[Boole1860\]**<a id="bib:Boole1860"></a>[]{#bib:Boole1860 label="bib:Boole1860"} G. Boole, *A Treatise on the Calculus of Finite Differences*, Macmillan and Co., Cambridge–London, 1860 (рус. пер.: Дж. Буль, *Трактат об исчислении конечных разностей*, Одесса: Mathesis, 1910).

-   **\[Stroud1971\]**<a id="bib:Stroud1971"></a>[]{#bib:Stroud1971 label="bib:Stroud1971"} A. H. Stroud, *Approximate Calculation of Multiple Integrals*, Prentice-Hall, Englewood Cliffs, NJ, 1971.

-   **\[Sobolev1974\]**<a id="bib:Sobolev1974"></a>[]{#bib:Sobolev1974 label="bib:Sobolev1974"} С. Л. Соболев, *Введение в теорию кубатурных формул*, М.: Наука, 1974.

-   **\[Krause1986\]**<a id="bib:Krause1986"></a>[]{#bib:Krause1986 label="bib:Krause1986"} E. F. Krause, *Taxicab Geometry*, Dover Publications, New York, 1986.

-   **\[Thompson2011\]**<a id="bib:Thompson2011"></a>[]{#bib:Thompson2011 label="bib:Thompson2011"} K. P. Thompson, “The nature of length, area, and volume in taxicab geometry,” `arXiv:1101.2922` \[math.MG\], 2011.

-   **\[Thompson2012\]**<a id="bib:Thompson2012"></a>[]{#bib:Thompson2012 label="bib:Thompson2012"} K. P. Thompson, “Taxicab calculus: Trig derivatives,” `arXiv:1205.3814v2` \[math.MG\], 2012.

-   **\[Moura2021\]**<a id="bib:Moura2021"></a>[]{#bib:Moura2021 label="bib:Moura2021"} L. de Moura and S. Ullrich, “The Lean 4 theorem prover and programming language,” in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625–635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders/scientific-papers>). Формальная верификация в Lean 4 выполнена совместно с ИИ-исследователем Луч (Luch, AI-Guiders). Работа распространяется на условиях лицензии строгого взаимного Copyleft: текст и таблицы — Creative Commons Attribution-ShareAlike 4.0 International (`CC-BY-SA-4.0`); код формальных доказательств Lean 4 — GNU General Public License v3.0 or later (`GPL-3.0-or-later`).
