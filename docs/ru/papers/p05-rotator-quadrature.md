# **Проективное исчисление над полем [symb:Qisqrt2]{acronym-label="symb:Qisqrt2" acronym-form="singular+short"}: Дискретная экспонента Эйлера на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"}, константный вронскиан и замкнутые квадратуры в Lean 4**

!!! abstract "Аннотация / Abstract"

    В первой статье серии строится точное, свободное от полюсов проективное разностное, вариационное и интегральное исчисление в однородных координатах над числовыми полями [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"} и [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"}, параметризованное циклическим фазовым кольцом [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"}. В классическом анализе универсальная тригонометрическая подстановка Вейерштрасса имеет полюс в точке полуоборота, тогда как в кусочно-линейной [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-тригонометрии производные терпят разрыв в четырёх вершинах алмаза, а прямое умножение вычетов по составному модулю [symb:auto:m775f075d]{acronym-label="symb:auto:m775f075d" acronym-form="singular+short"} содержит делители нуля. Показано, что представление дискретной экспоненты Эйлера на замкнутом [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмазе с последующим проективным подъёмом Вейерштрасса в однородные координаты над [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"} и [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"} одновременно устраняет оба препятствия: знаменатель Вейерштрасса строго положителен во всех фазах и отделён от нуля, а одношаговый разностный вронскиан тождественно равен четверть-периоду [symb:auto:mc3156e00]{acronym-label="symb:auto:mc3156e00" acronym-form="singular+short"} во всех точках кольца, включая угловые вершины. На этой основе построена индуктивная башня высших разностных производных [symb:auto:m40e2e008]{acronym-label="symb:auto:m40e2e008" acronym-form="singular+short"} всех порядков [symb:auto:mefbed630]{acronym-label="symb:auto:mefbed630" acronym-form="singular+short"} со строго положительными знаменателями (дискретный алгебраический аналог бесконечной дифференцируемости без полюсов), точной формулой Тейлора и Ньютона без остаточного члена и вариационной производной Эйлера–Лагранжа на моноидах составных траекторий. В качестве следствий получены замкнутые целочисленные значения дискретных кольцевых сумм (интегралов) типа Френеля, Якоби, Дирихле, Парсеваля и Бесселя на [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}, а также точная 13-точечная трёхмерная кубатурная формула Симпсона на кубооктаэдре [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} радиуса [symb:auto:m23254f36]{acronym-label="symb:auto:m23254f36" acronym-form="singular+short"}. Все определения и теоремы формально верифицированы в системе доказательства теорем **Lean 4** без неконструктивных аксиом (`0 sorryAx`, `0 Classical.choice`).

## Введение и исторический обзор {#sec:intro}

Построение замкнутого дифференциального и интегрального исчисления, не содержащего иррациональных корней, трансцендентных рядов и координатных сингулярностей, опирается на четыре классические математические традиции, которые развивались независимо друг от друга:

1.  **Проективная параметризация рациональной окружности и устранение полюса Вейерштрасса (Диофант, Брахмагупта, Плюккер, Вейерштрасс).** В стандартных курсах анализа универсальная тригонометрическая подстановка Вейерштрасса записывается в одной аффинной координате [symb:auto:m8efd86fb]{acronym-label="symb:auto:m8efd86fb" acronym-form="singular+short"} через отношение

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

    Поскольку при [symb:auto:mb4c3a92f]{acronym-label="symb:auto:mb4c3a92f" acronym-form="singular+short"} ([symb:auto:m42cf7bfb]{acronym-label="symb:auto:m42cf7bfb" acronym-form="singular+short"}) координата [symb:auto:m8efd86fb]{acronym-label="symb:auto:m8efd86fb" acronym-form="singular+short"} обращается в бесконечность, аффинная формула [(2)](#eq:classical-weierstrass-circle) имеет полюс и требует склейки двух координатных карт. В проективной алгебраической геометрии этот полюс исчезает при переходе к однородным координатам [symb:auto:m1965ee9c]{acronym-label="symb:auto:m1965ee9c" acronym-form="singular+short"} и проективному отображению

    <a id="eq:projective-weierstrass-map"></a>

    $$
    (C: S) \;\longmapsto\; \bigl(C^2 - S^2 \;:\; 2CS \;:\; C^2 + S^2\bigr), \tag{3}
    $$

    которое регулярно всюду, так как квадратичная форма [symb:auto:me09a31b8]{acronym-label="symb:auto:me09a31b8" acronym-form="singular+short"} анизотропна над полем [symb:Qfield]{acronym-label="symb:Qfield" acronym-form="singular+short"}. Однако классы проективной эквивалентности

    $$
    (C: S) \;\sim\; (\lambda C: \lambda S)
    $$

    не имели канонического конечного циклического сечения с равномерным шагом по фазе.

2.  **Исчисление конечных разностей и факториальные ряды Тейлора и Ньютона (Грегори 1670, Ньютон 1687, Тейлор 1715, Буль 1860 \[Boole1860\]).** Оператор прямой разности

    <a id="eq:intro-forward-diff"></a>

    $$
    (Df)(x) \;=\; f(x+1) - f(x) \tag{4}
    $$

    и его итерации [symb:auto:m40e2e008]{acronym-label="symb:auto:m40e2e008" acronym-form="singular+short"} дают точное полиномиальное разложение по падающим факториалам без ошибки усечения, но в классическом анализе применялись лишь к полиномам на разомкнутой прямой [symb:auto:Z]{acronym-label="symb:auto:Z" acronym-form="singular+short"}, а не к рациональным проективным функциям на замкнутом фазовом цикле [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"}.

3.  **Кусочно-линейная [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-тригонометрия на алмазе Минковского (Минковский, Краузе 1986 \[Krause1986\], Томпсон 2011--2012 \[Thompson2011, Thompson2012\]).** Параметризация [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмаза

    <a id="eq:intro-l1-diamond"></a>

    $$
    |C| + |S| \;=\; Q \tag{5}
    $$

    длиной дуги задаёт естественный циклический фазовый регистр [symb:auto:m6e64e211]{acronym-label="symb:auto:m6e64e211" acronym-form="singular+short"}. Однако в работах \[Thompson2011, Thompson2012\] оставались нерешёнными три принципиальных препятствия:

    1.  кусочные производные терпели разрыв в четырёх вершинах алмаза и теряли связь с евклидовой окружностью;

    2.  переходы между квадрантами требовали ветвящихся степеней мнимой единицы;

    3.  интегральное исчисление, подъём на евклидову окружность и классические неэлементарные интегралы (Френеля, Якоби, Бесселя, Дирихле) оставались открытыми.

4.  **Инвариантные трёхмерные кубатурные формулы на кубооктаэдре [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} (Страуд 1971 \[Stroud1971\], С. Л. Соболев 1974 \[Sobolev1974\]).** Теория инвариантных кубатурных формул \[Sobolev1974, Stroud1971\] установила сферическую изотропию трёхмерного интегрирования по 12 вершинам кубооктаэдра и началу координат, но трактовала узлы и веса в вещественной арифметике с плавающей точкой, не связывая [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} с квадратичным полем [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"} и дискретной экспонентой Эйлера на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"}.

В настоящей работе указанные четыре традиции объединяются выбором замкнутого [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмаза [(5)](#eq:intro-l1-diamond) на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} в качестве канонического глобального калибровочного сечения проективной прямой [symb:auto:m0caf5478]{acronym-label="symb:auto:m0caf5478" acronym-form="singular+short"}. Для трёхмерной кубатуры в Разделе [Гл. 4](#sec:continuum-emergence) мы рассматриваем целочисленную оболочку кубооктаэдра при размерности [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"}:

<a id="eq:cuboct-shell-def"></a>

$$
O_2(d) \;=\; \bigl\{\,e = (e_x, e_y, e_z) \in \{-1, 0, +1\}^3 \;\big|\; e_x^2 + e_y^2 + e_z^2 = d - 1\,\bigr\}, \tag{6}
$$

комбинаторные инварианты которой (число треугольных граней [symb:auto:m9020c14b]{acronym-label="symb:auto:m9020c14b" acronym-form="singular+short"}, квадратных граней [symb:auto:md796127b]{acronym-label="symb:auto:md796127b" acronym-form="singular+short"}, вершин [symb:auto:maa1d9a53]{acronym-label="symb:auto:maa1d9a53" acronym-form="singular+short"}, степеней граней и квадрат евклидовой длины вершины [symb:auto:m8d85d03f]{acronym-label="symb:auto:m8d85d03f" acronym-form="singular+short"}) при [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} имеют вид:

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

Поскольку евклидов радиус каждой вершины [symb:auto:mfbc3d64f]{acronym-label="symb:auto:mfbc3d64f" acronym-form="singular+short"} равен [symb:auto:m0ec0e73d]{acronym-label="symb:auto:m0ec0e73d" acronym-form="singular+short"}, нормированные направляющие векторы вершин [symb:auto:m3b5c4641]{acronym-label="symb:auto:m3b5c4641" acronym-form="singular+short"} и лемнискатический модуль [symb:auto:mcb445ac7]{acronym-label="symb:auto:mcb445ac7" acronym-form="singular+short"} принадлежат квадратичному полю [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"}, тогда как плоские вращения Вейерштрасса действуют в поле Гаусса [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"}. Соответствующее фазовое кольцо [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"} при [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} определяется параметрами:

<a id="eq:ring-quarter"></a><a id="eq:ring-half"></a><a id="eq:ring-full"></a><a id="eq:ring-bisector"></a>

$$
\begin{aligned}
 Q_\square(d) &= 2^{N_{\mathrm{tri}}(d) - 1} = 128, \\
 \Phi_{\mathrm{half}}(d) &= 2\,Q_\square(d) = 256, \\
 N_{\mathrm{ring}}(d) &= 4\,Q_\square(d) = 512, \\
 K_P(d) &= \frac{N_{\mathrm{ring}}(d)}{N_{\mathrm{tri}}(d)} = 64. \end{aligned} \tag{8}
$$

Все определения и теоремы настоящей статьи формализованы в модуле системы **Lean 4** \[Moura2021\].

## Дискретная экспонента Эйлера, константный вронскиан и однородная арифметика в полях [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"} и [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"} {#sec:wronskian-euler}

Для произвольного четверть-периода [symb:auto:ma3bf1cc0]{acronym-label="symb:auto:ma3bf1cc0" acronym-form="singular+short"}, полупериода [symb:auto:mb16c2591]{acronym-label="symb:auto:mb16c2591" acronym-form="singular+short"} и полного периода [symb:auto:m3b586333]{acronym-label="symb:auto:m3b586333" acronym-form="singular+short"} определим симметричную свёртку целого аргумента [symb:auto:mc8b1914a]{acronym-label="symb:auto:mc8b1914a" acronym-form="singular+short"} в интервал [symb:auto:m182875e4]{acronym-label="symb:auto:m182875e4" acronym-form="singular+short"}:

<a id="eq:wrap-ring"></a>

$$
\mathrm{wrap}_d(x) \;:=\; \Phi_{\mathrm{half}}(d) - \bigl((\Phi_{\mathrm{half}}(d) - x) \bmod N_{\mathrm{ring}}(d)\bigr). \tag{9}
$$

С её помощью кусочно-линейные проекции косинуса и синуса на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} задаются без ветвлений формулами:

<a id="eq:proj-c"></a><a id="eq:proj-s"></a>

$$
\begin{aligned}
 \mathcal{C}_d(\varphi) &:= Q_\square(d) - |\mathrm{wrap}_d(\varphi)|, \\
 \mathcal{S}_d(\varphi) &:= \mathcal{C}_d\bigl(\varphi - Q_\square(d)\bigr). \end{aligned} \tag{10}
$$

<a id="def:euler-exp-wronskian"></a>
!!! info "Определение 1 (Дискретная экспонента Эйлера и одношаговый разностный вронскиан)"

    Дискретной экспонентой Эйлера на циклическом фазовом кольце [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"} называется упорядоченная пара проекций

    <a id="eq:euler-exp-pair"></a>

    $$
    \mathcal{E}_d(\varphi) \;:=\; \bigl(\mathcal{C}_d(\varphi),\, \mathcal{S}_d(\varphi)\bigr) \;\in\; \mathbb{Z}^2. \tag{11}
    $$

    Одношаговым разностным вронскианом пары [symb:auto:m3c8e4de3]{acronym-label="symb:auto:m3c8e4de3" acronym-form="singular+short"} называется величина

    <a id="eq:rotator-wronskian"></a>

    $$
    \mathcal{W}_d(\varphi) \;:=\; \mathcal{C}_d(\varphi)\,\mathcal{S}_d(\varphi+1) - \mathcal{S}_d(\varphi)\,\mathcal{C}_d(\varphi+1)
     \;=\; \mathcal{C}_d(\varphi)\,\Delta\mathcal{S}_d(\varphi) - \mathcal{S}_d(\varphi)\,\Delta\mathcal{C}_d(\varphi), \tag{12}
    $$

    где [symb:auto:m4975be14]{acronym-label="symb:auto:m4975be14" acronym-form="singular+short"} — оператор прямой первой разности.

Каждой фазе [symb:auto:m6619a379]{acronym-label="symb:auto:m6619a379" acronym-form="singular+short"} сопоставим однородную проективную тройку Вейерштрасса на евклидовой окружности [symb:auto:m3cb7fdd8]{acronym-label="symb:auto:m3cb7fdd8" acronym-form="singular+short"}:

<a id="eq:weierstrass-x"></a><a id="eq:weierstrass-y"></a><a id="eq:weierstrass-r"></a>

$$
\begin{aligned}
 X_d(\varphi) &:= \mathcal{C}_d(\varphi)^2 - \mathcal{S}_d(\varphi)^2, \\
 Y_d(\varphi) &:= 2\,\mathcal{C}_d(\varphi)\,\mathcal{S}_d(\varphi), \\
 R_d(\varphi) &:= \mathcal{C}_d(\varphi)^2 + \mathcal{S}_d(\varphi)^2. \end{aligned} \tag{13}
$$

<a id="thm:main-1"></a>
!!! note "Теорема 2 (Дискретное тождество Эйлера, многооборотная периодичность и константный вронскиан)"

    Для произвольного четверть-периода [symb:auto:mf5d19957]{acronym-label="symb:auto:mf5d19957" acronym-form="singular+short"}, внутриквадрантной фазы [symb:auto:md383c67a]{acronym-label="symb:auto:md383c67a" acronym-form="singular+short"}, числа полных оборотов [symb:auto:mb0ba854a]{acronym-label="symb:auto:mb0ba854a" acronym-form="singular+short"} и горизонта интегрирования [symb:auto:m4ebead84]{acronym-label="symb:auto:m4ebead84" acronym-form="singular+short"} дискретная экспонента Эйлера [symb:auto:m3a79ad9e]{acronym-label="symb:auto:m3a79ad9e" acronym-form="singular+short"} на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} удовлетворяет следующим законам:

    1.  **Многооборотная периодичность и постоянство [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-нормы:**

        <a id="eq:rotator-period"></a><a id="eq:rotator-l1"></a>

        $$
        \begin{aligned}
         \mathcal{E}_Q(\varphi + 4Q\,k_{\mathrm{turns}}) &= \mathcal{E}_Q(\varphi), \\
         |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)| &\equiv Q. \end{aligned} \tag{14}
        $$

    2.  **Поворот на четверть периода и дискретное тождество Эйлера [symb:auto:m2243833c]{acronym-label="symb:auto:m2243833c" acronym-form="singular+short"}:**

        <a id="eq:rotator-quarter-turn"></a><a id="eq:rotator-euler-identity"></a>

        $$
        \begin{aligned}
         \mathcal{E}_Q(\varphi + Q) &= \bigl(-\mathcal{S}_Q(\varphi),\, +\mathcal{C}_Q(\varphi)\bigr), \\
         \mathcal{E}_Q(\varphi + 2Q) + \mathcal{E}_Q(\varphi) &= (0,\, 0). \end{aligned} \tag{15}
        $$

    3.  **Тождественное постоянство одношагового вронскиана:** во всех четырёх квадрантах и во всех четырёх угловых вершинах [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмаза разностный вронскиан тождественно равен константе [symb:auto:mc3156e00]{acronym-label="symb:auto:mc3156e00" acronym-form="singular+short"}:

        <a id="eq:constant-wronskian-all-512"></a>

        $$
        \mathcal{W}_Q(\varphi) \;=\; (Q - m)(m + 1) - m(Q - m - 1) \;\equiv\; Q
         \qquad (\forall Q, m \in \mathbb{Z}). \tag{16}
        $$

    4.  **Вынесение поточечно-постоянных инвариантов за знак дискретного интеграла:** для любого поточечно-постоянного инварианта [symb:auto:m110bf6bf]{acronym-label="symb:auto:m110bf6bf" acronym-form="singular+short"} и произвольного множителя [symb:auto:m7a2e2bd7]{acronym-label="symb:auto:m7a2e2bd7" acronym-form="singular+short"} на любом интервале длины [symb:auto:m4ebead84]{acronym-label="symb:auto:m4ebead84" acronym-form="singular+short"} выполняются равенства:

        <a id="eq:constant-extraction"></a><a id="eq:linear-factor-extraction"></a>

        $$
        \begin{aligned}
         \sum_{\varphi=0}^{L-1} g(\varphi) &= c_{\mathrm{inv}}\sum_{\varphi=0}^{L-1} 1 \;=\; L\cdot c_{\mathrm{inv}}, \\
         \sum_{\varphi=0}^{L-1} c_{\mathrm{sq}}\,f(\varphi) &= c_{\mathrm{sq}}\sum_{\varphi=0}^{L-1} f(\varphi). \end{aligned} \tag{17}
        $$

???+ success "Доказательство"

    Докажем утверждения (i)–(iv) последовательно.

    Пункт (i). По определению [(9)](#eq:wrap-ring) сдвиг аргумента [symb:auto:m11f6ad8e]{acronym-label="symb:auto:m11f6ad8e" acronym-form="singular+short"} на целое кратное полного периода [symb:auto:m047f023a]{acronym-label="symb:auto:m047f023a" acronym-form="singular+short"} не меняет вычет по модулю [symb:auto:m775f075d]{acronym-label="symb:auto:m775f075d" acronym-form="singular+short"}:

    $$
    \bigl(2Q - (\varphi + 4Q\,k_{\mathrm{turns}})\bigr) \bmod 4Q \;=\; (2Q - \varphi) \bmod 4Q,
    $$

    откуда [symb:auto:m6ba1caac]{acronym-label="symb:auto:m6ba1caac" acronym-form="singular+short"} и, следовательно, выполняется [(14)](#eq:rotator-period). Внутри каждого из четырёх квадрантов с локальной фазой [symb:auto:m571a32a2]{acronym-label="symb:auto:m571a32a2" acronym-form="singular+short"} проекции принимают знаковые значения [symb:auto:mbf19d604]{acronym-label="symb:auto:mbf19d604" acronym-form="singular+short"} и [symb:auto:me0d88fc2]{acronym-label="symb:auto:me0d88fc2" acronym-form="singular+short"}, сумма модулей которых равна

    $$
    |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)| \;=\; (Q - m) + m \;\equiv\; Q,
    $$

    что доказывает [(14)](#eq:rotator-l1).

    Пункт (ii). Из определения синуса [(10)](#eq:proj-s) непосредственно следует

    $$
    \mathcal{S}_Q(\varphi + Q) \;=\; \mathcal{C}_Q(\varphi + Q - Q) \;=\; \mathcal{C}_Q(\varphi).
    $$

    Сдвиг фазы на полупериод [symb:auto:m2a46653c]{acronym-label="symb:auto:m2a46653c" acronym-form="singular+short"} отражает модуль симметричной свёртки относительно середины квадранта:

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

    Пункт (iii). В Квадранте I ([symb:auto:m94dd8cca]{acronym-label="symb:auto:m94dd8cca" acronym-form="singular+short"}) соседние состояния равны

    $$
    \begin{aligned}
     \mathcal{E}_Q(m) &= (Q - m,\, m), \\
     \mathcal{E}_Q(m + 1) &= (Q - m - 1,\, m + 1).
    \end{aligned}
    $$

    Подставляя их в определение вронскиана [(12)](#eq:rotator-wronskian) и раскрывая скобки в кольце [symb:auto:Z]{acronym-label="symb:auto:Z" acronym-form="singular+short"}, находим:

    $$
    \begin{aligned}
     \mathcal{W}_Q(m) &= (Q - m)(m + 1) - m(Q - m - 1) \\
     &= (Qm + Q - m^2 - m) - (Qm - m^2 - m) \\
     &\equiv Q.
    \end{aligned}
    $$

    В угловой вершине алмаза [symb:auto:mce443703]{acronym-label="symb:auto:mce443703" acronym-form="singular+short"}, где разность [symb:auto:mfd90f869]{acronym-label="symb:auto:mfd90f869" acronym-form="singular+short"} меняет знак с -1 на +1, имеем

    $$
    \begin{aligned}
     \mathcal{E}_Q(Q) &= (0,\, Q), \\
     \mathcal{E}_Q(Q + 1) &= (-1,\, Q - 1).
    \end{aligned}
    $$

    Поскольку излом наклона [symb:auto:mfd90f869]{acronym-label="symb:auto:mfd90f869" acronym-form="singular+short"} умножается на обращающуюся в этой вершине в нуль координату [symb:auto:mf361a7ae]{acronym-label="symb:auto:mf361a7ae" acronym-form="singular+short"}, вронскиан в вершине сохраняет то же самое значение:

    $$
    \mathcal{W}_Q(Q) \;=\; 0\cdot(Q - 1) - Q\cdot(-1) \;=\; Q.
    $$

    В силу симметрии четверти оборота [(15)](#eq:rotator-quarter-turn) то же равенство выполняется во всех четырёх вершинах [symb:auto:mbbed1039]{acronym-label="symb:auto:mbbed1039" acronym-form="singular+short"}, [symb:auto:m4bb6e3e4]{acronym-label="symb:auto:m4bb6e3e4" acronym-form="singular+short"}, [symb:auto:m57cea0b0]{acronym-label="symb:auto:m57cea0b0" acronym-form="singular+short"} и [symb:auto:ma69c166a]{acronym-label="symb:auto:ma69c166a" acronym-form="singular+short"}.

    Пункт (iv). При [symb:auto:m76299597]{acronym-label="symb:auto:m76299597" acronym-form="singular+short"} для всех [symb:auto:mda115311]{acronym-label="symb:auto:mda115311" acronym-form="singular+short"} индукция по верхнему пределу [symb:auto:m4ebead84]{acronym-label="symb:auto:m4ebead84" acronym-form="singular+short"} с шагом

    $$
    \sum_{\varphi=0}^{L} c_{\mathrm{inv}} \;=\; \sum_{\varphi=0}^{L-1} c_{\mathrm{inv}} + c_{\mathrm{inv}} \;=\; L\cdot c_{\mathrm{inv}} + c_{\mathrm{inv}} \;=\; (L + 1)\,c_{\mathrm{inv}}
    $$

    доказывает [(17)](#eq:constant-extraction), а дистрибутивность умножения в [symb:auto:Z]{acronym-label="symb:auto:Z" acronym-form="singular+short"} даёт [(17)](#eq:linear-factor-extraction). ◻

<a id="thm:main-1b"></a>
!!! note "Теорема 3 (Тождество окружности Вейерштрасса и шаговые законы Брахмагупты)"

    Для любых целочисленных проекций [symb:auto:m59c1c826]{acronym-label="symb:auto:m59c1c826" acronym-form="singular+short"} координаты Вейерштрасса [(13)](#eq:weierstrass-x)–[(13)](#eq:weierstrass-r) удовлетворяют тождеству евклидовой окружности

    <a id="eq:weierstrass-circle-id"></a>

    $$
    X_0^2 + Y_0^2 \;=\; (\mathcal{C}_0^2 - \mathcal{S}_0^2)^2 + (2\mathcal{C}_0\mathcal{S}_0)^2 \;=\; (\mathcal{C}_0^2 + \mathcal{S}_0^2)^2 \;=\; R_0^2, \tag{18}
    $$

    а для скалярного произведения [symb:auto:mf31a6ad9]{acronym-label="symb:auto:mf31a6ad9" acronym-form="singular+short"} и вронскиана [symb:auto:mbb5d223e]{acronym-label="symb:auto:mbb5d223e" acronym-form="singular+short"} двух состояний выполняются три шаговых соотношения Вейерштрасса:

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

    Для вывода [(19)](#eq:brahmagupta-step-2) и [(19)](#eq:brahmagupta-step-3) рассмотрим в гауссовом кольце [symb:auto:m2b33a423]{acronym-label="symb:auto:m2b33a423" acronym-form="singular+short"} элементы [symb:auto:m8775c003]{acronym-label="symb:auto:m8775c003" acronym-form="singular+short"} и [symb:auto:m95c27c5c]{acronym-label="symb:auto:m95c27c5c" acronym-form="singular+short"}. Тогда

    $$
    \begin{aligned}
     \bar{z}_0 z_1 &= (\mathcal{C}_0 - i\mathcal{S}_0)(\mathcal{C}_1 + i\mathcal{S}_1) \;=\; \mathcal{I} + i\mathcal{W}, \\
     z_0^2 &= X_0 + iY_0, \\
     z_1^2 &= X_1 + iY_1.
    \end{aligned}
    $$

    Возводя равенство [symb:auto:m6cf1c167]{acronym-label="symb:auto:m6cf1c167" acronym-form="singular+short"} в квадрат, получаем:

    $$
    (X_0 X_1 + Y_0 Y_1) + i(X_0 Y_1 - Y_0 X_1) \;=\; \bar{z}_0^2 z_1^2 \;=\; (\mathcal{I} + i\mathcal{W})^2 \;=\; (\mathcal{I}^2 - \mathcal{W}^2) + i(2\mathcal{W}\mathcal{I}).
    $$

    Приравнивание вещественных и мнимых частей даёт [(19)](#eq:brahmagupta-step-2) и [(19)](#eq:brahmagupta-step-3). ◻

<a id="thm:main-1c"></a>
!!! note "Теорема 4 (Основная теорема дискретного анализа по формуле Ньютона–Лейбница для первообразных сумм)"

    Для любой функции [symb:auto:m0317a1fd]{acronym-label="symb:auto:m0317a1fd" acronym-form="singular+short"} с первообразной суммой

    <a id="eq:antiderivative-sum-def"></a>

    $$
    \Phi_f(L) \;:=\; \sum_{\varphi=0}^{L-1} f(\varphi) \tag{20}
    $$

    и для любых [symb:auto:m15a6ecc3]{acronym-label="symb:auto:m15a6ecc3" acronym-form="singular+short"} и числа оборотов [symb:auto:mb0ba854a]{acronym-label="symb:auto:mb0ba854a" acronym-form="singular+short"} выполняются тождества:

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

    что доказывает [(21)](#eq:newton-leibniz-general)–[(21)](#eq:newton-leibniz-s). На полном периоде [symb:auto:mde11686d]{acronym-label="symb:auto:mde11686d" acronym-form="singular+short"} ([symb:auto:mf80a3bc9]{acronym-label="symb:auto:mf80a3bc9" acronym-form="singular+short"}) разбиение диапазона суммирования на 256 антиподальных пар [symb:auto:m6d87ca50]{acronym-label="symb:auto:m6d87ca50" acronym-form="singular+short"} для [symb:auto:m654527ab]{acronym-label="symb:auto:m654527ab" acronym-form="singular+short"} даёт

    $$
    \sum_{\varphi=0}^{511} \mathcal{E}_3(\varphi) \;=\; \sum_{\varphi=0}^{255} \bigl(\mathcal{E}_3(\varphi) + \mathcal{E}_3(\varphi + 256)\bigr) \;=\; (0,\, 0)
    $$

    в силу тождества Эйлера [(15)](#eq:rotator-euler-identity), откуда следует [(21)](#eq:full-turn-zero). На положительной полуволне [symb:auto:m654527ab]{acronym-label="symb:auto:m654527ab" acronym-form="singular+short"} ([symb:auto:m558c25ae]{acronym-label="symb:auto:m558c25ae" acronym-form="singular+short"}) группировка пар [symb:auto:m465d7e71]{acronym-label="symb:auto:m465d7e71" acronym-form="singular+short"} при [symb:auto:m45d81ff0]{acronym-label="symb:auto:m45d81ff0" acronym-form="singular+short"} даёт

    $$
    \mathcal{S}_Q(m) + \mathcal{S}_Q(Q + m) \;=\; m + (Q - m) \;=\; Q,
    $$

    откуда сумма по полуволне равна

    $$
    \Phi_{\mathcal{S}}(3, 256) \;=\; \sum_{m=0}^{Q-1} Q \;=\; Q^2 \;=\; 128^2 \;=\; 16\,384,
    $$

    что доказывает [(21)](#eq:half-wave-area). ◻

<a id="rem:quarter-square"></a>
!!! tip "Замечание 5 (Четверть-квадратное умножение)"

    Вместе с Теоремой [Теорема 4](#thm:main-1c) в состав `thm1` включено тождество четверть-квадратного умножения

    <a id="eq:quarter-square-mul"></a>

    $$
    (x + y)^2 - (x - y)^2 \;=\; 4xy \qquad (\forall x, y \in \mathbb{Z}), \tag{22}
    $$

    сводящее билинейные произведения координат Вейерштрасса и вронскиана к разности квадратов сумм и разностей.

<a id="thm:main-34-field"></a>
!!! note "Теорема 6 (Однородная проективная арифметика полей [symb:Qi]{acronym-label='symb:Qi' acronym-form='singular+short'} и [symb:Qsqrt2]{acronym-label='symb:Qsqrt2' acronym-form='singular+short'})"

    В отличие от кольца вычетов [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} по составному модулю [symb:auto:m775f075d]{acronym-label="symb:auto:m775f075d" acronym-form="singular+short"} (имеющего делители нуля), однородные тройки [symb:auto:mbec4d089]{acronym-label="symb:auto:mbec4d089" acronym-form="singular+short"} ([symb:auto:m8402d916]{acronym-label="symb:auto:m8402d916" acronym-form="singular+short"}) и [symb:auto:md8838daa]{acronym-label="symb:auto:md8838daa" acronym-form="singular+short"} ([symb:auto:mbcb45901]{acronym-label="symb:auto:mbcb45901" acronym-form="singular+short"}) задают точную проективную арифметику в числовых полях [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"} и [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"}, а каждая точка [symb:auto:m68a9c00e]{acronym-label="symb:auto:m68a9c00e" acronym-form="singular+short"} на [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмазе [symb:auto:mdb721ce6]{acronym-label="symb:auto:mdb721ce6" acronym-form="singular+short"} и её рациональный подъём [symb:auto:m76aa0c56]{acronym-label="symb:auto:m76aa0c56" acronym-form="singular+short"} вкладываются в мультипликативную группу [symb:auto:md2d798a2]{acronym-label="symb:auto:md2d798a2" acronym-form="singular+short"} ненулевых обратимых элементов поля [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"} (`thm34`, `thm35`, `thm38`):

    1.  **Строгая положительность нормы на [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмазе и замкнутость в [symb:auto:md2d798a2]{acronym-label="symb:auto:md2d798a2" acronym-form="singular+short"}:** при [symb:auto:mdb721ce6]{acronym-label="symb:auto:mdb721ce6" acronym-form="singular+short"} выполняются неравенства

        <a id="eq:diamond-norm-positivity"></a><a id="eq:weierstrass-denom-pos"></a>

        $$
        \begin{aligned}
         2\bigl(C^2 + S^2\bigr) &= (C + S)^2 + (C - S)^2 \;\ge\; Q^2 \;\ge\; 1, \\
         R_T(\varphi) &= C^2 + S^2 \;\ge\; 1 \;>\; 0, \end{aligned} \tag{23}
        $$

        а в силу мультипликативности мультипликативной нормы в тождестве Брахмагупты–Фибоначчи

        <a id="eq:brahmagupta-no-zero-divisors"></a>

        $$
        (C_1 C_2 - S_1 S_2)^2 + (C_1 S_2 + S_1 C_2)^2 \;=\; (C_1^2 + S_1^2)(C_2^2 + S_2^2) \;\ge\; 1 \tag{24}
        $$

        гауссово произведение любых двух точек [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмаза отлично от нуля и обратимо в [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"}.

    2.  **Аксиомы поля и мультипликативный обратный в [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"}:** на однородных тройках [symb:auto:mbec4d089]{acronym-label="symb:auto:mbec4d089" acronym-form="singular+short"}, представляющих элемент [symb:auto:m40caaa52]{acronym-label="symb:auto:m40caaa52" acronym-form="singular+short"}, операции сложения и умножения

        <a id="eq:gauss-field-add"></a><a id="eq:gauss-field-mul"></a>

        $$
        \begin{aligned}
         (X_1, Y_1, R_1) \oplus (X_2, Y_2, R_2) &:= \bigl(X_1 R_2 + X_2 R_1,\; Y_1 R_2 + Y_2 R_1,\; R_1 R_2\bigr), \\
         (X_1, Y_1, R_1) \otimes (X_2, Y_2, R_2) &:= \bigl(X_1 X_2 - Y_1 Y_2,\; X_1 Y_2 + Y_1 X_2,\; R_1 R_2\bigr) \end{aligned} \tag{25}
        $$

        коммутативны, ассоциативны и дистрибутивны, противоположный по сложению элемент [symb:auto:m4ebda6e3]{acronym-label="symb:auto:m4ebda6e3" acronym-form="singular+short"} даёт [symb:auto:m99aa7492]{acronym-label="symb:auto:m99aa7492" acronym-form="singular+short"}, а мультипликативный обратный

        <a id="eq:gauss-field-inv-def"></a>

        $$
        \texttt{gaussFieldInv}(X, Y, R) \;:=\; \bigl(RX,\; -RY,\; X^2 + Y^2\bigr) \tag{26}
        $$

        при [symb:auto:m8402d916]{acronym-label="symb:auto:m8402d916" acronym-form="singular+short"} и [symb:auto:mb3434b18]{acronym-label="symb:auto:mb3434b18" acronym-form="singular+short"} удовлетворяет тождеству проективной единицы:

        <a id="eq:gauss-field-inverse"></a>

        $$
        (X, Y, R) \otimes \bigl(RX,\; -RY,\; X^2 + Y^2\bigr) \;=\; \bigl(R(X^2 + Y^2),\; 0,\; R(X^2 + Y^2)\bigr) \;\sim\; (1, 0, 1). \tag{27}
        $$

    3.  **Аксиомы поля в [symb:Qsqrtm]{acronym-label="symb:Qsqrtm" acronym-form="singular+short"} ([symb:auto:m9bb975c9]{acronym-label="symb:auto:m9bb975c9" acronym-form="singular+short"}) для произвольной размерности [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} и круговое замыкание [symb:auto:m3cec205c]{acronym-label="symb:auto:m3cec205c" acronym-form="singular+short"} при [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} (`thm34`, `thm39`):** для произвольного параметра размерности [symb:auto:m524c55a6]{acronym-label="symb:auto:m524c55a6" acronym-form="singular+short"} на однородных тройках [symb:auto:md8838daa]{acronym-label="symb:auto:md8838daa" acronym-form="singular+short"}, представляющих элемент [symb:auto:m7fcf364d]{acronym-label="symb:auto:m7fcf364d" acronym-form="singular+short"}, операции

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

        а мультипликативный обратный [symb:auto:m6233c39f]{acronym-label="symb:auto:m6233c39f" acronym-form="singular+short"} при [symb:auto:me52fd7d6]{acronym-label="symb:auto:me52fd7d6" acronym-form="singular+short"} даёт

        <a id="eq:sqrt2-field-inverse"></a>

        $$
        (a, b, D) \otimes_{\sqrt{m}} \bigl(Da,\; -Db,\; a^2 - m\,b^2\bigr) \;=\; \bigl(D(a^2 - m\,b^2),\; 0,\; D(a^2 - m\,b^2)\bigr) \;\sim\; (1, 0, 1). \tag{30}
        $$

        При [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} ([symb:auto:m5487066a]{acronym-label="symb:auto:m5487066a" acronym-form="singular+short"}) композит полей [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"} и [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"} образует круговое биквадратичное поле [symb:auto:m3cec205c]{acronym-label="symb:auto:m3cec205c" acronym-form="singular+short"} из однородных пятёрок [symb:auto:m29d7b8c2]{acronym-label="symb:auto:m29d7b8c2" acronym-form="singular+short"}, представляющих [symb:auto:m8d8eeecf]{acronym-label="symb:auto:m8d8eeecf" acronym-form="singular+short"}, в котором первообразный корень 8-й степени из единицы

        <a id="eq:zeta8-def"></a>

        $$
        \zeta_8 \;:=\; \frac{\sqrt{2} + i\sqrt{2}}{2} \;\longleftrightarrow\; (0,\; 1,\; 0,\; 1,\; 2) \tag{31}
        $$

        совпадает с нормированным вектором биссектрисы стационарной фазы Френеля [symb:auto:m4f50f899]{acronym-label="symb:auto:m4f50f899" acronym-form="singular+short"}, где [symb:auto:md0ab98db]{acronym-label="symb:auto:md0ab98db" acronym-form="singular+short"}, и удовлетворяет точным соотношениям в [symb:auto:maf697637]{acronym-label="symb:auto:maf697637" acronym-form="singular+short"}:

        <a id="eq:zeta8-sq"></a><a id="eq:zeta8-pow4"></a><a id="eq:zeta8-pow8"></a><a id="eq:zeta8-norm"></a>

        $$
        \begin{aligned}
         \zeta_8^2 &= (0,\; 0,\; 4,\; 0,\; 4) \;\sim\; i, \\
         \zeta_8^4 &= (-16,\; 0,\; 0,\; 0,\; 16) \;\sim\; -1, \\
         \zeta_8^8 &= (256,\; 0,\; 0,\; 0,\; 256) \;\sim\; +1, \\
         \zeta_8\,\bar{\zeta}_8 &= (4,\; 0,\; 0,\; 0,\; 4) \;\sim\; +1. \end{aligned} \tag{32}
        $$

    4.  **Оператор производной [symb:auto:m5c6bf530]{acronym-label="symb:auto:m5c6bf530" acronym-form="singular+short"}, закон вронскиана для производной частного и вариационная вариационное уравнение Эйлера–Лагранжа (`thm35`):** для любых функций [symb:auto:m08fa50fb]{acronym-label="symb:auto:m08fa50fb" acronym-form="singular+short"} оператор производной [symb:auto:m69664d2e]{acronym-label="symb:auto:m69664d2e" acronym-form="singular+short"} удовлетворяет линейности, правилу Лейбница, формуле второй производной и закону вронскиана для числителя производной частного [symb:auto:mf47b54e2]{acronym-label="symb:auto:mf47b54e2" acronym-form="singular+short"}:

        <a id="eq:deriv-lin"></a><a id="eq:deriv-leibniz"></a><a id="eq:deriv-second"></a><a id="eq:deriv-quotient-wronskian"></a>

        $$
        \begin{aligned}
         D(af + bg)(x) &= a\,Df(x) + b\,Dg(x), \\
         D(f\cdot g)(x) &= f(x+1)\,Dg(x) + Df(x)\,g(x), \\
         D(Df)(x) &= f(x+2) - 2f(x+1) + f(x), \\
         f(x+1)g(x) - f(x)g(x+1) &= g(x)\,Df(x) - f(x)\,Dg(x) \;=\; -\mathcal{W}(f, g)(x). \end{aligned} \tag{33}
        $$

        Для функционала действия составной траектории [symb:auto:m393e0042]{acronym-label="symb:auto:m393e0042" acronym-form="singular+short"} вида

        <a id="eq:cascade-action-def"></a>

        $$
        \mathcal{S}(D_w) \;=\; Q_2\bigl(Q_w D_1 + P_1 D_w\bigr) + P_1 P_w D_2 \tag{34}
        $$

        вариация активного участка [symb:auto:m1e85d64f]{acronym-label="symb:auto:m1e85d64f" acronym-form="singular+short"} при закреплённых краевых множителях [symb:auto:m0e01e0a7]{acronym-label="symb:auto:m0e01e0a7" acronym-form="singular+short"} равна

        <a id="eq:variational-euler-lagrange"></a>

        $$
        \delta\mathcal{S} \;=\; \mathcal{S}(D_w') - \mathcal{S}(D_w) \;=\; P_1\,(D_w' - D_w)\,Q_2, \tag{35}
        $$

        причём при [symb:auto:me685d0d9]{acronym-label="symb:auto:me685d0d9" acronym-form="singular+short"} стационарность [symb:auto:m0cb70bfc]{acronym-label="symb:auto:m0cb70bfc" acronym-form="singular+short"} равносильна [symb:auto:m276639ad]{acronym-label="symb:auto:m276639ad" acronym-form="singular+short"}.

    5.  **Индуктивная башня высших разностных производных [symb:auto:m40e2e008]{acronym-label="symb:auto:m40e2e008" acronym-form="singular+short"} всех порядков [symb:auto:mefbed630]{acronym-label="symb:auto:mefbed630" acronym-form="singular+short"} (дискретный алгебраический аналог класса [symb:auto:m7f6cb7d1]{acronym-label="symb:auto:m7f6cb7d1" acronym-form="singular+short"}) и точный ряд Тейлора и Ньютона (`thm38`):** термин «дискретная [symb:auto:m7f6cb7d1]{acronym-label="symb:auto:m7f6cb7d1" acronym-form="singular+short"}-башня» употребляется здесь строго как алгебраический аналог бесконечной дифференцируемости на решётке [symb:auto:Z]{acronym-label="symb:auto:Z" acronym-form="singular+short"} (существование конечных разностей всех порядков [symb:auto:mefbed630]{acronym-label="symb:auto:mefbed630" acronym-form="singular+short"} без обращения знаменателей в нуль, в отличие от топологической гладкости на континуальных многообразиях). Индуктивная башня производных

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

        обращает в нуль производные квадратичного многочлена [symb:auto:md7a09120]{acronym-label="symb:auto:md7a09120" acronym-form="singular+short"} при всех порядках [symb:auto:m0a08bb3f]{acronym-label="symb:auto:m0a08bb3f" acronym-form="singular+short"} и кубического многочлена [symb:auto:m266c8548]{acronym-label="symb:auto:m266c8548" acronym-form="singular+short"} при всех порядках [symb:auto:mf821626a]{acronym-label="symb:auto:mf821626a" acronym-form="singular+short"}, восстанавливает [symb:auto:mbad10390]{acronym-label="symb:auto:mbad10390" acronym-form="singular+short"} и [symb:auto:mb09c463c]{acronym-label="symb:auto:mb09c463c" acronym-form="singular+short"} точными конечными рядами Тейлора и Ньютона без остаточного члена:

        <a id="eq:taylor-newton-quad"></a><a id="eq:taylor-newton-cubic"></a>

        $$
        \begin{aligned}
         2\,f_2(x+h) &= 2\,f_2(x) + 2h\,Df_2(x) + h(h-1)\,D^2f_2(x), \\
         6\,f_3(x+h) &= 6\,f_3(x) + 6h\,Df_3(x) + 3h(h-1)\,D^2f_3(x) + h(h-1)(h-2)\,D^3f_3(x), \end{aligned} \tag{38}
        $$

        и задаёт замкнутую проективную формулу [symb:auto:md1854cae]{acronym-label="symb:auto:md1854cae" acronym-form="singular+short"}-й производной отношения [symb:auto:m833dad88]{acronym-label="symb:auto:m833dad88" acronym-form="singular+short"} во всех порядках [symb:auto:mefbed630]{acronym-label="symb:auto:mefbed630" acronym-form="singular+short"} (`thm38`, `thm39`), где для однородного знаменателя Вейерштрасса [symb:auto:ma308610e]{acronym-label="symb:auto:ma308610e" acronym-form="singular+short"} безусловно (для всех [symb:auto:mefbed630]{acronym-label="symb:auto:mefbed630" acronym-form="singular+short"} и [symb:auto:mc8b1914a]{acronym-label="symb:auto:mc8b1914a" acronym-form="singular+short"}) выполняется [symb:auto:maaaccc87]{acronym-label="symb:auto:maaaccc87" acronym-form="singular+short"} и [symb:auto:mc3fc98b9]{acronym-label="symb:auto:mc3fc98b9" acronym-form="singular+short"}:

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

    На [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмазе [symb:auto:mdb721ce6]{acronym-label="symb:auto:mdb721ce6" acronym-form="singular+short"} числа [symb:auto:m32096c2e]{acronym-label="symb:auto:m32096c2e" acronym-form="singular+short"} и [symb:Scell]{acronym-label="symb:Scell" acronym-form="singular+short"} имеют либо одинаковые знаки (тогда [symb:auto:mbe36ecf0]{acronym-label="symb:auto:mbe36ecf0" acronym-form="singular+short"}), либо противоположные знаки (тогда [symb:auto:mffbd9459]{acronym-label="symb:auto:mffbd9459" acronym-form="singular+short"}). В обоих случаях одно из слагаемых [symb:auto:m1590fd8c]{acronym-label="symb:auto:m1590fd8c" acronym-form="singular+short"} или [symb:auto:m1d23682b]{acronym-label="symb:auto:m1d23682b" acronym-form="singular+short"} равно [symb:auto:m1c839c5c]{acronym-label="symb:auto:m1c839c5c" acronym-form="singular+short"}, а второе неотрицательно как квадрат целого числа. Это даёт [(23)](#eq:diamond-norm-positivity) и [(23)](#eq:weierstrass-denom-pos). Равенство [(24)](#eq:brahmagupta-no-zero-divisors) есть тождество Брахмагупты–Фибоначчи; поскольку произведение двух целых чисел [symb:auto:ma84fb49b]{acronym-label="symb:auto:ma84fb49b" acronym-form="singular+short"} также [symb:auto:ma84fb49b]{acronym-label="symb:auto:ma84fb49b" acronym-form="singular+short"}, произведение двух точек алмаза никогда не обращается в нуль.

    Пункты (ii)–(iii). Коммутативность, ассоциативность и дистрибутивность операций [(25)](#eq:gauss-field-add)–[(25)](#eq:gauss-field-mul) и [(28)](#eq:sqrt2-field-add)–[(28)](#eq:sqrt2-field-mul), а также мультипликативность нормы Пелля [(29)](#eq:pell-norm-mult) проверяются прямым раскрытием скобок в кольце многочленов над [symb:auto:Z]{acronym-label="symb:auto:Z" acronym-form="singular+short"}. Вычислим произведение в левой части [(27)](#eq:gauss-field-inverse) по правилу [(25)](#eq:gauss-field-mul):

    $$
    \begin{aligned}
     (X, Y, R) \otimes \bigl(RX,\; -RY,\; X^2 + Y^2\bigr)
     &= \bigl(X(RX) - Y(-RY),\; X(-RY) + Y(RX),\; R(X^2 + Y^2)\bigr) \\
     &= \bigl(R(X^2 + Y^2),\; 0,\; R(X^2 + Y^2)\bigr).
    \end{aligned}
    $$

    Так как первая и третья компоненты совпадают и равны [symb:auto:m622dbf0f]{acronym-label="symb:auto:m622dbf0f" acronym-form="singular+short"}, полученная тройка проективно эквивалентна единице [symb:auto:m26aecf95]{acronym-label="symb:auto:m26aecf95" acronym-form="singular+short"}. Аналогично по правилу [(28)](#eq:sqrt2-field-mul) в поле [symb:Qsqrtm]{acronym-label="symb:Qsqrtm" acronym-form="singular+short"} при любом [symb:auto:md383c67a]{acronym-label="symb:auto:md383c67a" acronym-form="singular+short"} имеем:

    $$
    \begin{aligned}
     (a, b, D) \otimes_{\sqrt{m}} \bigl(Da,\; -Db,\; a^2 - m\,b^2\bigr)
     &= \bigl(a(Da) + m\,b(-Db),\; a(-Db) + b(Da),\; D(a^2 - m\,b^2)\bigr) \\
     &= \bigl(D(a^2 - m\,b^2),\; 0,\; D(a^2 - m\,b^2)\bigr) \;\sim\; (1, 0, 1).
    \end{aligned}
    $$

    Для элемента [symb:auto:maf5b86cd]{acronym-label="symb:auto:maf5b86cd" acronym-form="singular+short"} в [symb:auto:maf697637]{acronym-label="symb:auto:maf697637" acronym-form="singular+short"} при [symb:auto:m5487066a]{acronym-label="symb:auto:m5487066a" acronym-form="singular+short"} прямое перемножение по закону [symb:auto:m1fdc6b14]{acronym-label="symb:auto:m1fdc6b14" acronym-form="singular+short"} даёт [symb:auto:m8ef9d175]{acronym-label="symb:auto:m8ef9d175" acronym-form="singular+short"} — с учётом [symb:auto:mf53975a3]{acronym-label="symb:auto:mf53975a3" acronym-form="singular+short"} в мнимой части получаем [symb:auto:m1672ee64]{acronym-label="symb:auto:m1672ee64" acronym-form="singular+short"}, откуда последовательным возведением в квадрат следуют [(32)](#eq:zeta8-pow4)–[(32)](#eq:zeta8-norm).

    Пункт (iv). Прибавляя и вычитая слагаемое [symb:auto:m9a702e37]{acronym-label="symb:auto:m9a702e37" acronym-form="singular+short"} в определении разности произведения, получаем правило Лейбница [(33)](#eq:deriv-leibniz):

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

    При вычитании [symb:auto:m3ef6f3a5]{acronym-label="symb:auto:m3ef6f3a5" acronym-form="singular+short"} из [symb:auto:m27f86511]{acronym-label="symb:auto:m27f86511" acronym-form="singular+short"} в [(34)](#eq:cascade-action-def) краевые слагаемые [symb:auto:mdcf2add1]{acronym-label="symb:auto:mdcf2add1" acronym-form="singular+short"} и [symb:auto:mfb5c2aa3]{acronym-label="symb:auto:mfb5c2aa3" acronym-form="singular+short"} взаимно уничтожаются, оставляя

    $$
    \delta\mathcal{S} \;=\; Q_2 P_1 (D_w' - D_w) \;=\; P_1\,(D_w' - D_w)\,Q_2,
    $$

    что доказывает [(35)](#eq:variational-euler-lagrange).

    Пункт (v). Закон композиции [(37)](#eq:field-deriv-composition) доказывается индукцией по [symb:auto:m4611f438]{acronym-label="symb:auto:m4611f438" acronym-form="singular+short"}: при [symb:auto:m35e72e57]{acronym-label="symb:auto:m35e72e57" acronym-form="singular+short"} обе части равны [symb:auto:m40e2e008]{acronym-label="symb:auto:m40e2e008" acronym-form="singular+short"}, а шаг индукции [symb:auto:m9c839cc3]{acronym-label="symb:auto:m9c839cc3" acronym-form="singular+short"} следует из [(36)](#eq:field-deriv-n-def). Для квадратичного многочлена [symb:auto:md7a09120]{acronym-label="symb:auto:md7a09120" acronym-form="singular+short"} прямым вычислением находим:

    $$
    \begin{aligned}
     (Df_2)(x) &= 2c_2 x + c_2 + c_1, \\
     (D^2 f_2)(x) &= 2c_2 \;=\; \mathrm{const}, \\
     (D^3 f_2)(x) &= 2c_2 - 2c_2 \;=\; 0,
    \end{aligned}
    $$

    откуда по [(37)](#eq:field-deriv-composition) [symb:auto:me0cc5bcd]{acronym-label="symb:auto:me0cc5bcd" acronym-form="singular+short"} при всех [symb:auto:mdcef43dc]{acronym-label="symb:auto:mdcef43dc" acronym-form="singular+short"}. Аналогично для кубического многочлена [symb:auto:mf4438a82]{acronym-label="symb:auto:mf4438a82" acronym-form="singular+short"} имеем [symb:auto:md27d52f6]{acronym-label="symb:auto:md27d52f6" acronym-form="singular+short"} и [symb:auto:medfe8878]{acronym-label="symb:auto:medfe8878" acronym-form="singular+short"}, а подстановка выражений для [symb:auto:m4c881856]{acronym-label="symb:auto:m4c881856" acronym-form="singular+short"}, [symb:auto:md7121b03]{acronym-label="symb:auto:md7121b03" acronym-form="singular+short"} и [symb:auto:mae89853b]{acronym-label="symb:auto:mae89853b" acronym-form="singular+short"} в правую часть [(38)](#eq:taylor-newton-cubic) даёт тождественно [symb:auto:m16fa0b9d]{acronym-label="symb:auto:m16fa0b9d" acronym-form="singular+short"}. Наконец, индукцией по [symb:auto:mefbed630]{acronym-label="symb:auto:mefbed630" acronym-form="singular+short"} проверим тождество сдвига знаменателя [(40)](#eq:quotient-denom-shift): при [symb:auto:m4f7d8138]{acronym-label="symb:auto:m4f7d8138" acronym-form="singular+short"} обе части равны [symb:auto:mf99ea47e]{acronym-label="symb:auto:mf99ea47e" acronym-form="singular+short"}, а при переходе [symb:auto:m7d3143aa]{acronym-label="symb:auto:m7d3143aa" acronym-form="singular+short"} имеем

    $$
    \begin{aligned}
     G_{n+1}(x+1)\,g(x) &= \bigl(g(x+n+2)\,G_n(x+1)\bigr)\,g(x) \\
     &= g(x+n+2)\,\bigl(G_n(x+1)\,g(x)\bigr) \\
     &= g(x+n+2)\,G_{n+1}(x) \;=\; G_{n+2}(x).
    \end{aligned}
    $$

    Умножая числитель прямой разности дробей [symb:auto:mb888ed89]{acronym-label="symb:auto:mb888ed89" acronym-form="singular+short"} на [symb:auto:m65405422]{acronym-label="symb:auto:m65405422" acronym-form="singular+short"} и подставляя [symb:auto:ma7e05dd3]{acronym-label="symb:auto:ma7e05dd3" acronym-form="singular+short"}, выносим общий множитель [symb:auto:md160eec6]{acronym-label="symb:auto:md160eec6" acronym-form="singular+short"}:

    $$
    \begin{aligned}
     \bigl(N_n(x+1)\,G_n(x) - N_n(x)\,G_n(x+1)\bigr)\,g(x)
     &= N_n(x+1)\,g(x)\,G_n(x) - N_n(x)\,\bigl(G_n(x+1)\,g(x)\bigr) \\
     &= \bigl(N_n(x+1)\,g(x) - N_n(x)\,g(x+n+1)\bigr)\,G_n(x) \\
     &= N_{n+1}(x)\,G_n(x),
    \end{aligned}
    $$

    что доказывает [(40)](#eq:quotient-deriv-step-cancel), а при [symb:auto:m01f99bc4]{acronym-label="symb:auto:m01f99bc4" acronym-form="singular+short"} индукция по [symb:auto:mefbed630]{acronym-label="symb:auto:mefbed630" acronym-form="singular+short"} даёт [(39)](#eq:c-infinity-denom-pos). ◻

## Замкнутое вычисление дискретных кольцевых сумм (интегралов) типа Френеля, Якоби, Дирихле, Парсеваля и Бесселя {#sec:integrals-archimedes}

В континуальной дифференциальной дифференциальном расширении Лиувилля несобственные интегралы дифракции Френеля, эллиптические интегралы, интегральный синус Дирихле и интегралы Бесселя не выражаются в элементарных функциях. На конечном фазовом кольце [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"} их дискретные кольцевые аналоги (конечные суммы Римана по полному периоду или квадранту кольца) вычисляются в замкнутом целочисленном виде с помощью двух операторов:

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

    которое порождает элементарный круговой базис Лиувилля при нулевом ускорении ([symb:auto:meb1c7638]{acronym-label="symb:auto:meb1c7638" acronym-form="singular+short"}) и квадратично-фазовый базис типа Френеля и Эйри при постоянном ненулевом ускорении ([symb:auto:m49a48273]{acronym-label="symb:auto:m49a48273" acronym-form="singular+short"}).

2.  На двух сцепленных кольцах при лемнискатическом модуле Гаусса [symb:auto:m1975a0b4]{acronym-label="symb:auto:m1975a0b4" acronym-form="singular+short"} ([symb:auto:m11750d08]{acronym-label="symb:auto:m11750d08" acronym-form="singular+short"}) дискретная триада типа Якоби определяется равенствами:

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

где [symb:auto:m5eb07679]{acronym-label="symb:auto:m5eb07679" acronym-form="singular+short"} обозначает целочисленное деление с усечением к нулю.

<a id="thm:main-2"></a>
!!! note "Теорема 7 (Инварианты дискретной лемнискатической триады типа Якоби и параметрические)"

    Для всех [symb:auto:m34062d96]{acronym-label="symb:auto:m34062d96" acronym-form="singular+short"} и любого горизонта суммирования [symb:auto:m4ebead84]{acronym-label="symb:auto:m4ebead84" acronym-form="singular+short"} дискретная триада типа Якоби [(43)](#eq:jacobi-sn)–[(43)](#eq:jacobi-dn) на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} удовлетворяет поточечным законам сохранения:

    <a id="eq:jacobi-inv-1"></a><a id="eq:jacobi-inv-2"></a>

    $$
    \begin{aligned}
     |\mathrm{sn}_Q(\varphi)| + |\mathrm{cn}_Q(\varphi)| &= m + (Q - m) \;\equiv\; Q, \\
     2\,\mathrm{dn}_Q(\varphi) + |\mathrm{sn}_Q(\varphi)| &= (2Q - m) + m \;\equiv\; 2Q, \end{aligned} \tag{45}
    $$

    интегральным тождествам на произвольном интервале длины [symb:auto:m4ebead84]{acronym-label="symb:auto:m4ebead84" acronym-form="singular+short"}:

    <a id="eq:jacobi-int-1"></a><a id="eq:jacobi-int-2"></a>

    $$
    \begin{aligned}
     \sum_{\varphi=0}^{L-1}\bigl(|\mathrm{sn}_Q(\varphi)| + |\mathrm{cn}_Q(\varphi)|\bigr) &= L\,Q, \\
     \sum_{\varphi=0}^{L-1}\bigl(2\,\mathrm{dn}_Q(\varphi) + |\mathrm{sn}_Q(\varphi)|\bigr) &= 2\,L\,Q, \end{aligned} \tag{46}
    $$

    и замкнутым формулам при [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} ([symb:auto:mcc4f6340]{acronym-label="symb:auto:mcc4f6340" acronym-form="singular+short"}):

    <a id="eq:parametric-elliptic-full"></a><a id="eq:parametric-elliptic-quad"></a>

    $$
    \begin{aligned}
     k_{\mathrm{turns}}\,\mathcal{I}_{\mathrm{ell}}(3;\, a, b) &= 32\,768\,k_{\mathrm{turns}}(a + b), \\
     \sum_{\varphi=0}^{127}\bigl(a\,\mathcal{C}_3(\varphi) + b\,\mathcal{S}_3(\varphi)\bigr) &= 8256\,a + 8128\,b. \end{aligned} \tag{47}
    $$

???+ success "Доказательство"

    Равенства [(45)](#eq:jacobi-inv-1) и [(45)](#eq:jacobi-inv-2) получаются прямой подстановкой локальных проекций [symb:auto:m9263b08d]{acronym-label="symb:auto:m9263b08d" acronym-form="singular+short"}, [symb:auto:mfa8b7631]{acronym-label="symb:auto:mfa8b7631" acronym-form="singular+short"} и [symb:auto:m223aff6a]{acronym-label="symb:auto:m223aff6a" acronym-form="singular+short"}. Поскольку правые части [(45)](#eq:jacobi-inv-1) и [(45)](#eq:jacobi-inv-2) постоянны по фазе, вынесение константы за знак суммы по Теореме [Теорема 2](#thm:main-1)(iv) [(17)](#eq:constant-extraction) даёт [(46)](#eq:jacobi-int-1) и [(46)](#eq:jacobi-int-2). На полном кольце [symb:auto:m4c7607ff]{acronym-label="symb:auto:m4c7607ff" acronym-form="singular+short"} каждая из норм [symb:auto:ma7f13d1d]{acronym-label="symb:auto:ma7f13d1d" acronym-form="singular+short"} и [symb:auto:m69e1c442]{acronym-label="symb:auto:m69e1c442" acronym-form="singular+short"} равна сумме двух положительных полуволн [(21)](#eq:half-wave-area):

    $$
    \sum_{\varphi=0}^{511} |\mathcal{C}_3(\varphi)| \;=\; \sum_{\varphi=0}^{511} |\mathcal{S}_3(\varphi)| \;=\; 2\,Q_\square(3)^2 \;=\; 2\times 128^2 \;=\; 32\,768,
    $$

    что по линейности даёт [(47)](#eq:parametric-elliptic-full). На первом квадранте [symb:auto:mb147d4bc]{acronym-label="symb:auto:mb147d4bc" acronym-form="singular+short"} имеем [symb:auto:m571d7d29]{acronym-label="symb:auto:m571d7d29" acronym-form="singular+short"} и [symb:auto:mf80e83eb]{acronym-label="symb:auto:mf80e83eb" acronym-form="singular+short"}, откуда по формуле арифметической прогрессии:

    $$
    \begin{aligned}
     \sum_{m=0}^{127} \mathcal{C}_3(m) &= \sum_{m=0}^{127} (128 - m) \;=\; \frac{128\cdot 129}{2} \;=\; 8256, \\
     \sum_{m=0}^{127} \mathcal{S}_3(m) &= \sum_{m=0}^{127} m \;=\; \frac{127\cdot 128}{2} \;=\; 8128,
    \end{aligned}
    $$

    что доказывает [(47)](#eq:parametric-elliptic-quad). ◻

<a id="thm:main-2b"></a>
!!! note "Теорема 8 (Замкнутые дискретные кольцевые суммы типа Френеля, Дирихле, Парсеваля и Бесселя)"

    При [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} для любых [symb:auto:md4a045fb]{acronym-label="symb:auto:md4a045fb" acronym-form="singular+short"} дискретные кольцевые суммы [(44)](#eq:def-fresnel-c)–[(44)](#eq:def-bessel) принимают следующие точные значения:

    1.  **Кольцевые суммы с квадратичной фазой типа Френеля:**

        <a id="eq:fresnel-closed"></a>

        $$
        \sum_{\varphi=0}^{511} c_{\mathrm{sq}}\,\mathcal{C}_3(\varphi^2) \;=\; \sum_{\varphi=0}^{511} c_{\mathrm{sq}}\,\mathcal{S}_3(\varphi^2) \;=\; 2048\,c_{\mathrm{sq}}, \tag{48}
        $$

        где вся ненулевая сумма сосредоточена на 32 точках биссектрисы стационарной фазы [symb:auto:m4f50f899]{acronym-label="symb:auto:m4f50f899" acronym-form="singular+short"}.

    2.  **Ортогональность гармоник, дискретная сумма типа Дирихле и разложение Парсеваля для произвольного [symb:auto:mc3156e00]{acronym-label="symb:auto:mc3156e00" acronym-form="singular+short"} (`thm2`, `thm39`):** проекции косинуса и синуса строго ортогональны на полном периоде кольца, сумма Дирихле постоянна на втором квадранте, а сумма энергии Парсеваля для любого четверть-периода [symb:auto:mf5d19957]{acronym-label="symb:auto:mf5d19957" acronym-form="singular+short"} раскладывается на главный континуальный член [symb:auto:m32c9074c]{acronym-label="symb:auto:m32c9074c" acronym-form="singular+short"} и точную дискретную поправку в формуле Эйлера–Маклорена [symb:auto:m775f075d]{acronym-label="symb:auto:m775f075d" acronym-form="singular+short"}:

        <a id="eq:ortho-cs-zero"></a><a id="eq:dirichlet-closed"></a><a id="eq:parseval-general-q"></a><a id="eq:parseval-closed"></a>

        $$
        \begin{aligned}
         \sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\,\mathcal{S}_3(\varphi) &= 0, \\
         \mathrm{Si}_3(128) &= \mathrm{Si}_3(256) \;=\; 128, \\
         6\,\mathcal{I}_{\mathrm{Parseval}}(Q) &= 4Q\,(2Q^2 + 1) \;=\; 8Q^3 + 4Q, \\
         6\,k_{\mathrm{turns}}\,\mathcal{I}_{\mathrm{Parseval}}(3) &= k_{\mathrm{turns}}\,N_{\mathrm{ring}}(3)\bigl(2\,Q_\square(3)^2 + 1\bigr) \;=\; 16\,777\,728\,k_{\mathrm{turns}}, \end{aligned} \tag{49}
        $$

        откуда при [symb:auto:md9e2ad87]{acronym-label="symb:auto:md9e2ad87" acronym-form="singular+short"} получаем [symb:auto:m349ce9bf]{acronym-label="symb:auto:m349ce9bf" acronym-form="singular+short"}.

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

    Пункт (i). Разобьём 512 вычетов [symb:auto:m45161c18]{acronym-label="symb:auto:m45161c18" acronym-form="singular+short"} по степени делимости на 2:

    -   Для нечётных [symb:auto:me5d6861d]{acronym-label="symb:auto:me5d6861d" acronym-form="singular+short"} (256 точек) и чётных [symb:auto:m64ca7f88]{acronym-label="symb:auto:m64ca7f88" acronym-form="singular+short"} (192 точки) сдвиг аргумента на +128 или +64 смещает квадратичную фазу [symb:auto:m923b521a]{acronym-label="symb:auto:m923b521a" acronym-form="singular+short"} ровно на полупериод +256. По тождеству Эйлера [(15)](#eq:rotator-euler-identity) эти 448 слагаемых попарно сокращаются в нуль:

        $$
        \mathcal{E}_3(\psi + 256) + \mathcal{E}_3(\psi) \;=\; (0,\, 0).
        $$

    -   Для [symb:auto:mef97494f]{acronym-label="symb:auto:mef97494f" acronym-form="singular+short"} (32 точки вида [symb:auto:m987e89d3]{acronym-label="symb:auto:m987e89d3" acronym-form="singular+short"}) квадрат делится на 256, причём 16 точек с чётным [symb:auto:m13fbd79c]{acronym-label="symb:auto:m13fbd79c" acronym-form="singular+short"} дают [symb:auto:meb176b25]{acronym-label="symb:auto:meb176b25" acronym-form="singular+short"} ([symb:auto:m3ceb374b]{acronym-label="symb:auto:m3ceb374b" acronym-form="singular+short"}), а 16 точек с нечётным [symb:auto:m13fbd79c]{acronym-label="symb:auto:m13fbd79c" acronym-form="singular+short"} дают [symb:auto:me94074d5]{acronym-label="symb:auto:me94074d5" acronym-form="singular+short"} ([symb:auto:m3cbd7114]{acronym-label="symb:auto:m3cbd7114" acronym-form="singular+short"}), так что их сумма также равна нулю.

    -   Для оставшихся 32 точек [symb:auto:m3856e37c]{acronym-label="symb:auto:m3856e37c" acronym-form="singular+short"}, имеющих вид [symb:auto:m54bb5dee]{acronym-label="symb:auto:m54bb5dee" acronym-form="singular+short"} при [symb:auto:m40bc58d5]{acronym-label="symb:auto:m40bc58d5" acronym-form="singular+short"}, квадрат равен

        $$
        \varphi^2 \;=\; 64\,(2k + 1)^2 \;=\; 64\,\bigl(8\,\tfrac{k(k+1)}{2} + 1\bigr) \;\equiv\; 64 \pmod{512}.
        $$

        Все эти 32 точки попадают в неподвижную биссектрису стационарной фазы [symb:auto:m4f50f899]{acronym-label="symb:auto:m4f50f899" acronym-form="singular+short"}, где [symb:auto:me874f0d5]{acronym-label="symb:auto:me874f0d5" acronym-form="singular+short"}, что даёт

        $$
        \mathcal{C}_{\mathrm{Fresnel}}(3) \;=\; \mathcal{S}_{\mathrm{Fresnel}}(3) \;=\; 32 \times 64 \;=\; 2048.
        $$

    Умножение на константу [symb:auto:m463189ac]{acronym-label="symb:auto:m463189ac" acronym-form="singular+short"} по [(17)](#eq:linear-factor-extraction) даёт [(48)](#eq:fresnel-closed).

    Пункт (ii). Поскольку [symb:auto:mccbb5750]{acronym-label="symb:auto:mccbb5750" acronym-form="singular+short"} чётен, а [symb:auto:md836d95b]{acronym-label="symb:auto:md836d95b" acronym-form="singular+short"} нечётен (а на полюсах [symb:auto:m741c0a4f]{acronym-label="symb:auto:m741c0a4f" acronym-form="singular+short"} и [symb:auto:m4a75c0a0]{acronym-label="symb:auto:m4a75c0a0" acronym-form="singular+short"} произведение [symb:auto:m5c0027d3]{acronym-label="symb:auto:m5c0027d3" acronym-form="singular+short"} равно нулю), попарное сложение точек [symb:varphi]{acronym-label="symb:varphi" acronym-form="singular+short"} и [symb:auto:m97fb2083]{acronym-label="symb:auto:m97fb2083" acronym-form="singular+short"} даёт [(49)](#eq:ortho-cs-zero). На первом квадранте [symb:auto:mddfacaee]{acronym-label="symb:auto:mddfacaee" acronym-form="singular+short"} выполняется [symb:auto:m60ed98fb]{acronym-label="symb:auto:m60ed98fb" acronym-form="singular+short"}, поэтому [symb:auto:m4c785ed0]{acronym-label="symb:auto:m4c785ed0" acronym-form="singular+short"} и

    $$
    \mathrm{Si}_3(128) \;=\; \sum_{\varphi=1}^{128} 1 \;=\; 128.
    $$

    На втором квадранте [symb:auto:mc67d6df6]{acronym-label="symb:auto:mc67d6df6" acronym-form="singular+short"} имеем [symb:auto:mead7188f]{acronym-label="symb:auto:mead7188f" acronym-form="singular+short"}, поэтому целочисленное частное с усечением к нулю равно [symb:auto:mb8ef390e]{acronym-label="symb:auto:mb8ef390e" acronym-form="singular+short"}, откуда [symb:auto:mb9a8ae3c]{acronym-label="symb:auto:mb9a8ae3c" acronym-form="singular+short"}, что доказывает [(49)](#eq:dirichlet-closed).

    Для суммы Парсеваля [(44)](#eq:def-parseval) при произвольном четверть-периоде [symb:auto:mb825b270]{acronym-label="symb:auto:mb825b270" acronym-form="singular+short"} сумма квадратов по четырём квадрантам длины [symb:auto:mc3156e00]{acronym-label="symb:auto:mc3156e00" acronym-form="singular+short"} состоит из двух пиков [symb:auto:m5492734c]{acronym-label="symb:auto:m5492734c" acronym-form="singular+short"} и четырёх сумм квадратов от 1 до [symb:auto:m0dd2a5a7]{acronym-label="symb:auto:m0dd2a5a7" acronym-form="singular+short"}:

    $$
    \mathcal{I}_{\mathrm{Parseval}}(Q) \;=\; 2\,Q^2 + 4\sum_{m=1}^{Q-1} m^2 \;=\; 2\,Q^2 + \frac{4(Q - 1)Q(2Q - 1)}{6} \;=\; \frac{4Q(2Q^2 + 1)}{6},
    $$

    откуда [symb:auto:m1c68696d]{acronym-label="symb:auto:m1c68696d" acronym-form="singular+short"}, что доказывает [(49)](#eq:parseval-general-q) (где [symb:auto:m7b66bf29]{acronym-label="symb:auto:m7b66bf29" acronym-form="singular+short"} есть континуальный интеграл [symb:auto:m143506e6]{acronym-label="symb:auto:m143506e6" acronym-form="singular+short"}, а [symb:auto:m775f075d]{acronym-label="symb:auto:m775f075d" acronym-form="singular+short"} — точный дискретный остаток трапеций). Подстановка [symb:auto:mf80a3bc9]{acronym-label="symb:auto:mf80a3bc9" acronym-form="singular+short"} ([symb:auto:ma5afb945]{acronym-label="symb:auto:ma5afb945" acronym-form="singular+short"}, [symb:auto:m877c8d75]{acronym-label="symb:auto:m877c8d75" acronym-form="singular+short"}) даёт [(49)](#eq:parseval-closed).

    Пункт (iii). При [symb:auto:m1ab74059]{acronym-label="symb:auto:m1ab74059" acronym-form="singular+short"} имеем [symb:auto:mf4bdf281]{acronym-label="symb:auto:mf4bdf281" acronym-form="singular+short"} во всех 512 точках, откуда [symb:auto:m938ce39f]{acronym-label="symb:auto:m938ce39f" acronym-form="singular+short"}. При [symb:auto:m8f0dfd2f]{acronym-label="symb:auto:m8f0dfd2f" acronym-form="singular+short"}, поскольку [symb:auto:m0524f290]{acronym-label="symb:auto:m0524f290" acronym-form="singular+short"}, имеем [symb:auto:m41bcedeb]{acronym-label="symb:auto:m41bcedeb" acronym-form="singular+short"}, сумма которого по кольцу равна [symb:auto:m27ba5739]{acronym-label="symb:auto:m27ba5739" acronym-form="singular+short"}. При [symb:auto:mc53c691b]{acronym-label="symb:auto:mc53c691b" acronym-form="singular+short"}, когда [symb:varphi]{acronym-label="symb:varphi" acronym-form="singular+short"} пробегает каждый квадрант длины 128, величина [symb:auto:m4f26528c]{acronym-label="symb:auto:m4f26528c" acronym-form="singular+short"} с постоянным шагом [symb:auto:m5105fa1c]{acronym-label="symb:auto:m5105fa1c" acronym-form="singular+short"} пробегает полный период 512, на котором сумма [symb:C3]{acronym-label="symb:C3" acronym-form="singular+short"} равна нулю по [(21)](#eq:full-turn-zero). Это доказывает [(50)](#eq:bessel-k0)–[(50)](#eq:bessel-k4). ◻

## Многомерная кубатура Римана на оболочках [symb:O2_d]{acronym-label="symb:O2_d" acronym-form="singular+short"} при произвольном [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} и рациональные вилки для [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"} {#sec:continuum-emergence}

<a id="rem:q-sqrt2-cuboctahedron-closure"></a>
!!! tip "Замечание 9 (Замкнутость связки [symb:auto:maf525514]{acronym-label='symb:auto:maf525514' acronym-form='singular+short'} при произвольной размерности [symb:auto:m61730f21]{acronym-label='symb:auto:m61730f21' acronym-form='singular+short'} и проекция на единичную сферу [symb:auto:m07c83d51]{acronym-label='symb:auto:m07c83d51' acronym-form='singular+short'})"

    В произвольной размерности [symb:auto:m61730f21]{acronym-label="symb:auto:m61730f21" acronym-form="singular+short"} каждая вершина [symb:auto:m635a40eb]{acronym-label="symb:auto:m635a40eb" acronym-form="singular+short"} удовлетворяет равенству [symb:auto:m5d52be09]{acronym-label="symb:auto:m5d52be09" acronym-form="singular+short"} и лежит на евклидовой сфере радиуса [symb:auto:mc96f7ffe]{acronym-label="symb:auto:mc96f7ffe" acronym-form="singular+short"} (при [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"}, [symb:auto:m5487066a]{acronym-label="symb:auto:m5487066a" acronym-form="singular+short"} оболочка [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} есть 12-вершинный кубооктаэдр радиуса [symb:auto:mbfe16f27]{acronym-label="symb:auto:mbfe16f27" acronym-form="singular+short"}). В однородной проективной арифметике поля [symb:Qsqrtm]{acronym-label="symb:Qsqrtm" acronym-form="singular+short"} из Теоремы [Теорема 6](#thm:main-34-field)(iii) (`thm39`) радиальная проекция вершины [symb:auto:mf804261f]{acronym-label="symb:auto:mf804261f" acronym-form="singular+short"} на единичную сферу [symb:auto:m07c83d51]{acronym-label="symb:auto:m07c83d51" acronym-form="singular+short"} записывается без выхода в [symb:auto:R]{acronym-label="symb:auto:R" acronym-form="singular+short"} целочисленными тройками [symb:auto:md8838daa]{acronym-label="symb:auto:md8838daa" acronym-form="singular+short"}, представляющими [symb:auto:mc0d660ea]{acronym-label="symb:auto:mc0d660ea" acronym-form="singular+short"}:

    <a id="eq:unit-sphere-sqrt2-triple"></a>

    $$
    \hat{e}_i \;=\; \frac{e_i}{\sqrt{m}} \;=\; \frac{0 + e_i\sqrt{m}}{m} \;\longleftrightarrow\; (0,\, e_i,\, m) \;\in\; \mathbb{Z}^3
     \qquad (i = 1, \dots, d). \tag{51}
    $$

    Возведение каждой компоненты в квадрат по правилу умножения [(28)](#eq:sqrt2-field-mul) в поле [symb:Qsqrtm]{acronym-label="symb:Qsqrtm" acronym-form="singular+short"} даёт

    <a id="eq:unit-sphere-sqrt2-square"></a>

    $$
    (0,\, e_i,\, m) \otimes_{\sqrt{m}} (0,\, e_i,\, m) \;=\; \bigl(0\cdot 0 + m\,e_i^2,\; 0\cdot e_i + e_i\cdot 0,\; m\cdot m\bigr) \;=\; \bigl(m\,e_i^2,\; 0,\; m^2\bigr), \tag{52}
    $$

    откуда сумма квадратов всех [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} направляющих косинусов при общем знаменателе [symb:auto:m0188da31]{acronym-label="symb:auto:m0188da31" acronym-form="singular+short"} тождественно равна проективной единице на [symb:auto:m07c83d51]{acronym-label="symb:auto:m07c83d51" acronym-form="singular+short"} при любой размерности [symb:auto:m61730f21]{acronym-label="symb:auto:m61730f21" acronym-form="singular+short"}:

    <a id="eq:unit-sphere-sqrt2-norm1"></a>

    $$
    \biggl(m\sum_{i=1}^{d} e_i^2,\; 0,\; m^2\biggr) \;=\; (m^2,\; 0,\; m^2) \;\sim\; (1,\; 0,\; 1). \tag{53}
    $$

    Аналогично на 2-координатной оболочке [symb:auto:m899fb917]{acronym-label="symb:auto:m899fb917" acronym-form="singular+short"} из [symb:auto:m44c73b3f]{acronym-label="symb:auto:m44c73b3f" acronym-form="singular+short"} вершин сечение вдоль любой оси [symb:auto:mb44e6425]{acronym-label="symb:auto:mb44e6425" acronym-form="singular+short"} при произвольном [symb:auto:m61730f21]{acronym-label="symb:auto:m61730f21" acronym-form="singular+short"} образует три пояса размеров

    <a id="eq:belt-sizes-general-d"></a>

    $$
    \bigl(|Z_{-1}(d)|,\; |Z_0(d)|,\; |Z_{+1}(d)|\bigr) \;=\; \bigl(2(d-1),\; 2(d-1)(d-2),\; 2(d-1)\bigr), \tag{54}
    $$

    сумма которых равна [symb:auto:m6ffef147]{acronym-label="symb:auto:m6ffef147" acronym-form="singular+short"}, а при добавлении к началу координат [symb:auto:m476cbd26]{acronym-label="symb:auto:m476cbd26" acronym-form="singular+short"} центрального веса [symb:auto:mbc36249f]{acronym-label="symb:auto:mbc36249f" acronym-form="singular+short"} послойные веса вдоль любой оси собираются в точные параболические веса Симпсона при любой размерности [symb:auto:m61730f21]{acronym-label="symb:auto:m61730f21" acronym-form="singular+short"} (`thm39`):

    <a id="eq:simpson-weights-general-d"></a>

    $$
    \bigl(2(d-1),\; 2(d-1)(d-2) + 2(d-1)(6-d),\; 2(d-1)\bigr) \;=\; \bigl(2(d-1),\; 8(d-1),\; 2(d-1)\bigr) \;=\; 2(d-1)\times(1,\, 4,\, 1) \tag{55}
    $$

    суммарного веса [symb:auto:mda4d1a4a]{acronym-label="symb:auto:mda4d1a4a" acronym-form="singular+short"}. При [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} пояса [(54)](#eq:belt-sizes-general-d) становятся равновеликими [symb:auto:m8d91599a]{acronym-label="symb:auto:m8d91599a" acronym-form="singular+short"}, а центральный вес [symb:auto:m384a8d44]{acronym-label="symb:auto:m384a8d44" acronym-form="singular+short"} совпадает с числом вершин [symb:auto:m675daa7c]{acronym-label="symb:auto:m675daa7c" acronym-form="singular+short"}.

Для любой трёхмерной функции [symb:auto:med58203a]{acronym-label="symb:auto:med58203a" acronym-form="singular+short"} определим 13-точечный кубатурный оператор «центр плюс оболочка» на кубооктаэдре [symb:O2_d]{acronym-label="symb:O2_d" acronym-form="singular+short"}, приписывающий началу координат [symb:auto:mf149ace2]{acronym-label="symb:auto:mf149ace2" acronym-form="singular+short"} вес [symb:auto:m48f67bb0]{acronym-label="symb:auto:m48f67bb0" acronym-form="singular+short"} наравне с суммой по 12 вершинам оболочки [symb:O2_d]{acronym-label="symb:O2_d" acronym-form="singular+short"}:

<a id="eq:cuboct-3d-integrator"></a>

$$
\mathcal{I}_{O_2(d)}(F) \;:=\; |V_{O_2}(d)|\cdot F(0, 0, 0) \;+\; \sum_{e \in O_2(d)} F(e_x, e_y, e_z). \tag{56}
$$

<a id="thm:main-3"></a>
!!! note "Теорема 10 (Равновеликое разбиение на пояса и функциональная 3D-кубатура на кубооктаэдре)"

    При [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} для любых функций [symb:auto:m7474e4fa]{acronym-label="symb:auto:m7474e4fa" acronym-form="singular+short"} произвольной степени и любых коэффициентов [symb:auto:mfdd6cd90]{acronym-label="symb:auto:mfdd6cd90" acronym-form="singular+short"} выполняются следующие утверждения:

    1.  **Равновеликое разбиение на пояса и веса Симпсона:** проекция 12 вершин кубооктаэдра [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} на любую координатную ось [symb:auto:m7eca3b6f]{acronym-label="symb:auto:m7eca3b6f" acronym-form="singular+short"} разбивает оболочку на три равновеликих пояса по 4 вершины

        <a id="eq:equizonal-444"></a>

        $$
        \bigl(|Z_{-1}|,\, |Z_0|,\, |Z_{+1}|\bigr) \;=\; (4,\, 4,\, 4), \tag{57}
        $$

        которые в сумме с центральным узлом веса 12 в операторе [(56)](#eq:cuboct-3d-integrator) образуют одномерные параболические веса Симпсона суммарного веса 24:

        <a id="eq:simpson-weights-4-16-4"></a>

        $$
        (4,\, 4 + 12,\, 4) \;=\; (4,\, 16,\, 4) \;=\; 4\times(1,\, 4,\, 1). \tag{58}
        $$

    2.  **Аддитивность и аннигиляция нечётных функций произвольного порядка:** функционал [symb:auto:m5c835e31]{acronym-label="symb:auto:m5c835e31" acronym-form="singular+short"} линеен и тождественно обнуляет любую центрально-нечётную и любую отражательно-нечётную функцию:

        <a id="eq:functional-additivity"></a><a id="eq:functional-central-odd"></a><a id="eq:functional-axis-odd"></a>

        $$
        \begin{aligned}
         \mathcal{I}_{O_2(3)}(F + G) &= \mathcal{I}_{O_2(3)}(F) + \mathcal{I}_{O_2(3)}(G), \\
         \mathcal{I}_{O_2(3)}\bigl(F(\mathbf{e}) - F(-\mathbf{e})\bigr) &= 0, \\
         \mathcal{I}_{O_2(3)}\bigl(F(e_x, e_y, e_z) - F(-e_x, e_y, e_z)\bigr) &= 0. \end{aligned} \tag{59}
        $$

    3.  **Точная трёхмерная кубатура Римана и законы изотропии 2-го и 4-го моментов:** на любой чётной квадратичной и биквадратной форме (с учётом [symb:auto:m6a9127f6]{acronym-label="symb:auto:m6a9127f6" acronym-form="singular+short"} на [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"}) оператор [(56)](#eq:cuboct-3d-integrator) равен

        <a id="eq:unified-even-cubature"></a>

        $$
        \mathcal{I}_{O_2(3)}\!\bigl(c_0 + c_x e_x^2 + c_y e_y^2 + c_z e_z^2 + c_{xy} e_x^2 e_y^2 + c_{xz} e_x^2 e_z^2 + c_{yz} e_y^2 e_z^2\bigr)
         \;=\; 24\,c_0 + 8(c_x + c_y + c_z) + 4(c_{xy} + c_{xz} + c_{yz}), \tag{60}
        $$

        воспроизводя точный трёхмерный континуальный интеграл Римана для любого кубического многочлена [symb:auto:m8a2f8005]{acronym-label="symb:auto:m8a2f8005" acronym-form="singular+short"}:

        <a id="eq:riemann-3d-exact"></a>

        $$
        \mathcal{I}_{O_2(3)}(P) \;=\; 3\iiint_{[-1,1]^3} P(x, y, z)\,\mathrm{d}x\,\mathrm{d}y\,\mathrm{d}z \;=\; 24\,c_0 + 8(c_x + c_y + c_z), \tag{61}
        $$

        а также сферическую изотропию второго момента и закон четвёртого момента для любого волнового вектора [symb:auto:mbd7a0712]{acronym-label="symb:auto:mbd7a0712" acronym-form="singular+short"}:

        <a id="eq:cuboct-isotropy-2"></a><a id="eq:cuboct-isotropy-4"></a>

        $$
        \begin{aligned}
         \sum_{e \in O_2(3)} (\mathbf{k}\cdot e)^2 &= 8\,|\mathbf{k}|^2, \\
         \sum_{e \in O_2(3)} (\mathbf{k}\cdot e)^4 &= 8\sum_{i=1}^3 k_i^4 + 24\sum_{1\le i<j\le 3} k_i^2 k_j^2 \;=\; 12\,|\mathbf{k}|^4 - 4\sum_{i=1}^3 k_i^4. \end{aligned} \tag{62}
        $$

???+ success "Доказательство"

    Докажем пункты (i)–(iii) последовательно.

    Пункт (i). Двенадцать вершин оболочки [symb:auto:mf4110a58]{acronym-label="symb:auto:mf4110a58" acronym-form="singular+short"} разбиваются по значению координаты [symb:auto:m7eca3b6f]{acronym-label="symb:auto:m7eca3b6f" acronym-form="singular+short"} на три непересекающихся слоя:

    $$
    \begin{aligned}
     Z_{-1} &= \bigl\{(-1, -1, 0),\; (-1, +1, 0),\; (-1, 0, -1),\; (-1, 0, +1)\bigr\}, \\
     Z_{0} &= \bigl\{(0, -1, -1),\; (0, -1, +1),\; (0, +1, -1),\; (0, +1, +1)\bigr\}, \\
     Z_{+1} &= \bigl\{(+1, -1, 0),\; (+1, +1, 0),\; (+1, 0, -1),\; (+1, 0, +1)\bigr\}.
    \end{aligned}
    $$

    Каждый слой содержит ровно 4 вершины, что даёт [(57)](#eq:equizonal-444). Прибавление веса начала координат [symb:auto:m675daa7c]{acronym-label="symb:auto:m675daa7c" acronym-form="singular+short"} к экваториальному слою [symb:auto:mb4e7808f]{acronym-label="symb:auto:mb4e7808f" acronym-form="singular+short"} даёт послойные веса [symb:auto:m9851fb16]{acronym-label="symb:auto:m9851fb16" acronym-form="singular+short"}, доказывая [(58)](#eq:simpson-weights-4-16-4).

    Пункт (ii). Линейность [(59)](#eq:functional-additivity) следует из почленного сложения конечных сумм в [(56)](#eq:cuboct-3d-integrator). Поскольку инверсия [symb:auto:m8bfbbe4b]{acronym-label="symb:auto:m8bfbbe4b" acronym-form="singular+short"} и отражение [symb:auto:m6782ecb0]{acronym-label="symb:auto:m6782ecb0" acronym-form="singular+short"} являются биекциями множества [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} на себя и оставляют начало координат [symb:auto:mf149ace2]{acronym-label="symb:auto:mf149ace2" acronym-form="singular+short"} неподвижным, суммы разностей [symb:auto:ma5e459e5]{acronym-label="symb:auto:ma5e459e5" acronym-form="singular+short"} и [symb:auto:ma9066496]{acronym-label="symb:auto:ma9066496" acronym-form="singular+short"} попарно сокращаются, давая [(59)](#eq:functional-central-odd) и [(59)](#eq:functional-axis-odd).

    Пункт (iii). Вычислим действие оператора [symb:auto:m5c835e31]{acronym-label="symb:auto:m5c835e31" acronym-form="singular+short"} на базисных чётных мономах:

    -   На константе 1:

        $$
        \mathcal{I}_{O_2(3)}(1) \;=\; 12\cdot 1 + 12\cdot 1 \;=\; 24.
        $$

    -   На квадрате координаты [symb:auto:m574f6ae8]{acronym-label="symb:auto:m574f6ae8" acronym-form="singular+short"} ([symb:auto:m36bf5de1]{acronym-label="symb:auto:m36bf5de1" acronym-form="singular+short"}), который равен 0 в центре и в 4 вершинах экваториального пояса [symb:auto:m2fb8ac76]{acronym-label="symb:auto:m2fb8ac76" acronym-form="singular+short"} и равен 1 в 8 вершинах поясов [symb:auto:mf5a42bf1]{acronym-label="symb:auto:mf5a42bf1" acronym-form="singular+short"}:

        $$
        \mathcal{I}_{O_2(3)}(e_i^2) \;=\; 12\cdot 0 + 8\cdot 1 \;=\; 8.
        $$

    -   На попарном произведении [symb:auto:m3351e6cd]{acronym-label="symb:auto:m3351e6cd" acronym-form="singular+short"} ([symb:auto:m38a0aea7]{acronym-label="symb:auto:m38a0aea7" acronym-form="singular+short"}), которое равно 1 ровно на 4 вершинах, лежащих в координатной плоскости [symb:auto:m70c0e62f]{acronym-label="symb:auto:m70c0e62f" acronym-form="singular+short"}:

        $$
        \mathcal{I}_{O_2(3)}(e_i^2 e_j^2) \;=\; 12\cdot 0 + 4\cdot 1 \;=\; 4.
        $$

    По линейности [(59)](#eq:functional-additivity) это даёт формулу [(60)](#eq:unified-even-cubature). Сравнивая её с континуальными интегралами Римана по кубу [symb:auto:mca15ea5b]{acronym-label="symb:auto:mca15ea5b" acronym-form="singular+short"} объёма 8:

    $$
    \begin{aligned}
     3\iiint_{[-1,1]^3} 1\,\mathrm{d}V &= 3 \times 8 \;=\; 24, \\
     3\iiint_{[-1,1]^3} x^2\,\mathrm{d}V &= 3 \times \biggl(4\int_{-1}^{1} x^2\,\mathrm{d}x\biggr) \;=\; 3 \times \frac{8}{3} \;=\; 8,
    \end{aligned}
    $$

    и учитывая, что все нечётные мономы интегрируются в нуль по [(59)](#eq:functional-central-odd)–[(59)](#eq:functional-axis-odd), получаем [(61)](#eq:riemann-3d-exact). Наконец, раскрывая [symb:auto:m467af2a3]{acronym-label="symb:auto:m467af2a3" acronym-form="singular+short"} и [symb:auto:m09cd3fcd]{acronym-label="symb:auto:m09cd3fcd" acronym-form="singular+short"} и подставляя в [(60)](#eq:unified-even-cubature) при [symb:auto:mc7e48de4]{acronym-label="symb:auto:mc7e48de4" acronym-form="singular+short"}, получаем [(62)](#eq:cuboct-isotropy-2) и [(62)](#eq:cuboct-isotropy-4). ◻

<a id="thm:main-3b"></a>
!!! note "Теорема 11 (Рациональные вилки [symb:auto:mac6df731]{acronym-label='symb:auto:mac6df731' acronym-form='singular+short'})"

    Для всех [symb:auto:m7d2b6209]{acronym-label="symb:auto:m7d2b6209" acronym-form="singular+short"} выполняются следующие соотношения:

    1.  **Оценка радиуса Вейерштрасса и рациональные вилки [symb:auto:mac6df731]{acronym-label="symb:auto:mac6df731" acronym-form="singular+short"} через куб вронскиана:** на [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмазе [symb:auto:m96a0a949]{acronym-label="symb:auto:m96a0a949" acronym-form="singular+short"} радиус Вейерштрасса ограничен снизу неравенством

        <a id="eq:parallelogram-radius-bound"></a>

        $$
        2\,R_Q(\varphi) \;=\; Q^2 + \bigl(|\mathcal{C}_Q(\varphi)| - |\mathcal{S}_Q(\varphi)|\bigr)^2 \;\ge\; Q^2, \tag{63}
        $$

        а на [symb:auto:md1854cae]{acronym-label="symb:auto:md1854cae" acronym-form="singular+short"}-угольнике Вейерштрасса с шагом [symb:auto:m517f966c]{acronym-label="symb:auto:m517f966c" acronym-form="singular+short"} разность описанной и вписанной рациональных оценок числа [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"} выражается через сумму кубов шагового вронскиана:

        <a id="eq:pi-wronskian-cube-gap"></a>

        $$
        \pi_{\mathrm{out}}(n) - \pi_{\mathrm{in}}(n) \;=\; \sum_{j=0}^{n/2-1}\frac{W_s(js)^3}{I_s(js)\,R_3(js)\,R_3((j+1)s)} \;>\; 0, \tag{64}
        $$

        причём вилки строго монотонно сжимаются с ростом [symb:auto:md1854cae]{acronym-label="symb:auto:md1854cae" acronym-form="singular+short"}:

        <a id="eq:pi-nested-chain"></a>

        $$
        \pi_{\mathrm{in}}(8) = 2 \;<\; \pi_{\mathrm{in}}(16) = \frac{14}{5} \;<\; \pi_{\mathrm{in}}(32) = \frac{6486}{2125} \;<\; \pi_{\mathrm{out}}(32) = \frac{2209}{693} \;<\; \pi_{\mathrm{out}}(16) = \frac{10}{3} \;<\; \pi_{\mathrm{out}}(8) = 4, \tag{65}
        $$

        а комбинация Гюйгенса и Снеллиуса при [symb:auto:mfef3d34b]{acronym-label="symb:auto:mfef3d34b" acronym-form="singular+short"} равна

        <a id="eq:huygens-snellius-16"></a>

        $$
        \pi_3(16) \;:=\; \frac{1}{3}\bigl(\pi_{\mathrm{in}}(16) + 2\,\pi_{\mathrm{out}}(16)\bigr) \;=\; \frac{142}{45}. \tag{66}
        $$

    2.  **Закон дефекта рационального синуса параболы Верле и масштабирование нормы 3D-поворотов Эйлера:** для параболы Верле [symb:auto:md313e83a]{acronym-label="symb:auto:md313e83a" acronym-form="singular+short"} числитель [symb:auto:m2f623685]{acronym-label="symb:auto:m2f623685" acronym-form="singular+short"} и знаменатель [symb:auto:m129a7bae]{acronym-label="symb:auto:m129a7bae" acronym-form="singular+short"} рационального синуса удовлетворяют тождеству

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

    Пункт (i). Подставляя [symb:auto:m5a4aa894]{acronym-label="symb:auto:m5a4aa894" acronym-form="singular+short"} в тождество параллелограмма, получаем [(63)](#eq:parallelogram-radius-bound). На каждом [symb:auto:m5c2dd944]{acronym-label="symb:auto:m5c2dd944" acronym-form="singular+short"}-м звене [symb:auto:md1854cae]{acronym-label="symb:auto:md1854cae" acronym-form="singular+short"}-угольника с шагом [symb:auto:ma0f1490a]{acronym-label="symb:auto:ma0f1490a" acronym-form="singular+short"} положим для краткости [symb:auto:m10d7803b]{acronym-label="symb:auto:m10d7803b" acronym-form="singular+short"}, [symb:auto:meca0a6f0]{acronym-label="symb:auto:meca0a6f0" acronym-form="singular+short"}, [symb:auto:mffaffaea]{acronym-label="symb:auto:mffaffaea" acronym-form="singular+short"} и [symb:auto:mf954610c]{acronym-label="symb:auto:mf954610c" acronym-form="singular+short"}. Тогда элемент описанного тангенса равен [symb:auto:m85acb906]{acronym-label="symb:auto:m85acb906" acronym-form="singular+short"}, а элемент вписанной хорды синуса равен [symb:auto:m96235b79]{acronym-label="symb:auto:m96235b79" acronym-form="singular+short"}. Вычитая второе из первого и подставляя шаговое тождество Брахмагупты [symb:auto:m665cdd74]{acronym-label="symb:auto:m665cdd74" acronym-form="singular+short"} из Теоремы [Теорема 3](#thm:main-1b) [(19)](#eq:brahmagupta-step-1), находим:

    $$
    \frac{W_s}{I_s} - \frac{W_s I_s}{R_0 R_1} \;=\; \frac{W_s(R_0 R_1 - I_s^2)}{I_s R_0 R_1} \;=\; \frac{W_s^3}{I_s R_0 R_1} \;>\; 0.
    $$

    Суммирование по полуокружности [symb:auto:m2ed88e33]{acronym-label="symb:auto:m2ed88e33" acronym-form="singular+short"} даёт [(64)](#eq:pi-wronskian-cube-gap). Прямое вычисление конечных рациональных сумм при [symb:auto:m6baa9782]{acronym-label="symb:auto:m6baa9782" acronym-form="singular+short"} и приведение дробей к общему знаменателю подтверждают цепочку неравенств [(65)](#eq:pi-nested-chain) и равенство [(66)](#eq:huygens-snellius-16):

    $$
    \pi_3(16) \;=\; \frac{1}{3}\biggl(\frac{14}{5} + \frac{20}{3}\biggr) \;=\; \frac{1}{3}\cdot\frac{42 + 100}{15} \;=\; \frac{142}{45}.
    $$

    Пункт (ii). Раскрывая скобки в левой части [(67)](#eq:verlet-sine-defect), имеем:

    $$
    5q^2 - 5(2pq - p^2) \;=\; 5(q^2 - 2pq + p^2) \;=\; 5(q - p)^2 \;\ge\; 0.
    $$

    Наконец, равенство [(68)](#eq:euler-norm-scaling) есть тождество Брахмагупты–Фибоначчи для произведения сумм двух квадратов. ◻

## Формальная верификация в Lean 4 {#sec:lean4}

Формальное доказательство Теорем [Теорема 2](#thm:main-1)--[Теорема 11](#thm:main-3b) содержится в самодостаточном модуле в открытом репозитории <https://github.com/AI-Guiders/scientific-papers> и включает следующие верифицированные теоремы (`0 sorryAx`, `0 Classical.choice`):

-   (Теоремы [Теорема 2](#thm:main-1), [Теорема 3](#thm:main-1b), [Теорема 4](#thm:main-1c));

-   (Теорема [Теорема 6](#thm:main-34-field)(i)--(iii));

-   (Теорема [Теорема 6](#thm:main-34-field)(iv));

-   (Теорема [Теорема 6](#thm:main-34-field)(v));

-   (Теорема [Теорема 6](#thm:main-34-field)(iii), (v), Теорема [Теорема 8](#thm:main-2b)(ii), Замечание [Замечание 9](#rem:q-sqrt2-cuboctahedron-closure));

-   (Теоремы [Теорема 7](#thm:main-2), [Теорема 8](#thm:main-2b));

-   (Теоремы [Теорема 10](#thm:main-3), [Теорема 11](#thm:main-3b)).

### Литература / References

1.  G. Boole, *A Treatise on the Calculus of Finite Differences*, Macmillan and Co., Cambridge--London, 1860 (рус. пер.: Дж. Буль, *Трактат об исчислении конечных разностей*, Одесса: Mathesis, 1910).
2.  A. H. Stroud, *Approximate Calculation of Multiple Integrals*, Prentice-Hall, Englewood Cliffs, NJ, 1971.
3.  С. Л. Соболев, *Введение в теорию кубатурных формул*, М.: Наука, 1974.
4.  E. F. Krause, *Taxicab Geometry*, Dover Publications, New York, 1986.
5.  K. P. Thompson, "The nature of length, area, and volume in taxicab geometry," `arXiv:1101.2922` \[math.MG\], 2011.
6.  K. P. Thompson, "Taxicab calculus: Trig derivatives," `arXiv:1205.3814v2` \[math.MG\], 2012.
7.  L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders/scientific-papers>). Формальная верификация в Lean 4 выполнена совместно с ИИ-исследователем Луч (Luch, AI-Guiders). Работа распространяется на условиях лицензии строгого взаимного Copyleft: текст и таблицы --- Creative Commons Attribution-ShareAlike 4.0 International (`CC-BY-SA-4.0`); код формальных доказательств Lean 4 --- GNU General Public License v3.0 or later (`GPL-3.0-or-later`).
