# **Основания дискретной квантовой механики (ДКМ): Единственность размерности [symb:auto:mb88d36d9]{acronym-label="symb:auto:mb88d36d9" acronym-form="singular+short"} ([symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"}), симплектическая динамика Верле на [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}, правило Борна и постоянная тонкой структуры [symb:auto:m6a3020c9]{acronym-label="symb:auto:m6a3020c9" acronym-form="singular+short"} в Lean 4**

!!! abstract "Аннотация / Abstract"

    В настоящей работе по основаниям дискретной квантовой механики (ДКМ) строится обратимый локальный клеточный автомат над двусортной алгебраической системой [symb:auto:m1fa6f097]{acronym-label="symb:auto:m1fa6f097" acronym-form="singular+short"} в смысле теории моделей А. И. Мальцева (*«Алгебраические системы»*), где **дискретный [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носитель** есть бесконечное счётное индуктивное семейство целочисленных фазовых колец [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} на решётке [symb:Zd]{acronym-label="symb:Zd" acronym-form="singular+short"}, а **непрерывный [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-носитель** — континуальный сорт наблюдаемых полей, траекторий и интегралов Римана. Физическая неделимость элементарного объёма (частица занимает весь элементарный объём ячейки целиком и не может занимать его частично, что даёт 1 неделимое состояние собственной занятости центра) и плотная упаковка всех ячеек без пустот вдоль числа осей [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} ([symb:auto:md51f2c42]{acronym-label="symb:auto:md51f2c42" acronym-form="singular+short"} сомкнутых знаковых октантов) порождают [symb:auto:m328a4a4c]{acronym-label="symb:auto:m328a4a4c" acronym-form="singular+short"} неделимых состояний ветвления ячейки. Их взаимно-однозначная замкнутость с [symb:auto:m1d5a1be9]{acronym-label="symb:auto:m1d5a1be9" acronym-form="singular+short"} упорядоченными парами осевых переходов даёт диофантово уравнение самозамкнутости–Михайлеску [symb:auto:mb88d36d9]{acronym-label="symb:auto:mb88d36d9" acronym-form="singular+short"}, однозначно выделяющее размерность пространства [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"}, разрядность регистра 9 бит, модуль фазового кольца [symb:auto:m4c7607ff]{acronym-label="symb:auto:m4c7607ff" acronym-form="singular+short"}, вакуумный квант амплитуды [symb:auto:m7691cfac]{acronym-label="symb:auto:m7691cfac" acronym-form="singular+short"}, четверть-период [symb:auto:mcc4f6340]{acronym-label="symb:auto:mcc4f6340" acronym-form="singular+short"}, потолок Паули [symb:auto:meb72e1cb]{acronym-label="symb:auto:meb72e1cb" acronym-form="singular+short"} и шаг биссектрисы [symb:auto:mf57a3b34]{acronym-label="symb:auto:mf57a3b34" acronym-form="singular+short"}.

    Доказано, что единичный симплектический якобиан, обратимость во времени и глобальная калибровочная инвариантность однозначно фиксируют двухшаговый закон эволюции Верле на 72-битном регистре ячейки [symb:auto:m7acb2a31]{acronym-label="symb:auto:m7acb2a31" acronym-form="singular+short"}, а изотропия второго момента и замкнутость планарных 4-циклов в кубе Мура однозначно выделяют 12-вершинный кубооктаэдр [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} (13-узловое причинное ядро [symb:B1_3]{acronym-label="symb:B1_3" acronym-form="singular+short"}). Деление с остатком разности фаз по модулю 512 расщепляет динамику на волновой остаток и корпускулярный перенос, детерминированно выводя правило Борна [symb:auto:m66fa1390]{acronym-label="symb:auto:m66fa1390" acronym-form="singular+short"}, дискретные уравнения Максвелла, Фарадея и Гаусса, порог Гейзенберга [symb:auto:mf6128002]{acronym-label="symb:auto:mf6128002" acronym-form="singular+short"} (подпороговый коридор без тепла Ландауэра и закон проекционной слепоты [symb:auto:m5d21d898]{acronym-label="symb:auto:m5d21d898" acronym-form="singular+short"}), явные структурные константы коммутаторов калибровочной алгебры Ли Стандартной модели [symb:gSM]{acronym-label="symb:gSM" acronym-form="singular+short"} размерности [symb:auto:maf969aa4]{acronym-label="symb:auto:maf969aa4" acronym-form="singular+short"} на кликовом комплексе [symb:C13]{acronym-label="symb:C13" acronym-form="singular+short"} и четырёхпетлевой вывод постоянной тонкой структуры в поле [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"} без трансцендентного числа [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"}: [symb:auto:m51b6e46f]{acronym-label="symb:auto:m51b6e46f" acronym-form="singular+short"} (отклонение [symb:auto:mb86d5d04]{acronym-label="symb:auto:mb86d5d04" acronym-form="singular+short"} от CODATA-2022). Все теоремы формально верифицированы в **Lean 4** (`0 sorryAx`, `0 Classical.choice`).

## Доказательство отсутствия внешней памяти у физической природы и вывод трёхмерности пространства, кубооктаэдра [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} и динамики Верле {#sec:axioms-uniqueness}

В классической теоретической физике пространство-время традиционно вводится как готовый гладкий континуум [symb:Rd1]{acronym-label="symb:Rd1" acronym-form="singular+short"}, в каждой точке которого поле задаётся вещественными числами бесконечной двоичной разрядности. Покажем, что такая континуальная запись неявно требует существования бесконечной внешней памяти за пределами физической природы, и строго докажем, почему у физической природы внешней памяти быть не может.

<a id="thm:no-external-memory"></a>
!!! note "Теорема 1 (Отсутствие внешней памяти у физической природы и конечность регистра неделимой)"

    Пусть [symb:frakU]{acronym-label="symb:frakU" acronym-form="singular+short"} — совокупная физическая природа (множество всех физически взаимодействующих подсистем), и пусть элементарный объём ячейки физически неделим (частица занимает весь элементарный объём ячейки целиком и не может занимать его частично). Тогда:

    1.  **Отсутствие внешней памяти у природы:** не существует никакого внешнего по отношению к [symb:frakU]{acronym-label="symb:frakU" acronym-form="singular+short"} запоминающего устройства [symb:auto:mdb4c429f]{acronym-label="symb:auto:mdb4c429f" acronym-form="singular+short"}, способного записывать, хранить или передавать состояние любой физической ячейки [symb:auto:m6e059207]{acronym-label="symb:auto:m6e059207" acronym-form="singular+short"}. Всякая степень свободы из гипотетического внешнего ядра [symb:kerPi]{acronym-label="symb:kerPi" acronym-form="singular+short"} за пределами носителя тождественно аннигилирует во всех физических потоках и наблюдаемых:

        <a id="eq:no-ext-memory-kernel"></a>

        $$
        d_1\bigl(r + d_0(\delta\chi)\bigr) \;\equiv\; d_1(r),
         \qquad
         d_2\bigl(n + d_1(\delta q)\bigr) \;\equiv\; d_2(n). \tag{1}
        $$

    2.  **Конечность локального регистра одного оборота ячейки:** поскольку внутри неделимого элементарного объёма нет бесконечной последовательности независимых подъячеек, а внешней памяти вне среды не существует, состояние одного оборота каждой элементарной ячейки [symb:auto:m8b0e45e0]{acronym-label="symb:auto:m8b0e45e0" acronym-form="singular+short"} на такте [symb:auto:m350c2cf4]{acronym-label="symb:auto:m350c2cf4" acronym-form="singular+short"} не может кодироваться вещественным числом бесконечной разрядности ([symb:auto:m8d07f899]{acronym-label="symb:auto:m8d07f899" acronym-form="singular+short"} бит), а обязано кодироваться конечным двоичным словом фиксированной разрядности [symb:auto:m8af889d5]{acronym-label="symb:auto:m8af889d5" acronym-form="singular+short"} на циклическом кольце вычетов [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"}, где

        <a id="eq:nring-power-of-two"></a>

        $$
        N_{\mathrm{ring}}(d) \;=\; 2^{\mathrm{mod\_bits}(d)}. \tag{2}
        $$

???+ success "Доказательство"

    В пункте (1) любая передача информации между физической ячейкой [symb:auto:m6e059207]{acronym-label="symb:auto:m6e059207" acronym-form="singular+short"} и регистром памяти [symb:auto:energyE]{acronym-label="symb:auto:energyE" acronym-form="singular+short"} есть физическое причинное взаимодействие; по замкнутости [symb:frakU]{acronym-label="symb:frakU" acronym-form="singular+short"} всякий физически взаимодействующий с [symb:Scell]{acronym-label="symb:Scell" acronym-form="singular+short"} объект сам принадлежит природе ([symb:auto:m260419f2]{acronym-label="symb:auto:m260419f2" acronym-form="singular+short"}) и занимает её локальные ячейки, тогда как любая невзаимодействующая внешняя степень свободы из ядра [symb:kerPi]{acronym-label="symb:kerPi" acronym-form="singular+short"} в силу [symb:auto:m7be7e2e9]{acronym-label="symb:auto:m7be7e2e9" acronym-form="singular+short"} и [symb:auto:mcaf83d06]{acronym-label="symb:auto:mcaf83d06" acronym-form="singular+short"} даёт тождественный нуль [(1)](#eq:no-ext-memory-kernel) во всех наблюдаемых потоках. В пункте (2) запись одного произвольного вещественного числа [symb:auto:mec7e4961]{acronym-label="symb:auto:mec7e4961" acronym-form="singular+short"} требует актуально бесконечной последовательности независимых двоичных разрядов ([symb:auto:m8d07f899]{acronym-label="symb:auto:m8d07f899" acronym-form="singular+short"} бит), но по неделимости элементарного объёма частица занимает весь элементарный объём целиком и внутри ячейки нет бесконечного множества независимых подъячеек, а внешней памяти нет по пункту (1). Следовательно, регистр одного оборота ячейки конечен и имеет вид [(2)](#eq:nring-power-of-two). ◻

Отсутствие внешней памяти у природы и неделимость элементарного объёма влекут четырёхшаговую цепочку физических следствий:

1.  **Двусортная структура носителей [symb:auto:m1fa6f097]{acronym-label="symb:auto:m1fa6f097" acronym-form="singular+short"} в смысле А. И. Мальцева \[Malcev1970\]:**

    -   **дискретный [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носитель** [symb:Mcal]{acronym-label="symb:Mcal" acronym-form="singular+short"} --- бесконечное счётное индуктивное семейство целочисленных фазовых колец [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} по всем масштабам четверть-периода [symb:auto:mc3156e00]{acronym-label="symb:auto:mc3156e00" acronym-form="singular+short"}, всем числам витков [symb:auto:m3ec1d5d4]{acronym-label="symb:auto:m3ec1d5d4" acronym-form="singular+short"} и всем узлам решётки [symb:Zd]{acronym-label="symb:Zd" acronym-form="singular+short"} (с однооборотным фактор-регистром ячейки [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} на масштабе [symb:auto:mf842fff5]{acronym-label="symb:auto:mf842fff5" acronym-form="singular+short"}, [symb:auto:m5f8f5706]{acronym-label="symb:auto:m5f8f5706" acronym-form="singular+short"});

    -   **непрерывный [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-носитель** [symb:Tcal]{acronym-label="symb:Tcal" acronym-form="singular+short"} --- континуальный сорт наблюдаемых полей, траекторий и интегралов Римана, связанный с [symb:Mcal]{acronym-label="symb:Mcal" acronym-form="singular+short"} проективным подъёмом Вейерштрасса [symb:piMT]{acronym-label="symb:piMT" acronym-form="singular+short"} и линейной ретракцией [symb:iotaTM]{acronym-label="symb:iotaTM" acronym-form="singular+short"}.

2.  **Единственность трёхмерности пространства ([symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"}), кольцо [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} и квант [symb:auto:maca5b2dd]{acronym-label="symb:auto:maca5b2dd" acronym-form="singular+short"}.** Рассмотрим элементарную ячейку в узле [symb:auto:maf0a5a7f]{acronym-label="symb:auto:maf0a5a7f" acronym-form="singular+short"}:

    -   *Неделимость элементарного объёма (+1 состояние центра):* поскольку частица занимает весь элементарный объём ячейки целиком, у центра ячейки существует ровно одно неделимое состояние собственной занятости [symb:auto:mbbe2939f]{acronym-label="symb:auto:mbbe2939f" acronym-form="singular+short"} (`centralOccupancyState d` в );

    -   *Плотное заполнение пространства без пустот ([symb:auto:md51f2c42]{acronym-label="symb:auto:md51f2c42" acronym-form="singular+short"} сомкнутых октантов):* вдоль каждой из [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} ортогональных осей существуют ровно два сомкнутых противоположных направления [symb:auto:m4c5b109f]{acronym-label="symb:auto:m4c5b109f" acronym-form="singular+short"}, прямое произведение которых по [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} осям образует [symb:auto:mcd268b5e]{acronym-label="symb:auto:mcd268b5e" acronym-form="singular+short"} знаковых октантов [symb:auto:mca1380c4]{acronym-label="symb:auto:mca1380c4" acronym-form="singular+short"}. Вместе с состоянием центра это даёт

        <a id="eq:cell-branching-states"></a>

        $$
        |\texttt{cellBranchingStates}(d)| \;=\; 1 + 2^d \tag{3}
        $$

        неделимых состояний ветвления ячейки;

    -   *Матрица осевых переходов внутри ячейки ([symb:auto:m1d5a1be9]{acronym-label="symb:auto:m1d5a1be9" acronym-form="singular+short"} пар):* передача состояния между [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} ортогональными осями внутри ячейки задаётся упорядоченными парами осей [symb:auto:m551375f3]{acronym-label="symb:auto:m551375f3" acronym-form="singular+short"}, число которых равно

        <a id="eq:axis-transition-pairs"></a>

        $$
        |\texttt{axisTransitionPairs}(d)| \;=\; \mathrm{mod\_bits}(d) \;=\; d^2. \tag{4}
        $$

    Биективная замкнутость между состояниями ветвления ячейки [(3)](#eq:cell-branching-states) и парами её осевых переходов [(4)](#eq:axis-transition-pairs) даёт диофантово уравнение самозамкнутости--Михайлеску:

    <a id="eq:catalan-lock"></a>

    $$
    1 + 2^d \;=\; d^2. \tag{5}
    $$

3.  **Выделение 12-вершинного кубооктаэдра [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} среди орбит куба Мура.** В размерности [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} куб Мура [symb:auto:md30b0c81]{acronym-label="symb:auto:md30b0c81" acronym-form="singular+short"} вокруг [symb:auto:mb1cd3110]{acronym-label="symb:auto:mb1cd3110" acronym-form="singular+short"} содержит [symb:auto:m47db0890]{acronym-label="symb:auto:m47db0890" acronym-form="singular+short"} ненулевых соседей, распадающихся по квадрату длины связи [symb:auto:m4ace8ad8]{acronym-label="symb:auto:m4ace8ad8" acronym-form="singular+short"} на три [symb:Oh]{acronym-label="symb:Oh" acronym-form="singular+short"}-орбиты: [symb:O1_3]{acronym-label="symb:O1_3" acronym-form="singular+short"} ([symb:auto:ma3bcef95]{acronym-label="symb:auto:ma3bcef95" acronym-form="singular+short"}, 6 вершин, где смешанный четвёртый момент равен нулю и оси не сцеплены), [symb:O3_3]{acronym-label="symb:O3_3" acronym-form="singular+short"} ([symb:auto:m8019c1c7]{acronym-label="symb:auto:m8019c1c7" acronym-form="singular+short"}, 8 угловых вершин без планарных 4-циклов в координатных плоскостях) и [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} ([symb:auto:m0eda0a54]{acronym-label="symb:auto:m0eda0a54" acronym-form="singular+short"}, 12 рёберных диагональных соседей --- кубооктаэдр).

4.  **Выделение двухшаговой симплектической схемы Верле с коэффициентами [symb:auto:m8fcbc9c5]{acronym-label="symb:auto:m8fcbc9c5" acronym-form="singular+short"}.** Обратимая во времени двухшаговая рекурсия на кольце [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} имеет вид

    <a id="eq:general-two-step"></a>

    $$
    \varphi(t+1) \;\equiv\; \alpha\,\varphi(t) + \beta\,\varphi(t-1) + \Phi_{\mathrm{gate}} \pmod{512}. \tag{6}
    $$

    Сохранение симплектической площади [symb:auto:m05a4c505]{acronym-label="symb:auto:m05a4c505" acronym-form="singular+short"} фиксирует [symb:auto:me73a081e]{acronym-label="symb:auto:me73a081e" acronym-form="singular+short"}, а инвариантность при глобальном сдвиге фазы [symb:auto:me75200d9]{acronym-label="symb:auto:me75200d9" acronym-form="singular+short"} требует [symb:auto:m636620a5]{acronym-label="symb:auto:m636620a5" acronym-form="singular+short"}, откуда [symb:auto:mc23f0822]{acronym-label="symb:auto:mc23f0822" acronym-form="singular+short"}.

<a id="thm:d3-uniqueness"></a>
!!! note "Теорема 2 (Единственность размерности [symb:auto:mb88d36d9]{acronym-label='symb:auto:mb88d36d9' acronym-form='singular+short'} ([symb:auto:m6e65bd21]{acronym-label='symb:auto:m6e65bd21' acronym-form='singular+short'}) и константы кольца [symb:Z512]{acronym-label='symb:Z512' acronym-form='singular+short'})"

    Для [symb:auto:m66ea2f7d]{acronym-label="symb:auto:m66ea2f7d" acronym-form="singular+short"} диофантово уравнение самозамкнутости регистра [(5)](#eq:catalan-lock) выполняется тогда и только тогда, когда [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"}, однозначно фиксируя без свободных параметров:

    <a id="eq:d3-consts-1"></a><a id="eq:d3-consts-2"></a><a id="eq:d3-consts-3"></a>

    $$
    \begin{aligned}
     d &= 3, \qquad N_{\mathrm{sq}}(3) = 2d = 6, \qquad N_{\mathrm{tri}}(3) = 2^d = 8, \\
     \mathrm{mod\_bits}(3) &= d^2 = 9, \qquad N_{\mathrm{ring}}(3) = 2^9 = 512, \qquad \mu_{\mathrm{vac}}(3) = d^2 - 2^d = 1, \\
     Q_\square(3) &= 128, \qquad \Phi_{\mathrm{Pauli}}(3) = 256, \qquad K_P(3) = 64. \end{aligned} \tag{7}
    $$

???+ success "Доказательство"

    Прямая проверка уравнения [symb:auto:mb88d36d9]{acronym-label="symb:auto:mb88d36d9" acronym-form="singular+short"} при [symb:auto:m7f2b8a0a]{acronym-label="symb:auto:m7f2b8a0a" acronym-form="singular+short"} даёт:

    $$
    \begin{aligned}
     d = 0 &: \quad 1 + 2^0 = 2 \ne 0^2, \\
     d = 1 &: \quad 1 + 2^1 = 3 \ne 1^2, \\
     d = 2 &: \quad 1 + 2^2 = 5 \ne 2^2, \\
     d = 3 &: \quad 1 + 2^3 = 9 = 3^2, \\
     d = 4 &: \quad 1 + 2^4 = 17 \ne 4^2.
    \end{aligned}
    $$

    Для всех [symb:auto:m3e70a093]{acronym-label="symb:auto:m3e70a093" acronym-form="singular+short"} докажем по индукции неравенство [symb:auto:mfce73efd]{acronym-label="symb:auto:mfce73efd" acronym-form="singular+short"}. При [symb:auto:m330c8072]{acronym-label="symb:auto:m330c8072" acronym-form="singular+short"} имеем [symb:auto:m265453d4]{acronym-label="symb:auto:m265453d4" acronym-form="singular+short"}. Пусть [symb:auto:mfce73efd]{acronym-label="symb:auto:mfce73efd" acronym-form="singular+short"} при некотором [symb:auto:m3e70a093]{acronym-label="symb:auto:m3e70a093" acronym-form="singular+short"}; тогда

    $$
    2^{d+1} \;=\; 2\cdot 2^d \;\ge\; 2d^2 \;=\; d^2 + d\cdot d \;\ge\; d^2 + 4d \;>\; d^2 + 2d + 1 \;=\; (d + 1)^2,
    $$

    откуда [symb:auto:ma3d2747a]{acronym-label="symb:auto:ma3d2747a" acronym-form="singular+short"} для всех [symb:auto:m3e70a093]{acronym-label="symb:auto:m3e70a093" acronym-form="singular+short"}. Следовательно, [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} — единственный корень в [symb:Nset]{acronym-label="symb:Nset" acronym-form="singular+short"}. Подстановка [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} даёт константы [(7)](#eq:d3-consts-1)–[(7)](#eq:d3-consts-3). ◻

<a id="thm:d3-verlet-cuboct"></a>
!!! note "Теорема 3 (Единственность симплектического закона Верле и оболочки кубооктаэдра [symb:O2_3]{acronym-label='symb:O2_3' acronym-form='singular+short'})"

    Справедливы следующие теоремы единственности:

    1.  Среди двухшаговых линейных рекурсий [(6)](#eq:general-two-step) условия единичного якобиана [symb:auto:m67c0a8d6]{acronym-label="symb:auto:m67c0a8d6" acronym-form="singular+short"} и инвариантности относительно сдвига фазы [symb:auto:m636620a5]{acronym-label="symb:auto:m636620a5" acronym-form="singular+short"} однозначно фиксируют [symb:auto:m19dca60b]{acronym-label="symb:auto:m19dca60b" acronym-form="singular+short"}:

        <a id="eq:verlet-law"></a>

        $$
        \Delta^2\varphi(t) \;:=\; \varphi(t+1) - 2\varphi(t) + \varphi(t-1) \;\equiv\; \Phi_{\mathrm{gate}} \pmod{512}, \tag{8}
        $$

        задавая обратимую инволюцию на 72-битном двухтактовом фазовом пространстве ячейки [symb:auto:m878ae647]{acronym-label="symb:auto:m878ae647" acronym-form="singular+short"}.

    2.  В трёхмерном кубе Мура [symb:auto:md30b0c81]{acronym-label="symb:auto:md30b0c81" acronym-form="singular+short"} единственной минимальной оболочкой, обеспечивающей изотропию второго момента

        <a id="eq:o2-second-moment"></a>

        $$
        \sum_{e\in O_2(3)} e_\alpha e_\beta \;=\; 8\,\delta_{\alpha\beta}, \tag{9}
        $$

        замкнутость 4-циклов в координатных плоскостях [symb:auto:m343eb25b]{acronym-label="symb:auto:m343eb25b" acronym-form="singular+short"} и точное воспроизведение оператора Лапласа на квадратичных многочленах, является 12-вершинный кубооктаэдр

        <a id="eq:o2-def"></a>

        $$
        O_2(3) \;=\; \bigl\{\,e\in\{-1,0,+1\}^3 \;\big|\; e_x^2 + e_y^2 + e_z^2 = 2\,\bigr\} \tag{10}
        $$

        с 13-узловым причинным ядром [symb:auto:m558695c4]{acronym-label="symb:auto:m558695c4" acronym-form="singular+short"} и законом роста координационных слоёв [symb:auto:mc4e3624a]{acronym-label="symb:auto:mc4e3624a" acronym-form="singular+short"} ([symb:auto:m54e04060]{acronym-label="symb:auto:m54e04060" acronym-form="singular+short"}).

???+ success "Доказательство"

    В пункте (1) матрица перехода одного шага [symb:auto:m93c83fa5]{acronym-label="symb:auto:m93c83fa5" acronym-form="singular+short"} имеет определитель [symb:auto:m225ee3e2]{acronym-label="symb:auto:m225ee3e2" acronym-form="singular+short"}. Условие [symb:auto:m9f62f9b5]{acronym-label="symb:auto:m9f62f9b5" acronym-form="singular+short"} даёт [symb:auto:me73a081e]{acronym-label="symb:auto:me73a081e" acronym-form="singular+short"}, а условие [symb:auto:m636620a5]{acronym-label="symb:auto:m636620a5" acronym-form="singular+short"} даёт [symb:auto:m16103757]{acronym-label="symb:auto:m16103757" acronym-form="singular+short"}. Перестановка [symb:auto:m984dfbf8]{acronym-label="symb:auto:m984dfbf8" acronym-form="singular+short"} сохраняет сумму [symb:auto:me9c81b41]{acronym-label="symb:auto:me9c81b41" acronym-form="singular+short"}, что доказывает обратимость во времени.

    В пункте (2) куб Мура [symb:auto:md89c03f4]{acronym-label="symb:auto:md89c03f4" acronym-form="singular+short"} разбивается на три орбиты [symb:O1_3]{acronym-label="symb:O1_3" acronym-form="singular+short"} (6 вершин), [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} (12 вершин) и [symb:O3_3]{acronym-label="symb:O3_3" acronym-form="singular+short"} (8 вершин). На [symb:O1_3]{acronym-label="symb:O1_3" acronym-form="singular+short"} смешанный момент [symb:auto:m88d778e6]{acronym-label="symb:auto:m88d778e6" acronym-form="singular+short"}, поэтому оси не сцеплены; на [symb:O3_3]{acronym-label="symb:O3_3" acronym-form="singular+short"} у всех 8 вершин все три координаты ненулевые ([symb:auto:m0e5853c9]{acronym-label="symb:auto:m0e5853c9" acronym-form="singular+short"}), поэтому в координатных плоскостях [symb:auto:m8d56a0b3]{acronym-label="symb:auto:m8d56a0b3" acronym-form="singular+short"}, [symb:auto:mb4e7808f]{acronym-label="symb:auto:mb4e7808f" acronym-form="singular+short"}, [symb:auto:m41350e70]{acronym-label="symb:auto:m41350e70" acronym-form="singular+short"} нет ни одной вершины. Только [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} содержит три экваториальных квадрата по 4 вершины в координатных плоскостях и имеет моменты [symb:auto:mfe9b2225]{acronym-label="symb:auto:mfe9b2225" acronym-form="singular+short"}, [symb:auto:mff3737c6]{acronym-label="symb:auto:mff3737c6" acronym-form="singular+short"}, обеспечивая [(9)](#eq:o2-second-moment) и тождество [symb:auto:m5361982a]{acronym-label="symb:auto:m5361982a" acronym-form="singular+short"} на всех квадратичных формах. ◻

## Правило Борна, порог Гейзенберга [symb:auto:m5661cf93]{acronym-label="symb:auto:m5661cf93" acronym-form="singular+short"}, уравнения Максвелла и закон проекционной слепоты [symb:auto:m79f2cf08]{acronym-label="symb:auto:m79f2cf08" acronym-form="singular+short"} {#sec:born-maxwell-heisenberg}

<a id="thm:born-maxwell"></a>
!!! note "Теорема 4 (Корпускулярно-волновое расщепление)"

    При [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} на кольце [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} и оболочке [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} выполняются следующие законы (`bornClickCountOp`, `d1_d0_zero`):

    1.  Всякая разность фаз [symb:auto:m22c70060]{acronym-label="symb:auto:m22c70060" acronym-form="singular+short"} однозначно расщепляется по формуле

        <a id="eq:phase-qr-split"></a>

        $$
        \delta \;=\; 512\,q(\delta) + r(\delta) \tag{11}
        $$

        на волновой остаток [symb:auto:m1b886f8c]{acronym-label="symb:auto:m1b886f8c" acronym-form="singular+short"} и корпускулярный перенос [symb:auto:mc66a7471]{acronym-label="symb:auto:mc66a7471" acronym-form="singular+short"}. Для волны амплитуды [symb:auto:m262f261c]{acronym-label="symb:auto:m262f261c" acronym-form="singular+short"} ([symb:auto:m74121fbd]{acronym-label="symb:auto:m74121fbd" acronym-form="singular+short"}) на детекторе с равномерной фоновой фазой [symb:auto:m2b4f71c1]{acronym-label="symb:auto:m2b4f71c1" acronym-form="singular+short"} число фоновых состояний, вызывающих срабатывание переноса [symb:auto:m858ea9bb]{acronym-label="symb:auto:m858ea9bb" acronym-form="singular+short"}, тождественно равно квадрату амплитуды:

        <a id="eq:born-rule-exact"></a>

        $$
        N_{\mathrm{clicks}}(\mu) \;\equiv\; \mu^2 \;=\; |\psi|^2,
         \qquad
         P(\mu) \;=\; \frac{N_{\mathrm{clicks}}(\mu)}{512} \;=\; \frac{\mu^2}{512}. \tag{12}
        $$

    2.  Вокруг любой замкнутой 4-цикловой грани [symb:auto:m4a0a1921]{acronym-label="symb:auto:m4a0a1921" acronym-form="singular+short"} циркуляция волновых остатков квантована числом витков [symb:auto:m513c3ab5]{acronym-label="symb:auto:m513c3ab5" acronym-form="singular+short"}, а полный поток вихрей через 6 граней любого замкнутого куба [symb:auto:m8bc9c2c8]{acronym-label="symb:auto:m8bc9c2c8" acronym-form="singular+short"} тождественно равен нулю:

        <a id="eq:maxwell-faraday-circulation"></a><a id="eq:maxwell-gauss-monopole-free"></a>

        $$
        \begin{aligned}
         \sum_{e\in\partial f} r_e &= -512\sum_{e\in\partial f} q_e \;=\; 512\,w_f, \\
         \sum_{f\in\partial C_3} w_f &\equiv 0. \end{aligned} \tag{13}
        $$

???+ success "Доказательство"

    В пункте (1) при сложении входного фазового импульса [symb:auto:m82c82d01]{acronym-label="symb:auto:m82c82d01" acronym-form="singular+short"} с фоновой фазой детектора [symb:auto:m62847d96]{acronym-label="symb:auto:m62847d96" acronym-form="singular+short"} перенос через границу кольца [symb:auto:mbcb1c677]{acronym-label="symb:auto:mbcb1c677" acronym-form="singular+short"} происходит в точности для [symb:auto:m3eef331d]{acronym-label="symb:auto:m3eef331d" acronym-form="singular+short"} значений [symb:auto:m6c414bdb]{acronym-label="symb:auto:m6c414bdb" acronym-form="singular+short"}, откуда [symb:auto:m627ccca7]{acronym-label="symb:auto:m627ccca7" acronym-form="singular+short"} и [symb:auto:mba401950]{acronym-label="symb:auto:mba401950" acronym-form="singular+short"}.

    В пункте (2) сумма точных разностей [symb:auto:m10f21169]{acronym-label="symb:auto:m10f21169" acronym-form="singular+short"} вдоль замкнутого контура [symb:auto:mc50cde8d]{acronym-label="symb:auto:mc50cde8d" acronym-form="singular+short"} телескопически сокращается в нуль: [symb:auto:m4c2aaa68]{acronym-label="symb:auto:m4c2aaa68" acronym-form="singular+short"}. Подставляя [(11)](#eq:phase-qr-split), получаем [symb:auto:m1df3013d]{acronym-label="symb:auto:m1df3013d" acronym-form="singular+short"}, что даёт [(13)](#eq:maxwell-faraday-circulation). При суммировании циркуляций [symb:auto:mf6cb89ce]{acronym-label="symb:auto:mf6cb89ce" acronym-form="singular+short"} по 6 ориентированным граням замкнутого куба [symb:auto:mb0e04037]{acronym-label="symb:auto:mb0e04037" acronym-form="singular+short"} каждое из 12 рёбер куба проходится дважды во взаимно противоположных направлениях, что тождественно обнуляет сумму [(13)](#eq:maxwell-gauss-monopole-free). ◻

<a id="thm:born-heisenberg-maxwell"></a>
!!! note "Теорема 5 (Порог Гейзенберга [symb:auto:mcd57f8ac]{acronym-label='symb:auto:mcd57f8ac' acronym-form='singular+short'})"

    Полный фазовый бюджет 13-узлового ядра [symb:B1_3]{acronym-label="symb:B1_3" acronym-form="singular+short"} со швом грани [symb:auto:mf0296095]{acronym-label="symb:auto:mf0296095" acronym-form="singular+short"} делится нацело на число узлов ядра [symb:auto:md81e0afd]{acronym-label="symb:auto:md81e0afd" acronym-form="singular+short"} исключительно при [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} (в диапазоне [symb:auto:m918a9f9f]{acronym-label="symb:auto:m918a9f9f" acronym-form="singular+short"}):

    <a id="eq:heisenberg-533-factorization"></a>

    $$
    N_{\mathrm{ring}}(3) + \Delta\varphi_{\mathrm{seam}}(3) \;=\; 512 + 21 \;=\; 533 \;=\; 13 \times 41 \;=\; N_\varphi(3)\,\Delta\varphi_{\mathrm{disc}}(3), \tag{14}
    $$

    фиксируя порог излучения [symb:auto:mf6128002]{acronym-label="symb:auto:mf6128002" acronym-form="singular+short"} и число излучённых квантов

    <a id="eq:heisenberg-quantum-count"></a>

    $$
    \hat{n}_E(\Phi) \;=\; \bigl\lfloor |\Phi| / 41 \bigr\rfloor \;\in\; \{0, 1, 2, 3, 4, 5, 6\}
     \qquad (|\Phi| \le 256). \tag{15}
    $$

    В подпороговом коридоре [symb:auto:ma58ec138]{acronym-label="symb:auto:ma58ec138" acronym-form="singular+short"}, содержащем [symb:auto:m2e40c8c8]{acronym-label="symb:auto:m2e40c8c8" acronym-form="singular+short"} состояний, логические операции протекают обратимо без излучения ([symb:auto:m5002b1a5]{acronym-label="symb:auto:m5002b1a5" acronym-form="singular+short"}), а макроскопический [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-прибор склеивает

    <a id="eq:projection-blindness-5184"></a>

    $$
    K_P(3)\cdot |\mathcal{E}_{\mathrm{Heis}}(3)| \;=\; 64 \times 81 \;=\; 5\,184 \;=\; 72^2 \;=\; \bigl(B_2(3)\bigr)^2 \tag{16}
    $$

    детерминированных микросостояний [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носителя в одно [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-макросостояние.

???+ success "Доказательство"

    При [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} имеем [symb:auto:mdb0f1f65]{acronym-label="symb:auto:mdb0f1f65" acronym-form="singular+short"} и [symb:auto:m5e78bff1]{acronym-label="symb:auto:m5e78bff1" acronym-form="singular+short"}, откуда [symb:auto:mec0f60f8]{acronym-label="symb:auto:mec0f60f8" acronym-form="singular+short"}. Поскольку [symb:auto:m6addc66d]{acronym-label="symb:auto:m6addc66d" acronym-form="singular+short"} и [symb:auto:m1a7c65d3]{acronym-label="symb:auto:m1a7c65d3" acronym-form="singular+short"}, целочисленное частное [symb:auto:m5ee8a331]{acronym-label="symb:auto:m5ee8a331" acronym-form="singular+short"} принимает значения от 0 до 6, причём [symb:auto:m49bacc77]{acronym-label="symb:auto:m49bacc77" acronym-form="singular+short"} (40 отрицательных, 1 нулевое и 40 положительных состояний, всего 81 состояние). Умножение 81 подпорогового состояния на шаг октантной биссектрисы [symb:auto:mf57a3b34]{acronym-label="symb:auto:mf57a3b34" acronym-form="singular+short"} даёт [symb:auto:mdc8df9d7]{acronym-label="symb:auto:mdc8df9d7" acronym-form="singular+short"}, что совпадает с квадратом двухтактовой разрядности ячейки [symb:auto:m43c29894]{acronym-label="symb:auto:m43c29894" acronym-form="singular+short"}. ◻

## Кликовый комплекс [symb:C13]{acronym-label="symb:C13" acronym-form="singular+short"}, коммутаторы алгебры Ли [symb:gSM]{acronym-label="symb:gSM" acronym-form="singular+short"} и четырёхпетлевой вывод постоянной тонкой структуры [symb:auto:m6a3020c9]{acronym-label="symb:auto:m6a3020c9" acronym-form="singular+short"} {#sec:sm-alpha}

<a id="thm:sm-alpha"></a>
!!! note "Теорема 6 (Кликовый комплекс [symb:C13]{acronym-label='symb:C13' acronym-form='singular+short'}, матричные коммутаторы алгебры Ли [symb:gSM]{acronym-label='symb:gSM' acronym-form='singular+short'})"

    На 13-узловом причинном ядре [symb:auto:m558695c4]{acronym-label="symb:auto:m558695c4" acronym-form="singular+short"} выполняются следующие структурные законы:

    1.  **Симплициальная топология комплекса [symb:C13]{acronym-label="symb:C13" acronym-form="singular+short"} и явная реализация коммутаторов Ли [symb:gSM]{acronym-label="symb:gSM" acronym-form="singular+short"}:** числа непустых клик графа [symb:B1_3]{acronym-label="symb:B1_3" acronym-form="singular+short"} по размерностям равны [symb:auto:mec56ffc5]{acronym-label="symb:auto:mec56ffc5" acronym-form="singular+short"} с эйлеровой характеристикой

        <a id="eq:c13-euler-char"></a>

        $$
        \chi(\mathcal{C}_{13}) \;=\; 13 - 36 + 32 - 8 \;=\; 1 \;=\; \mu_{\mathrm{vac}}(3). \tag{17}
        $$

        На трёх координатных плоскостях [symb:auto:m8f191ef4]{acronym-label="symb:auto:m8f191ef4" acronym-form="singular+short"} ядра [symb:B1_3]{acronym-label="symb:B1_3" acronym-form="singular+short"} действуют три семейства целочисленных [symb:auto:m455948a7]{acronym-label="symb:auto:m455948a7" acronym-form="singular+short"} матричных генераторов с коммутатором Ли [symb:auto:m48550730]{acronym-label="symb:auto:m48550730" acronym-form="singular+short"}:

        -   1 центральный генератор глобального фазового сдвига [symb:u1]{acronym-label="symb:u1" acronym-form="singular+short"}: единичная матрица [symb:auto:m79931347]{acronym-label="symb:auto:m79931347" acronym-form="singular+short"}, коммутирующая со всеми пространственными переходами ([symb:auto:m22be14c6]{acronym-label="symb:auto:m22be14c6" acronym-form="singular+short"}, [symb:auto:m764c1a45]{acronym-label="symb:auto:m764c1a45" acronym-form="singular+short"});

        -   [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} кососимметрических генератора поворотов на [symb:auto:m362ac8c7]{acronym-label="symb:auto:m362ac8c7" acronym-form="singular+short"} в трёх экваториальных квадратных 4-циклах [symb:auto:m8f191ef4]{acronym-label="symb:auto:m8f191ef4" acronym-form="singular+short"} оболочки [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"}:

            <a id="eq:su2-generators-matrices"></a>

            $$
            L_1 = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 0 & -1 \\ 0 & 1 & 0 \end{pmatrix}, \qquad
             L_2 = \begin{pmatrix} 0 & 0 & 1 \\ 0 & 0 & 0 \\ -1 & 0 & 0 \end{pmatrix}, \qquad
             L_3 = \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix}, \tag{18}
            $$

            образующих замкнутую алгебру Ли [symb:auto:mfcdaa03c]{acronym-label="symb:auto:mfcdaa03c" acronym-form="singular+short"} со структурными константами:

            <a id="eq:su2-commutators"></a>

            $$
            [L_1, L_2] \;=\; L_3, \qquad
             [L_2, L_3] \;=\; L_1, \qquad
             [L_3, L_1] \;=\; L_2; \tag{19}
            $$

        -   [symb:auto:me359d06d]{acronym-label="symb:auto:me359d06d" acronym-form="singular+short"} бесследовых генераторов Картана и Вейля алгебры [symb:auto:maa614106]{acronym-label="symb:auto:maa614106" acronym-form="singular+short"} на триаде трёх координатных плоскостей вершин 8 тетраэдрических 4-клик [symb:K4]{acronym-label="symb:K4" acronym-form="singular+short"} (6 внедиагональных матриц межплоскостных переходов [symb:auto:m2cc99240]{acronym-label="symb:auto:m2cc99240" acronym-form="singular+short"} при [symb:auto:m1be6bfa4]{acronym-label="symb:auto:m1be6bfa4" acronym-form="singular+short"} и 2 бесследовых диагональных генератора Картана [symb:auto:mf7f906b4]{acronym-label="symb:auto:mf7f906b4" acronym-form="singular+short"}, [symb:auto:mb250a10c]{acronym-label="symb:auto:mb250a10c" acronym-form="singular+short"} с [symb:auto:md2572b6e]{acronym-label="symb:auto:md2572b6e" acronym-form="singular+short"}), удовлетворяющих структурным соотношениям Ли:

            <a id="eq:su3-comm-step"></a><a id="eq:su3-comm-cartan"></a>

            $$
            \begin{aligned}
             [E_{ab}, E_{bc}] &= E_{ac} \qquad (a \ne c), \\
             [E_{12}, E_{21}] &= H_1, \qquad [E_{23}, E_{32}] \;=\; H_2, \qquad [H_1, H_2] \;=\; 0, \end{aligned} \tag{20}
            $$

        что даёт полную калибровочную размерность Стандартной модели:

        <a id="eq:sm-gauge-dim-12"></a>

        $$
        \dim\bigl(\mathfrak{u}(1)\oplus\mathfrak{su}(2)\oplus\mathfrak{su}(3)\bigr) \;=\; 1 + 3 + 8 \;=\; 12 \;=\; |V_{O_2}(3)|. \tag{21}
        $$

    2.  **Гауссово простое число Кулона [symb:auto:me92042ba]{acronym-label="symb:auto:me92042ba" acronym-form="singular+short"} и четырёхпетлевой физико-геометрический вывод постоянной тонкой структуры [symb:auto:m55c34ffa]{acronym-label="symb:auto:m55c34ffa" acronym-form="singular+short"} в поле [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"}:** квадрат нормы комплексного импеданса элементарной ячейки [symb:auto:m95198ca0]{acronym-label="symb:auto:m95198ca0" acronym-form="singular+short"} (объединяющего [symb:auto:m90e69aad]{acronym-label="symb:auto:m90e69aad" acronym-form="singular+short"} ребра квадратного плакета и [symb:auto:med093cf6]{acronym-label="symb:auto:med093cf6" acronym-form="singular+short"} внутренних осевых переходов) равен

        <a id="eq:mhat-97-def"></a>

        $$
        \widehat{M}(d) \;=\; d_{\mathrm{in}}(\square)^2 + \mathrm{mod\_bits}(d)^2 \;=\; 4^2 + 9^2 \;=\; 97, \tag{22}
        $$

        является простым числом в [symb:auto:Z]{acronym-label="symb:auto:Z" acronym-form="singular+short"} и в [symb:auto:m2b33a423]{acronym-label="symb:auto:m2b33a423" acronym-form="singular+short"} исключительно при [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"}, а в сумме с полушириной подпороговой зоны Гейзенберга [symb:auto:mfa7bbfe4]{acronym-label="symb:auto:mfa7bbfe4" acronym-form="singular+short"} даёт целую часть обратной постоянной тонкой структуры:

        <a id="eq:alpha-floor-137"></a>

        $$
        \bigl\lfloor\alpha_{\mathrm{fs}}^{-1}(3)\bigr\rfloor \;=\; \widehat{M}(3) + \bigl(\Delta\varphi_{\mathrm{disc}}(3) - 1\bigr) \;=\; 97 + 40 \;=\; 137 \;=\; Q_\square(3) + \mathrm{mod\_bits}(3) \;=\; 11^2 + 4^2. \tag{23}
        $$

        На оболочке кубооктаэдра [symb:O2_d]{acronym-label="symb:O2_d" acronym-form="singular+short"} с длиной ребра [symb:auto:mab5653ee]{acronym-label="symb:auto:mab5653ee" acronym-form="singular+short"} и [symb:auto:m1633d943]{acronym-label="symb:auto:m1633d943" acronym-form="singular+short"} открытыми октантами вокруг источника (1 октант занят источником) обратная константа связи [symb:auto:md5e167b2]{acronym-label="symb:auto:md5e167b2" acronym-form="singular+short"} определяется отношением коэффициента пропускания вакуума [symb:auto:m1ff1b2e9]{acronym-label="symb:auto:m1ff1b2e9" acronym-form="singular+short"} к двухшаговой амплитуде вершинного сцепления [symb:auto:mf54db5ea]{acronym-label="symb:auto:mf54db5ea" acronym-form="singular+short"} по четырём последовательным степеням [symb:auto:m7d32649c]{acronym-label="symb:auto:m7d32649c" acronym-form="singular+short"}:

        <a id="eq:alpha-gamma-denom"></a><a id="eq:alpha-tvac-numer"></a>

        $$
        \begin{aligned}
         \Gamma_{\mathrm{em}}(d) &= \frac{\sqrt{2}}{2\,\widehat{M}(d)} \;+\; \frac{1}{2\bigl(N_{\mathrm{tri}}(d) - 1\bigr)\widehat{M}(d)^2}, \\
         T_{\mathrm{vac}}(d) &= 1 \;-\; \frac{\sqrt{2}}{d_{\mathrm{in}}(\square)\bigl(N_{\mathrm{tri}}(d) - 1\bigr)\widehat{M}(d)^3} \;-\; \frac{N_{\mathrm{tri}}(d)}{\bigl(N_{\mathrm{tri}}(d) - 1\bigr)^2\widehat{M}(d)^4}. \end{aligned} \tag{24}
        $$

        Здесь в [(24)](#eq:alpha-gamma-denom) член порядка [symb:auto:ma3dc2c58]{acronym-label="symb:auto:ma3dc2c58" acronym-form="singular+short"} есть одношаговая проекция единичного кванта вдоль ребра длины [symb:auto:mbfe16f27]{acronym-label="symb:auto:mbfe16f27" acronym-form="singular+short"} с направляющим косинусом [symb:auto:m27e9a718]{acronym-label="symb:auto:m27e9a718" acronym-form="singular+short"}, а член порядка [symb:auto:m7b7a294e]{acronym-label="symb:auto:m7b7a294e" acronym-form="singular+short"} — двухшаговый симметричный возвратный поток через [symb:auto:m1633d943]{acronym-label="symb:auto:m1633d943" acronym-form="singular+short"} открытых октантов; в [(24)](#eq:alpha-tvac-numer) из единичной проницаемости вакуума вычитаются трёхшаговая замкнутая петля по треугольной грани (распределённая по [symb:auto:m90e69aad]{acronym-label="symb:auto:m90e69aad" acronym-form="singular+short"} сторонам плакета и 7 открытым октантам, порядок [symb:auto:mae0aaff1]{acronym-label="symb:auto:mae0aaff1" acronym-form="singular+short"}) и четырёхшаговая замкнутая петля по квадратной грани (сцепляющая все [symb:auto:m890f8ddb]{acronym-label="symb:auto:m890f8ddb" acronym-form="singular+short"} октантов через [symb:auto:md4b2a385]{acronym-label="symb:auto:md4b2a385" acronym-form="singular+short"} упорядоченных пар открытых октантов, порядок [symb:auto:m8d698cb1]{acronym-label="symb:auto:m8d698cb1" acronym-form="singular+short"}).

        Умножение числителя [(24)](#eq:alpha-tvac-numer) и знаменателя [(24)](#eq:alpha-gamma-denom) на общий целый знаменатель [symb:auto:m49e90e87]{acronym-label="symb:auto:m49e90e87" acronym-form="singular+short"} даёт точное представление [symb:auto:m55c34ffa]{acronym-label="symb:auto:m55c34ffa" acronym-form="singular+short"} в поле [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"} без трансцендентного числа [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"}:

        <a id="eq:alpha-fs-137"></a>

        $$
        \alpha_{\mathrm{fs}}^{-1}(d) \;=\; \frac{T_{\mathrm{vac}}(d)}{\Gamma_{\mathrm{em}}(d)} \;=\; \frac{A_{\mathrm{den}}(d) + B_{\mathrm{den}}(d)\sqrt{2}}{A_{\mathrm{num}}(d) + B_{\mathrm{num}}(d)\sqrt{2}} \;=\; \frac{P_{\mathrm{rat}}(d) + Q_{\mathrm{rat}}(d)\sqrt{2}}{D_{\mathrm{rat}}(d)}, \tag{25}
        $$

        где целочисленные коэффициенты при [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} равны:

        <a id="eq:alpha-anum"></a><a id="eq:alpha-bnum"></a><a id="eq:alpha-aden"></a><a id="eq:alpha-bden"></a>

        $$
        \begin{aligned}
         A_{\mathrm{num}}(3) &= \frac{d_{\mathrm{in}}(\square)}{2}\bigl(N_{\mathrm{tri}}(3) - 1\bigr)\widehat{M}(3)^2 \;=\; 131\,726, \\
         B_{\mathrm{num}}(3) &= \frac{d_{\mathrm{in}}(\square)}{2}\bigl(N_{\mathrm{tri}}(3) - 1\bigr)^2\widehat{M}(3)^3 \;=\; 89\,441\,954, \\
         A_{\mathrm{den}}(3) &= d_{\mathrm{in}}(\square)\Bigl(\bigl(N_{\mathrm{tri}}(3) - 1\bigr)^2\widehat{M}(3)^4 - N_{\mathrm{tri}}(3)\Bigr) \;=\; 17\,351\,739\,044, \\
         B_{\mathrm{den}}(3) &= -\bigl(N_{\mathrm{tri}}(3) - 1\bigr)\widehat{M}(3) \;=\; -679, \end{aligned} \tag{26}
        $$

        что даёт десятичное значение

        <a id="eq:alpha-numeric-codata"></a>

        $$
        \alpha_{\mathrm{fs}}^{-1}(3) \;=\; \frac{17\,351\,739\,044 - 679\sqrt{2}}{131\,726 + 89\,441\,954\sqrt{2}} \;=\; 137{,}035\,999\,187\dots \tag{27}
        $$

        (экспериментальное значение CODATA-2022: [symb:auto:m3a55fafd]{acronym-label="symb:auto:m3a55fafd" acronym-form="singular+short"}, расхождение 0,47 стандартного отклонения).

    3.  **Жордановы замки [symb:SL2Z]{acronym-label="symb:SL2Z" acronym-form="singular+short"} и подъём на кривую рода [symb:auto:m5725cf6a]{acronym-label="symb:auto:m5725cf6a" acronym-form="singular+short"}:** целочисленность нормированных матриц перехода [symb:auto:me423cf9a]{acronym-label="symb:auto:me423cf9a" acronym-form="singular+short"} ([symb:auto:me12141d2]{acronym-label="symb:auto:me12141d2" acronym-form="singular+short"}, `thm6`, `thm15`) выделяет четыре жордановых замка [symb:auto:m4702cac5]{acronym-label="symb:auto:m4702cac5" acronym-form="singular+short"}, фиксируя границу в соотношении неопределённостей Гейзенберга [symb:auto:m1593c3c4]{acronym-label="symb:auto:m1593c3c4" acronym-form="singular+short"} и поднимая сцепленные поверхностно-объёмные состояния ([symb:auto:mb2574bfa]{acronym-label="symb:auto:mb2574bfa" acronym-form="singular+short"}) на кривую 6-й степени рода [symb:auto:m37e0c14f]{acronym-label="symb:auto:m37e0c14f" acronym-form="singular+short"} ([symb:auto:me956d3bb]{acronym-label="symb:auto:me956d3bb" acronym-form="singular+short"}).

???+ success "Доказательство"

    В пункте (1) перебор подмножеств 13-вершинного графа [symb:B1_3]{acronym-label="symb:B1_3" acronym-form="singular+short"} даёт 13 вершин ([symb:K1]{acronym-label="symb:K1" acronym-form="singular+short"}), 12 радиальных и 24 поверхностных ребра ([symb:auto:m53ad657d]{acronym-label="symb:auto:m53ad657d" acronym-form="singular+short"}), 24 радиальных треугольника и 8 треугольных граней оболочки ([symb:auto:m511307df]{acronym-label="symb:auto:m511307df" acronym-form="singular+short"}) и 8 тетраэдрических 4-клик ([symb:auto:m65fadc53]{acronym-label="symb:auto:m65fadc53" acronym-form="singular+short"}, по одной в каждом октанте), откуда [symb:auto:m844bd478]{acronym-label="symb:auto:m844bd478" acronym-form="singular+short"}. Прямое перемножение [symb:auto:m455948a7]{acronym-label="symb:auto:m455948a7" acronym-form="singular+short"} матриц [(18)](#eq:su2-generators-matrices) даёт

    $$
    L_1 L_2 - L_2 L_1 \;=\; \begin{pmatrix} 0 & 0 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} - \begin{pmatrix} 0 & 1 & 0 \\ 0 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \;=\; \begin{pmatrix} 0 & -1 & 0 \\ 1 & 0 & 0 \\ 0 & 0 & 0 \end{pmatrix} \;=\; L_3,
    $$

    и циклически [symb:auto:m40677283]{acronym-label="symb:auto:m40677283" acronym-form="singular+short"}, [symb:auto:mdfdd1d38]{acronym-label="symb:auto:mdfdd1d38" acronym-form="singular+short"}. Для матричных единиц [symb:auto:m0e01f421]{acronym-label="symb:auto:m0e01f421" acronym-form="singular+short"} имеем [symb:auto:mf3d6442d]{acronym-label="symb:auto:mf3d6442d" acronym-form="singular+short"}, откуда [symb:auto:mf4e2134b]{acronym-label="symb:auto:mf4e2134b" acronym-form="singular+short"} при [symb:auto:m1c3d61d8]{acronym-label="symb:auto:m1c3d61d8" acronym-form="singular+short"} и [symb:auto:mf61009ee]{acronym-label="symb:auto:mf61009ee" acronym-form="singular+short"}, что доказывает [(20)](#eq:su3-comm-step)–[(20)](#eq:su3-comm-cartan).

    В пункте (2) умножение каждого слагаемого в [(24)](#eq:alpha-gamma-denom) и [(24)](#eq:alpha-tvac-numer) на [symb:auto:mdc564ec8]{acronym-label="symb:auto:mdc564ec8" acronym-form="singular+short"} переводит [symb:auto:mf54db5ea]{acronym-label="symb:auto:mf54db5ea" acronym-form="singular+short"} в [symb:auto:m67a46802]{acronym-label="symb:auto:m67a46802" acronym-form="singular+short"}, а [symb:auto:m1ff1b2e9]{acronym-label="symb:auto:m1ff1b2e9" acronym-form="singular+short"} — в [symb:auto:m3f124024]{acronym-label="symb:auto:m3f124024" acronym-form="singular+short"} с коэффициентами [(26)](#eq:alpha-anum)–[(26)](#eq:alpha-bden). Умножение числителя и знаменателя [(25)](#eq:alpha-fs-137) на сопряжённый элемент [symb:auto:mf15ed57c]{acronym-label="symb:auto:mf15ed57c" acronym-form="singular+short"} в поле [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"} даёт рационализованную форму [symb:auto:m602bdf11]{acronym-label="symb:auto:m602bdf11" acronym-form="singular+short"} со знаменателем Пелля [symb:auto:m5d8580a7]{acronym-label="symb:auto:m5d8580a7" acronym-form="singular+short"}. ◻

## Полная восходящая лестница от первого рождения вихря ([symb:auto:mcab4ae43]{acronym-label="symb:auto:mcab4ae43" acronym-form="singular+short"}) до нашего времени: бариогенезис, 13-узловой ротор электрона, спектр частиц, ядра, планетогенез, биосфера, кортикальная колонка и квантовая инженерия {#sec:complete-bottom-up-ladder}

Установив регистр ячейки [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}, оболочку кубооктаэдра [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"}, закон эволюции Верле, алгебру Ли [symb:gSM]{acronym-label="symb:gSM" acronym-form="singular+short"} и постоянную тонкой структуры [symb:auto:m5cf02ddd]{acronym-label="symb:auto:m5cf02ddd" acronym-form="singular+short"}, проследим всю непрерывную хронологическую и структурную лестницу модели от начального такта [symb:auto:mfee440f6]{acronym-label="symb:auto:mfee440f6" acronym-form="singular+short"} и первого рождения вихря до нашего времени.

<a id="thm:first-vortex-birth-iv263"></a>
!!! note "Теорема 7 (Эпоха 0–1 ([symb:auto:m6ab1af96]{acronym-label='symb:auto:m6ab1af96' acronym-form='singular+short'}). Затравочное состояние Каталана [symb:auto:mb393ea0e]{acronym-label='symb:auto:mb393ea0e' acronym-form='singular+short'})"

    На трёхмерной решётке [symb:Z3]{acronym-label="symb:Z3" acronym-form="singular+short"} под действием оператора эволюции поля [symb:G3]{acronym-label="symb:G3" acronym-form="singular+short"} (`fieldStepOp 3` в ) выполняются следующие точные законы:

    1.  **Единственное 9-битное затравочное число Каталана [symb:auto:mb393ea0e]{acronym-label="symb:auto:mb393ea0e" acronym-form="singular+short"} при [symb:auto:mfee440f6]{acronym-label="symb:auto:mfee440f6" acronym-form="singular+short"}:** сумма потолка Паули [symb:auto:meb72e1cb]{acronym-label="symb:auto:meb72e1cb" acronym-form="singular+short"} и числа октантов [symb:auto:md3ee78cc]{acronym-label="symb:auto:md3ee78cc" acronym-form="singular+short"} за вычетом вакуумного кванта центра [symb:auto:m7691cfac]{acronym-label="symb:auto:m7691cfac" acronym-form="singular+short"} определяет простое 9-битное затравочное число

        <a id="eq:iv263-seed-def"></a>

        $$
        \mathrm{IV}(3) \;=\; \Phi_{\mathrm{Pauli}}(3) + N_{\mathrm{tri}}(3) - \mu_{\mathrm{vac}}(3) \;=\; 256 + 8 - 1 \;=\; 263, \tag{28}
        $$

        старший бит которого равен [symb:auto:meb72e1cb]{acronym-label="symb:auto:meb72e1cb" acronym-form="singular+short"}, а младшая октантная маска равна [symb:auto:m3bb63343]{acronym-label="symb:auto:m3bb63343" acronym-form="singular+short"} (активируя 7 из 8 октантов внутри шара нуклеации [symb:auto:md107d71f]{acronym-label="symb:auto:md107d71f" acronym-form="singular+short"} с амплитудой [symb:auto:m4e290f8f]{acronym-label="symb:auto:m4e290f8f" acronym-form="singular+short"} и фоновым градиентом [symb:auto:mcec122f4]{acronym-label="symb:auto:mcec122f4" acronym-form="singular+short"}).

    2.  **Тишина внутри октантов, киральный храповик доменной стенки на [symb:auto:mfee440f6]{acronym-label="symb:auto:mfee440f6" acronym-form="singular+short"} и три теоремы абляции:** на начальном поле [symb:auto:mc32e9c73]{acronym-label="symb:auto:mc32e9c73" acronym-form="singular+short"} внутри любого однородного октанта (в узле [symb:auto:mf842da57]{acronym-label="symb:auto:mf842da57" acronym-form="singular+short"}) нечётный ток голономии равен нулю ([symb:auto:mce94486e]{acronym-label="symb:auto:mce94486e" acronym-form="singular+short"}), а сырая фаза ворот строго подпороговая ([symb:auto:m50ed3353]{acronym-label="symb:auto:m50ed3353" acronym-form="singular+short"}), вследствие чего мёртвая зона Гейзенберга обращает шаг ворот в точный нуль ([symb:auto:m18e5bfd0]{acronym-label="symb:auto:m18e5bfd0" acronym-form="singular+short"} — неподвижная точка гомеостаза). Поперёк плоской доменной стенки [symb:auto:m3be36044]{acronym-label="symb:auto:m3be36044" acronym-form="singular+short"} чётные голономии совпадают, нечётные токи взаимно сокращаются, а целочисленное деление с округлением вниз (`fdiv`) порождает ненулевую киральную сумму импульсов ворот:

        <a id="eq:domain-wall-chiral-asymmetry"></a>

        $$
        \Phi_{\mathrm{field}}^{(0)}(0, 2, 2) + \Phi_{\mathrm{field}}^{(0)}(-1, 2, 2) \;=\; -1 \;\ne\; 0. \tag{29}
        $$

        Три теоремы абляции доказывают, что: (а) снижение порога Гейзенберга с 41 до 15 разрушает тишину внутри октантов; (б) замена `fdiv` на усечение к нулю `tdiv` обнуляет сумму [(29)](#eq:domain-wall-chiral-asymmetry) и уничтожает киральную асимметрию материи и антиматерии; (в) удаление вакуумного пола [symb:auto:m0a84991c]{acronym-label="symb:auto:m0a84991c" acronym-form="singular+short"} из знаменателя ворот приводит на такте [symb:auto:m81980878]{acronym-label="symb:auto:m81980878" acronym-form="singular+short"} в узле [symb:auto:mcdf17d1c]{acronym-label="symb:auto:mcdf17d1c" acronym-form="singular+short"} к отрицательному знаменателю [symb:auto:m7e0a9863]{acronym-label="symb:auto:m7e0a9863" acronym-form="singular+short"} и разрушает рождение вихря.

    3.  **Первое рождение вихревого плакета [symb:K3]{acronym-label="symb:K3" acronym-form="singular+short"} на такте [symb:auto:maf03d3aa]{acronym-label="symb:auto:maf03d3aa" acronym-form="singular+short"}, перепись 86 вихревых плакетов, бариогенезис [symb:etaB]{acronym-label="symb:etaB" acronym-form="singular+short"} и первичный нуклеосинтез (BBN):** на центральном трёхоктантном стыке [symb:auto:m2e19a660]{acronym-label="symb:auto:m2e19a660" acronym-form="singular+short"} вихревое число обмотки ориентированного плакета равно нулю на тактах [symb:auto:mfee440f6]{acronym-label="symb:auto:mfee440f6" acronym-form="singular+short"} и [symb:auto:m81980878]{acronym-label="symb:auto:m81980878" acronym-form="singular+short"}, а на втором такте [symb:auto:m904273a1]{acronym-label="symb:auto:m904273a1" acronym-form="singular+short"} скачок ветви Паули рождает первый единичный квантовый вихрь:

        <a id="eq:first-vortex-birth-t2"></a>

        $$
        w_{xy}^{(0)}(-1,-1,0) = 0, \qquad
         w_{xy}^{(1)}(-1,-1,0) = 0, \qquad
         w_{xy}^{(2)}(-1,-1,0) = +1, \qquad
         \mathcal{B}_{xy}^{(2)}(-1,-1,0) = 512. \tag{30}
        $$

        Полная трёхмерная перепись решётки на такте [symb:auto:maf03d3aa]{acronym-label="symb:auto:maf03d3aa" acronym-form="singular+short"} (`runFull3DCensusIV263 3`) фиксирует рождение [symb:auto:m849d2940]{acronym-label="symb:auto:m849d2940" acronym-form="singular+short"} вихревых плакетов в плоскости [symb:xy]{acronym-label="symb:xy" acronym-form="singular+short"}, [symb:auto:m849d2940]{acronym-label="symb:auto:m849d2940" acronym-form="singular+short"} в плоскости [symb:yz]{acronym-label="symb:yz" acronym-form="singular+short"} и [symb:auto:m9e947386]{acronym-label="symb:auto:m9e947386" acronym-form="singular+short"} в плоскости [symb:xz]{acronym-label="symb:xz" acronym-form="singular+short"} — суммарно

        <a id="eq:t2-86-vortex-plaquettes"></a>

        $$
        N_{\mathrm{vortex}}^{(t=2)}(3) \;=\; 26 + 26 + 34 \;=\; 86 \;=\; N_{\mathrm{sq}}(3)\,N_\varphi(3) + N_{\mathrm{tri}}(3) \;=\; Z(\mathrm{Rn}) \tag{31}
        $$

        вихревых плакетов, замкнутых в вихревые кольца с тождественно нулевой дивергенцией магнитных монополей ([symb:auto:md597535d]{acronym-label="symb:auto:md597535d" acronym-form="singular+short"}) в каждом кубе 3D-решётки. Киральный избыток 8 октантов и [symb:auto:m7c300d35]{acronym-label="symb:auto:m7c300d35" acronym-form="singular+short"} активных мод на [symb:auto:m8f7240a3]{acronym-label="symb:auto:m8f7240a3" acronym-form="singular+short"} спинор-октантных каналах определяет барионную асимметрию Вселенной и тождество деления с остатком для первичной массовой доли гелия-4 ([symb:auto:m29bf79ca]{acronym-label="symb:auto:m29bf79ca" acronym-form="singular+short"}) в первичном нуклеосинтезе (BBN):

        <a id="eq:eta-b-and-bbn-yp"></a>

        $$
        \eta_B \;=\; \frac{45}{208}\,\alpha_{\mathrm{fs}}^4 \;\approx\; 6{,}12\times 10^{-10}, \qquad
         208 \;=\; 4 \times 45 + 28, \qquad
         Y_p \;=\; \frac{45}{208 - 26} \;=\; \frac{45}{182} \;\approx\; 0{,}24725. \tag{32}
        $$

???+ success "Доказательство"

    Равенство [(28)](#eq:iv263-seed-def) следует из [symb:auto:mec3796fe]{acronym-label="symb:auto:mec3796fe" acronym-form="singular+short"}. Прямое вычисление оператора [symb:auto:mf1bc6221]{acronym-label="symb:auto:mf1bc6221" acronym-form="singular+short"} при [symb:auto:mfbabe324]{acronym-label="symb:auto:mfbabe324" acronym-form="singular+short"} проверяет [symb:auto:m3df84393]{acronym-label="symb:auto:m3df84393" acronym-form="singular+short"}, равенство [(29)](#eq:domain-wall-chiral-asymmetry), рождение вихря [(30)](#eq:first-vortex-birth-t2) на такте [symb:auto:maf03d3aa]{acronym-label="symb:auto:maf03d3aa" acronym-form="singular+short"} и перепись [symb:auto:m7109d568]{acronym-label="symb:auto:m7109d568" acronym-form="singular+short"} плакетов при нулевой кубической дивергенции во всех узлах (`native_decide` в ). Наконец, [symb:auto:mb4a95fed]{acronym-label="symb:auto:mb4a95fed" acronym-form="singular+short"} и [symb:auto:m467ad2a6]{acronym-label="symb:auto:m467ad2a6" acronym-form="singular+short"} дают [(32)](#eq:eta-b-and-bbn-yp). ◻

<a id="thm:electron-rotor-complete-quantization"></a>
!!! note "Теорема 8 (Этаж 1 и полное квантование: 13-узловой одетый ротор электрона)"

    На причинном ядре [symb:auto:m558695c4]{acronym-label="symb:auto:m558695c4" acronym-form="singular+short"} с однотактовым спинорным бюджетом ячейки [symb:auto:mfb4f7e85]{acronym-label="symb:auto:mfb4f7e85" acronym-form="singular+short"} бит и двухтактовым динамическим бюджетом фазового пространства [symb:auto:mcc169893]{acronym-label="symb:auto:mcc169893" acronym-form="singular+short"} бита выполняются следующие законы:

    1.  **Минимальный радиус [symb:auto:varepsilon]{acronym-label="symb:auto:varepsilon" acronym-form="singular+short"}-ореола [symb:auto:m5fe9e9e6]{acronym-label="symb:auto:m5fe9e9e6" acronym-form="singular+short"} и разбиение 13-узлового ротора электрона [symb:auto:me08f3526]{acronym-label="symb:auto:me08f3526" acronym-form="singular+short"}:** поскольку фазовый шаг за полный оборот по 12 соседям первой сферы превышает порог Гейзенберга ([symb:auto:m40ae3b30]{acronym-label="symb:auto:m40ae3b30" acronym-form="singular+short"}), элементарный единичный заряд [symb:auto:m2bedeb81]{acronym-label="symb:auto:m2bedeb81" acronym-form="singular+short"} не может быть локализован в одной изолированной вершине и неизбежно возбуждает всю первую координационную сферу [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} из 12 соседей ([symb:auto:m5fe9e9e6]{acronym-label="symb:auto:m5fe9e9e6" acronym-form="singular+short"}). Относительно любой опорной вершины оболочки [symb:auto:m04ab9005]{acronym-label="symb:auto:m04ab9005" acronym-form="singular+short"} все 13 узлов одетого кластера электрона [symb:B1_3]{acronym-label="symb:B1_3" acronym-form="singular+short"} разбиваются по квадрату евклидова расстояния [symb:auto:m4f419e10]{acronym-label="symb:auto:m4f419e10" acronym-form="singular+short"} на четыре слоя:

        <a id="eq:electron-13-partition"></a>

        $$
        N_\varphi(3) \;=\; 1_{\mathrm{core}} \;+\; d_{\mathrm{in}}(V) \;+\; d_{\mathrm{same}}(V) \;+\; d_{\mathrm{out}}(V) \;=\; 1 + 1 + 4 + 7 \;=\; 13, \tag{33}
        $$

        где [symb:auto:mf6a0cf79]{acronym-label="symb:auto:mf6a0cf79" acronym-form="singular+short"} — центральный узел [symb:auto:me8eeeacb]{acronym-label="symb:auto:me8eeeacb" acronym-form="singular+short"}, [symb:auto:mc492cee1]{acronym-label="symb:auto:mc492cee1" acronym-form="singular+short"} — сама опорная вершина [symb:auto:m2ba313ff]{acronym-label="symb:auto:m2ba313ff" acronym-form="singular+short"} ([symb:auto:md1739cdc]{acronym-label="symb:auto:md1739cdc" acronym-form="singular+short"}), [symb:auto:mdfb1cce2]{acronym-label="symb:auto:mdfb1cce2" acronym-form="singular+short"} — четыре смежные вершины оболочки на расстоянии [symb:auto:mf34f16d9]{acronym-label="symb:auto:mf34f16d9" acronym-form="singular+short"}, а [symb:auto:m1e21861d]{acronym-label="symb:auto:m1e21861d" acronym-form="singular+short"} — семь несмежных вершин оболочки на расстоянии [symb:auto:m0a883adc]{acronym-label="symb:auto:m0a883adc" acronym-form="singular+short"}.

    2.  **Расслоение Вейля и полное квантование всех восьми физических наблюдаемых:** каждая фаза кольца [symb:auto:m6b26240a]{acronym-label="symb:auto:m6b26240a" acronym-form="singular+short"} взаимно-однозначно раскладывается по формуле [symb:auto:mc166f585]{acronym-label="symb:auto:mc166f585" acronym-form="singular+short"} на номер октантного уровня [symb:auto:mec085ce4]{acronym-label="symb:auto:mec085ce4" acronym-form="singular+short"} и мантиссу [symb:auto:maf21d6c2]{acronym-label="symb:auto:maf21d6c2" acronym-form="singular+short"} ([symb:auto:mebfc3fdc]{acronym-label="symb:auto:mebfc3fdc" acronym-form="singular+short"}). На [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носителе не существует ни одной континуальной наблюдаемой:

        -   конфигурационный и динамический битовые бюджеты ячейки целые: [symb:auto:m7aea604c]{acronym-label="symb:auto:m7aea604c" acronym-form="singular+short"} и [symb:auto:m7acb2a31]{acronym-label="symb:auto:m7acb2a31" acronym-form="singular+short"};

        -   амплитуда ограничена снизу вакуумным полом [symb:auto:m7691cfac]{acronym-label="symb:auto:m7691cfac" acronym-form="singular+short"}, а плотность энергии четверти круга — величиной [symb:auto:mb7ad1c74]{acronym-label="symb:auto:mb7ad1c74" acronym-form="singular+short"};

        -   число излучённых квантов энергии строго целое [symb:auto:mfc757dc5]{acronym-label="symb:auto:mfc757dc5" acronym-form="singular+short"} при полном запрете дробных квантов ниже порога [symb:auto:mf6128002]{acronym-label="symb:auto:mf6128002" acronym-form="singular+short"};

        -   скачки импульсного переноса на рёбрах квантованы значениями [symb:auto:ma7c4289e]{acronym-label="symb:auto:ma7c4289e" acronym-form="singular+short"} во всех [symb:auto:m087d5885]{acronym-label="symb:auto:m087d5885" acronym-form="singular+short"} относительных углах;

        -   калибровочный поток через плакет кратен периоду кольца [symb:auto:mf46fec0b]{acronym-label="symb:auto:mf46fec0b" acronym-form="singular+short"}, а спинорный полуоборот +256 является инволюцией порядка 2 (двулистное накрытие [symb:auto:m2ea853fc]{acronym-label="symb:auto:m2ea853fc" acronym-form="singular+short"} такта);

        -   на любом барионном треугольнике [symb:K3]{acronym-label="symb:K3" acronym-form="singular+short"} распределение целого заряда ячейки [symb:auto:md67da383]{acronym-label="symb:auto:md67da383" acronym-form="singular+short"} между [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} вершинами в спиновой пропорции Паули [symb:auto:m84888f79]{acronym-label="symb:auto:m84888f79" acronym-form="singular+short"} ([symb:auto:maeed62fc]{acronym-label="symb:auto:maeed62fc" acronym-form="singular+short"}) даёт эффективные партонные веса [symb:auto:mc73f3a34]{acronym-label="symb:auto:mc73f3a34" acronym-form="singular+short"} и [symb:auto:mba4700d0]{acronym-label="symb:auto:mba4700d0" acronym-form="singular+short"}, складывающиеся в целые заряды барионов [symb:auto:mb8b67055]{acronym-label="symb:auto:mb8b67055" acronym-form="singular+short"}, [symb:auto:m701f7079]{acronym-label="symb:auto:m701f7079" acronym-form="singular+short"}, [symb:auto:m3d5fcbf7]{acronym-label="symb:auto:m3d5fcbf7" acronym-form="singular+short"}, [symb:auto:m15a92dc7]{acronym-label="symb:auto:m15a92dc7" acronym-form="singular+short"};

        -   гравитационный импеданс узла строго положителен [symb:auto:m07c6e43e]{acronym-label="symb:auto:m07c6e43e" acronym-form="singular+short"}, а число элементарных ячеек в макро-ячейке Вигнера–Зейтца является точным кубом [symb:auto:m0a66ac53]{acronym-label="symb:auto:m0a66ac53" acronym-form="singular+short"}.

???+ success "Доказательство"

    В пункте (1) вычисление квадрата расстояния [symb:auto:m0800075f]{acronym-label="symb:auto:m0800075f" acronym-form="singular+short"} по 12 вершинам [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} даёт 0 в вершине [symb:auto:m9b60b416]{acronym-label="symb:auto:m9b60b416" acronym-form="singular+short"} (1 узел), 2 в четырёх соседях по общим треугольникам [symb:auto:m5102a63c]{acronym-label="symb:auto:m5102a63c" acronym-form="singular+short"} и [symb:auto:m42c699d6]{acronym-label="symb:auto:m42c699d6" acronym-form="singular+short"} (4 узла) и значения [symb:auto:m01a46d41]{acronym-label="symb:auto:m01a46d41" acronym-form="singular+short"} в оставшихся 7 вершинах, откуда [symb:auto:m92de05fb]{acronym-label="symb:auto:m92de05fb" acronym-form="singular+short"}. В пункте (2) деление с остатком на [symb:auto:mf57a3b34]{acronym-label="symb:auto:mf57a3b34" acronym-form="singular+short"} на интервале [symb:auto:m411e9253]{acronym-label="symb:auto:m411e9253" acronym-form="singular+short"} устанавливает биекцию [symb:auto:mebfc3fdc]{acronym-label="symb:auto:mebfc3fdc" acronym-form="singular+short"}, а суммирование [symb:auto:mc73f3a34]{acronym-label="symb:auto:mc73f3a34" acronym-form="singular+short"} и [symb:auto:mba4700d0]{acronym-label="symb:auto:mba4700d0" acronym-form="singular+short"} по тройкам [symb:auto:m8def131b]{acronym-label="symb:auto:m8def131b" acronym-form="singular+short"}, [symb:auto:m57fe56af]{acronym-label="symb:auto:m57fe56af" acronym-form="singular+short"}, [symb:auto:mf278bb47]{acronym-label="symb:auto:mf278bb47" acronym-form="singular+short"} и [symb:auto:m3a4abe3b]{acronym-label="symb:auto:m3a4abe3b" acronym-form="singular+short"} даёт [symb:auto:md201d22e]{acronym-label="symb:auto:md201d22e" acronym-form="singular+short"}, [symb:auto:m71e98dee]{acronym-label="symb:auto:m71e98dee" acronym-form="singular+short"}, [symb:auto:ma9a8f6c5]{acronym-label="symb:auto:ma9a8f6c5" acronym-form="singular+short"} и [symb:auto:md7056a83]{acronym-label="symb:auto:md7056a83" acronym-form="singular+short"}. ◻

<a id="thm:complete-sm-particle-atlas"></a>
!!! note "Теорема 9 (Этаж 2. Полный вихревой атлас Стандартной модели на [symb:C13]{acronym-label='symb:C13' acronym-form='singular+short'}: три поколения лептонов)"

    На 13-узловом кликовом комплексе [symb:C13]{acronym-label="symb:C13" acronym-form="singular+short"} с геометрическим отношением сфер кубооктаэдра [symb:auto:me9313691]{acronym-label="symb:auto:me9313691" acronym-form="singular+short"}, квантом упаковки одного ребра [symb:auto:m2074bc0b]{acronym-label="symb:auto:m2074bc0b" acronym-form="singular+short"} и электрослабой полкой [symb:auto:m92003034]{acronym-label="symb:auto:m92003034" acronym-form="singular+short"} ([symb:auto:m7d99aabc]{acronym-label="symb:auto:m7d99aabc" acronym-form="singular+short"}):

    1.  **Три поколения заряженных лептонов [symb:auto:m852c2678]{acronym-label="symb:auto:m852c2678" acronym-form="singular+short"}, точный инвариант Койде [symb:auto:m15d60d32]{acronym-label="symb:auto:m15d60d32" acronym-form="singular+short"} и матрица смешивания нейтрино PMNS:** масса одетого электрона равна [symb:auto:m57b915f1]{acronym-label="symb:auto:m57b915f1" acronym-form="singular+short"}. На [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} пространственных стеках поколений [symb:auto:m14ee9c27]{acronym-label="symb:auto:m14ee9c27" acronym-form="singular+short"} с начальным спинорным сдвигом на битовом регистре ячейки [symb:auto:mb4c5b216]{acronym-label="symb:auto:mb4c5b216" acronym-form="singular+short"} амплитуды лептонов [symb:auto:m3bc21df0]{acronym-label="symb:auto:m3bc21df0" acronym-form="singular+short"} тождественно удовлетворяют инварианту Койде:

        <a id="eq:koide-two-thirds"></a>

        $$
        Q_{\mathrm{Koide}}(3) \;=\; \frac{m_e + m_\mu + m_\tau}{\bigl(\sqrt{m_e} + \sqrt{m_\mu} + \sqrt{m_\tau}\bigr)^2} \;=\; \frac{1 + (2\kappa_{\mathrm{geom}}^2)^{-1}}{d} \;=\; \frac{d - 1}{d} \;=\; \frac{2}{3} \tag{34}
        $$

        ([symb:auto:m6983c24f]{acronym-label="symb:auto:m6983c24f" acronym-form="singular+short"}, PDG: 206,7683; [symb:auto:m7e7fb39c]{acronym-label="symb:auto:m7e7fb39c" acronym-form="singular+short"}, PDG: 3477,23), а доли слоёв разбиения ротора электрона [symb:auto:mc5868699]{acronym-label="symb:auto:mc5868699" acronym-form="singular+short"} в [symb:auto:md81e0afd]{acronym-label="symb:auto:md81e0afd" acronym-form="singular+short"} и в третьей координационной сфере [symb:auto:m65498ce9]{acronym-label="symb:auto:m65498ce9" acronym-form="singular+short"} определяют три угла смешивания нейтрино PMNS:

        <a id="eq:pmns-angles-exact"></a>

        $$
        \sin^2\theta_{12}^{\mathrm{PMNS}} \;=\; \frac{d_{\mathrm{same}}(V)}{N_\varphi(3)} \;=\; \frac{4}{13}, \qquad
         \sin^2\theta_{23}^{\mathrm{PMNS}} \;=\; \frac{d_{\mathrm{out}}(V)}{N_\varphi(3)} \;=\; \frac{7}{13}, \qquad
         \sin^2\theta_{13}^{\mathrm{PMNS}} \;=\; \frac{1 + d_{\mathrm{in}}(V)}{S_3(3)} \;=\; \frac{2}{92} \;=\; \frac{1}{46}. \tag{35}
        $$

    2.  **Три ортогональные плоскости цвета на [symb:K3]{acronym-label="symb:K3" acronym-form="singular+short"}, шесть кварковых ступеней масс [symb:auto:m20a0a924]{acronym-label="symb:auto:m20a0a924" acronym-form="singular+short"} и матрица CKM из разложения [symb:auto:m284e491b]{acronym-label="symb:auto:m284e491b" acronym-form="singular+short"}:** в каждом радиальном барионном треугольнике [symb:auto:mc495cffa]{acronym-label="symb:auto:mc495cffa" acronym-form="singular+short"} три его ребра [symb:auto:m1a04461c]{acronym-label="symb:auto:m1a04461c" acronym-form="singular+short"}, [symb:auto:me0f03197]{acronym-label="symb:auto:me0f03197" acronym-form="singular+short"} и [symb:auto:m5ac72ca5]{acronym-label="symb:auto:m5ac72ca5" acronym-form="singular+short"} лежат в трёх взаимно перпендикулярных координатных плоскостях (геометрическая природа [symb:auto:m26bee8fa]{acronym-label="symb:auto:m26bee8fa" acronym-form="singular+short"} цветов кварков и конфайнмента при растяжении вершины). Отношения токовых масс лёгких кварков к [symb:me]{acronym-label="symb:me" acronym-form="singular+short"} равны квадратам числителя заряда [symb:auto:mf1fa651a]{acronym-label="symb:auto:mf1fa651a" acronym-form="singular+short"} и числа вершин треугольника [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"}, сумма квадратов которых равна гауссову простому числу Кулона [symb:auto:me92042ba]{acronym-label="symb:auto:me92042ba" acronym-form="singular+short"}:

        <a id="eq:quark-ud-97"></a><a id="eq:quark-scbt-ladder"></a>

        $$
        \begin{aligned}
         \frac{m_u}{m_e} &= n_u^2 \;=\; d_{\mathrm{in}}(\square) \;=\; 4, \qquad
         \frac{m_d}{m_e} \;=\; d^2 \;=\; \mathrm{mod\_bits}(3) \;=\; 9, \qquad
         \left(\frac{m_u}{m_e}\right)^2 + \left(\frac{m_d}{m_e}\right)^2 \;=\; 4^2 + 9^2 \;=\; 97 \;=\; \widehat{M}(3), \\
         \frac{m_p}{m_s} &= |V_{O_2}(3)| - 2 \;=\; 10, \qquad
         \frac{m_c}{m_p} \;=\; \frac{d + 1}{d} \;=\; \frac{4}{3}, \qquad
         \frac{m_b}{\alpha_{\mathrm{fs}}\,v} \;=\; \frac{N_{\mathrm{tri}}(3) - 1}{d} \;=\; \frac{7}{3}, \qquad
         \left(\frac{m_t^{(\mathrm{bare})}}{v}\right)^2 \;=\; \kappa_{\mathrm{geom}}^2 \;=\; \frac{1}{2}. \end{aligned} \tag{36}
        $$

        Проекция гауссова множителя [symb:auto:m6523fc71]{acronym-label="symb:auto:m6523fc71" acronym-form="singular+short"} числа [symb:auto:me92042ba]{acronym-label="symb:auto:me92042ba" acronym-form="singular+short"} на [symb:auto:m849d2940]{acronym-label="symb:auto:m849d2940" acronym-form="singular+short"} спинорных состояний ядра [symb:B1_3]{acronym-label="symb:B1_3" acronym-form="singular+short"} задаёт все четыре параметра Вольфенштейна матрицы CKM и барионную асимметрию Вселенной [symb:etaB]{acronym-label="symb:etaB" acronym-form="singular+short"}:

        <a id="eq:ckm-wolfenstein-exact"></a>

        $$
        \lambda_{\mathrm{CKM}} \;=\; \frac{d_{\mathrm{out}}(E)(N_{\mathrm{tri}}(3)-1)}{|V_{O_2}(3)|\,N_\varphi(3)} \;=\; \frac{35}{156}, \qquad
         A_{\mathrm{CKM}} \;=\; \frac{5}{6}, \qquad
         \bar{\rho} + i\bar{\eta} \;=\; \frac{4 + 9i}{26}, \qquad
         \eta_B \;=\; \bar{\eta}\,\frac{d_{\mathrm{out}}(E)}{N_{\mathrm{tri}}(3)}\,\alpha_{\mathrm{fs}}^4 \;=\; \frac{45}{208}\,\alpha_{\mathrm{fs}}^4. \tag{37}
        $$

    3.  **Магнитные моменты протона, нейтрона и дейтрона, разность масс нуклонов, электрослабые бозоны и каналы слабых распадов:** каждая из [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} вершин барионного треугольника [symb:K3]{acronym-label="symb:K3" acronym-form="singular+short"} отдаёт в упаковку оболочки один квант [symb:auto:mc646dba5]{acronym-label="symb:auto:mc646dba5" acronym-form="singular+short"}, уменьшая изоскалярную спиновую сумму нуклона до [symb:auto:md47f329a]{acronym-label="symb:auto:md47f329a" acronym-form="singular+short"} и определяя точные магнитные моменты (в ядерных магнетонах [symb:auto:m400c4f53]{acronym-label="symb:auto:m400c4f53" acronym-form="singular+short"}), разность масс нейтрона и протона, аксиальную константу [symb:auto:md3e02130]{acronym-label="symb:auto:md3e02130" acronym-form="singular+short"} и числа открытых каналов распада мюона и нейтрона:

        <a id="eq:proton-mag-moment"></a><a id="eq:neutron-mag-moment"></a><a id="eq:deuteron-np-diff"></a><a id="eq:neutron-ga"></a><a id="eq:weak-open-channels"></a>

        $$
        \begin{aligned}
         \frac{\mu_p}{\mu_N} &= d - d_{\mathrm{out}}(E)\,\delta_{\mathrm{pack}} \;=\; 3 - \frac{5}{24} \;=\; \frac{67}{24} \;\approx\; +2{,}7917 \qquad (\text{PDG: } +2{,}7928), \\
         \frac{\mu_n}{\mu_N} &= -2 + 2\,\delta_{\mathrm{pack}} \;=\; -2 + \frac{2}{24} \;=\; -\frac{23}{12} \;\approx\; -1{,}9167 \qquad (\text{PDG: } -1{,}9130), \\
         \frac{\mu_p + \mu_n}{\mu_N} &= 1 - d\,\delta_{\mathrm{pack}} \;=\; \frac{7}{8} \;=\; 0{,}8750, \qquad
         \frac{m_n - m_p}{m_e} \;=\; 2\left(\frac{\mathrm{mod\_bits}(3)}{N_{\mathrm{tri}}(3)}\right)^2 \;=\; \frac{81}{32} \;=\; 2{,}53125, \\
         g_A &= \frac{d_{\mathrm{out}}(E)}{d_{\mathrm{in}}(\square)} + \frac{1}{d\,N_\varphi(3)} \;=\; \frac{5}{4} + \frac{1}{39} \;=\; \frac{199}{156} \;\approx\; 1{,}27564 \qquad (\text{PDG: } 1{,}2754), \\
         N_{\mathrm{open}}(\mu) &= |V_{O_2}(3)|\bigl(N_{\mathrm{ring}}(3) - N_\varphi(3)\bigr) \;=\; 12 \times 499 \;=\; 5\,988, \qquad
         N_{\mathrm{open}}(n) \;=\; \frac{N_{\mathrm{HB}}(3)\bigl(|V_{O_2}(3)| - 1\bigr)}{|V_{O_2}(3)|} \;=\; \frac{231}{4}. \end{aligned} \tag{38}
        $$

        В секторе бозонов и адронных мультиплетов древесный угол Вайнберга равен [symb:auto:mc8d91610]{acronym-label="symb:auto:mc8d91610" acronym-form="singular+short"} ([symb:auto:mc465815f]{acronym-label="symb:auto:mc465815f" acronym-form="singular+short"}, с радиационной поправкой на масштабе [symb:auto:m3e3ff34a]{acronym-label="symb:auto:m3e3ff34a" acronym-form="singular+short"}: [symb:auto:mf63bd3e1]{acronym-label="symb:auto:mf63bd3e1" acronym-form="singular+short"}), затравочное отношение массы бозона Хиггса к вакуумному среднему равно [symb:auto:m71ec0a6f]{acronym-label="symb:auto:m71ec0a6f" acronym-form="singular+short"}, а размерности адронных мультиплетов равны: барионный октет [symb:auto:md3ee78cc]{acronym-label="symb:auto:md3ee78cc" acronym-form="singular+short"}, барионный декуплет [symb:auto:md861f61c]{acronym-label="symb:auto:md861f61c" acronym-form="singular+short"} ([symb:auto:mdf0b237b]{acronym-label="symb:auto:mdf0b237b" acronym-form="singular+short"}) и мезонный нонет [symb:auto:m1ff13563]{acronym-label="symb:auto:m1ff13563" acronym-form="singular+short"}.

???+ success "Доказательство"

    В пункте (1) для [symb:auto:mf561eabb]{acronym-label="symb:auto:mf561eabb" acronym-form="singular+short"} по [symb:auto:m14ee9c27]{acronym-label="symb:auto:m14ee9c27" acronym-form="singular+short"} тригонометрические тождества [symb:auto:mea1eeb7d]{acronym-label="symb:auto:mea1eeb7d" acronym-form="singular+short"} и [symb:auto:mc0f77364]{acronym-label="symb:auto:mc0f77364" acronym-form="singular+short"} дают [symb:auto:m474c6d8f]{acronym-label="symb:auto:m474c6d8f" acronym-form="singular+short"} и [symb:auto:md72b59aa]{acronym-label="symb:auto:md72b59aa" acronym-form="singular+short"}, откуда [symb:auto:m0f084617]{acronym-label="symb:auto:m0f084617" acronym-form="singular+short"}, что доказывает [(34)](#eq:koide-two-thirds) независимо от сдвига [symb:auto:mfe0c4dec]{acronym-label="symb:auto:mfe0c4dec" acronym-form="singular+short"}. Деление мощностей слоёв [symb:auto:md8d155a0]{acronym-label="symb:auto:md8d155a0" acronym-form="singular+short"} из Теоремы [Теорема 8](#thm:electron-rotor-complete-quantization)(1) на [symb:auto:md81e0afd]{acronym-label="symb:auto:md81e0afd" acronym-form="singular+short"} и [symb:auto:mdb43cdf2]{acronym-label="symb:auto:mdb43cdf2" acronym-form="singular+short"} даёт [(35)](#eq:pmns-angles-exact).

    В пункте (2) имеем [symb:auto:mc03c3943]{acronym-label="symb:auto:mc03c3943" acronym-form="singular+short"}, а сокращение дробей [symb:auto:mc11fa648]{acronym-label="symb:auto:mc11fa648" acronym-form="singular+short"}, [symb:auto:m055f8ab8]{acronym-label="symb:auto:m055f8ab8" acronym-form="singular+short"}, [symb:auto:mb64f5756]{acronym-label="symb:auto:mb64f5756" acronym-form="singular+short"} и [symb:auto:mbe0fae7f]{acronym-label="symb:auto:mbe0fae7f" acronym-form="singular+short"} даёт [(36)](#eq:quark-ud-97)–[(37)](#eq:ckm-wolfenstein-exact). В пункте (3) вычисления [symb:auto:m3f8dbfdc]{acronym-label="symb:auto:m3f8dbfdc" acronym-form="singular+short"}, [symb:auto:mdcdcc92b]{acronym-label="symb:auto:mdcdcc92b" acronym-form="singular+short"}, [symb:auto:m50ccb1fd]{acronym-label="symb:auto:m50ccb1fd" acronym-form="singular+short"}, [symb:auto:m268c525c]{acronym-label="symb:auto:m268c525c" acronym-form="singular+short"}, [symb:auto:m64d10ff2]{acronym-label="symb:auto:m64d10ff2" acronym-form="singular+short"}, [symb:auto:m3841c059]{acronym-label="symb:auto:m3841c059" acronym-form="singular+short"} и [symb:auto:m31b12a5a]{acronym-label="symb:auto:m31b12a5a" acronym-form="singular+short"} доказывают [(38)](#eq:proton-mag-moment)–[(38)](#eq:weak-open-channels). ◻

<a id="thm:floors-3-to-8-complete-ascent"></a>
!!! note "Теорема 10 (Этажи 3–8. Полное восхождение: атом водорода)"

    При восхождении от нуклонного масштаба к макроскопическому веществу и живым системам выполняются следующие замкнутые операторные законы:

    1.  **Инфракрасная [symb:auto:alphaFs]{acronym-label="symb:auto:alphaFs" acronym-form="singular+short"}-лестница, энергия связи атома водорода ([symb:auto:m1f006031]{acronym-label="symb:auto:m1f006031" acronym-form="singular+short"}) и запутанность со скоростью связи по ребру ([symb:auto:mc57413b0]{acronym-label="symb:auto:mc57413b0" acronym-form="singular+short"}):** последовательные степени [symb:auto:alphaFs]{acronym-label="symb:auto:alphaFs" acronym-form="singular+short"} связывают планковскую ячейку с электрослабой полкой [symb:auto:m997fc07a]{acronym-label="symb:auto:m997fc07a" acronym-form="singular+short"}, комптоновским шагом протона [symb:auto:me32d7450]{acronym-label="symb:auto:me32d7450" acronym-form="singular+short"}, комптоновским шагом электрона [symb:auto:mbe9ea6df]{acronym-label="symb:auto:mbe9ea6df" acronym-form="singular+short"} и первым боровским радиусом атома водорода [symb:auto:m44c54ff0]{acronym-label="symb:auto:m44c54ff0" acronym-form="singular+short"} с энергией связи основного состояния

        <a id="eq:hydrogen-binding-energy"></a>

        $$
        \frac{\mathrm{BE}_{\mathrm{H}}}{E_0} \;=\; \frac{\alpha_{\mathrm{fs}}}{2\,\kappa_{\mathrm{geom}}\,N_{a0}} \;\approx\; \frac{1}{2\,\widehat{M}(3)\,N_{a0}} \qquad (\mathrm{BE}_{\mathrm{H}} \approx 13{,}667\text{ эВ}). \tag{39}
        $$

        Вдоль диагональных рёбер [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} длины [symb:auto:m8f9baf11]{acronym-label="symb:auto:m8f9baf11" acronym-form="singular+short"} фазовая голономия распространяется с предельной скоростью связи [symb:auto:mb594d8f8]{acronym-label="symb:auto:mb594d8f8" acronym-form="singular+short"} ([symb:auto:m7b989009]{acronym-label="symb:auto:m7b989009" acronym-form="singular+short"}), определяя квантовую границу корреляций Цирельсона [symb:auto:m5b9c82ac]{acronym-label="symb:auto:m5b9c82ac" acronym-form="singular+short"}, критическое гидродинамическое число Маха Бома [symb:auto:me6ad5525]{acronym-label="symb:auto:me6ad5525" acronym-form="singular+short"} и минимальное отношение сдвиговой вязкости к энтропии [symb:auto:m0aaeb580]{acronym-label="symb:auto:m0aaeb580" acronym-form="singular+short"}.

    2.  **Рефракционная гравитация без сингулярностей [symb:auto:m940549e9]{acronym-label="symb:auto:m940549e9" acronym-form="singular+short"} ([symb:auto:ma3a1700c]{acronym-label="symb:auto:ma3a1700c" acronym-form="singular+short"}), ряд сжатия Гаусса и Грина, кавитированные гиперъядра, фазы нейтронной пасты и гало Вороного [symb:auto:mb2ff430d]{acronym-label="symb:auto:mb2ff430d" acronym-form="singular+short"} без тёмной материи:** локальный импеданс ворот [symb:auto:ma5a98948]{acronym-label="symb:auto:ma5a98948" acronym-form="singular+short"} во всех состояниях заключён между вакуумным полом [symb:auto:m394c10e5]{acronym-label="symb:auto:m394c10e5" acronym-form="singular+short"} и потолком запирания Паули

        <a id="eq:pauli-stasis-ceiling-833"></a>

        $$
        D_{\max}(3) \;=\; \bigl(1 + N_\varphi(3)\,K_P(3)\bigr)\,\varepsilon(3) \;=\; (1 + 13\times 64)\times 8\,192 \;=\; 833\,\varepsilon(3) \;=\; 6\,823\,936, \tag{40}
        $$

        где [symb:auto:m1e050187]{acronym-label="symb:auto:m1e050187" acronym-form="singular+short"}, а на горизонте Паули [symb:auto:md93de861]{acronym-label="symb:auto:md93de861" acronym-form="singular+short"} ([symb:auto:m00982da9]{acronym-label="symb:auto:m00982da9" acronym-form="singular+short"}) радиальный ток обращается в нуль ([symb:auto:me55dd786]{acronym-label="symb:auto:me55dd786" acronym-form="singular+short"}) и побитово обратимый шаг Верле сохраняет всю информацию без потерь (разрешение информационного информационного парадокса и устранение сингулярности [symb:auto:m940549e9]{acronym-label="symb:auto:m940549e9" acronym-form="singular+short"}). Число межсферных рёбер Гаусса между сферами [symb:auto:m4136a771]{acronym-label="symb:auto:m4136a771" acronym-form="singular+short"} и [symb:auto:m13fbd79c]{acronym-label="symb:auto:m13fbd79c" acronym-form="singular+short"} равно [symb:auto:ma393c5f3]{acronym-label="symb:auto:ma393c5f3" acronym-form="singular+short"} ([symb:auto:m2a73dff2]{acronym-label="symb:auto:m2a73dff2" acronym-form="singular+short"}), порождая семь канонических знаменателей ряда сжатия Гаусса и Грина [symb:auto:m2609d326]{acronym-label="symb:auto:m2609d326" acronym-form="singular+short"} при [symb:auto:m8a6833ee]{acronym-label="symb:auto:m8a6833ee" acronym-form="singular+short"}. Выше порога кавитации центрального узла [symb:auto:m7805e89a]{acronym-label="symb:auto:m7805e89a" acronym-form="singular+short"} ([symb:auto:mcfc3f0aa]{acronym-label="symb:auto:mcfc3f0aa" acronym-form="singular+short"}) полая первая сфера [symb:S1]{acronym-label="symb:S1" acronym-form="singular+short"} устойчива до [symb:auto:m82fcda88]{acronym-label="symb:auto:m82fcda88" acronym-form="singular+short"}, четвёртая сфера равна [symb:auto:m813e2944]{acronym-label="symb:auto:m813e2944" acronym-form="singular+short"}, а под внешним гравитационным давлением кора нейтронной звезды проходит три топологические фазы «ядерной пасты» ([symb:auto:m5776ee12]{acronym-label="symb:auto:m5776ee12" acronym-form="singular+short"} «ньокки» [symb:auto:mf9148913]{acronym-label="symb:auto:mf9148913" acronym-form="singular+short"} «спагетти» [symb:auto:meeb3e1f3]{acronym-label="symb:auto:meeb3e1f3" acronym-form="singular+short"} 6-слойная «лазанья» с [symb:auto:ma7ee91e6]{acronym-label="symb:auto:ma7ee91e6" acronym-form="singular+short"}). Отношение [symb:auto:m35d61e59]{acronym-label="symb:auto:m35d61e59" acronym-form="singular+short"} булевых состояний квадратной грани к [symb:auto:m92d322b1]{acronym-label="symb:auto:m92d322b1" acronym-form="singular+short"} пространственным осям даёт отношение ёмкости голономного гало Вороного и полной плотности материи к барионной без частиц тёмной материи:

        <a id="eq:voronoi-halo-16-3"></a>

        $$
        \frac{\Omega_{\mathrm{halo}}}{\Omega_b} \;=\; \frac{2^{d_{\mathrm{in}}(\square)}}{d} \;=\; \frac{16}{3} \;\approx\; 5{,}333, \qquad
         \frac{\Omega_{\mathrm{halo}} + \Omega_b}{\Omega_b} \;=\; \frac{16 + 3}{3} \;=\; \frac{19}{3} \;=\; \frac{N_\varphi(3) + N_{\mathrm{sq}}(3)}{d}. \tag{41}
        $$

    3.  **Периодическая система до 8-го периода, четыре физических предела, двухсферный перенос урана на остров стабильности [symb:auto:mc013c913]{acronym-label="symb:auto:mc013c913" acronym-form="singular+short"}, полный закон планетогенеза по 6 зонам диска, катализ [symb:auto:mc8dd3db8]{acronym-label="symb:auto:mc8dd3db8" acronym-form="singular+short"} и пары Купера [symb:auto:m9d782183]{acronym-label="symb:auto:m9d782183" acronym-form="singular+short"}:** ёмкости подоболочек [symb:auto:m788b48fa]{acronym-label="symb:auto:m788b48fa" acronym-form="singular+short"} и длины периодов Маделунга [symb:auto:m0aae89a4]{acronym-label="symb:auto:m0aae89a4" acronym-form="singular+short"} порождают благородные газы [symb:auto:ma14a3eee]{acronym-label="symb:auto:ma14a3eee" acronym-form="singular+short"}, [symb:auto:md18cd1a9]{acronym-label="symb:auto:md18cd1a9" acronym-form="singular+short"} элементов 8-го периода до критического заряда 137 (отмеченного Р. Ф. Фейнманом) и строгую иерархию физических пределов таблицы Менделеева:

        <a id="eq:periodic-table-limits-chain"></a>

        $$
        Z(\mathrm{Pb})=82 < Z(\mathrm{U})=92 < Z(\mathrm{Fl})=114 < Z(\mathrm{Og})=118 < Z(\mathrm{Ubn})=120 < Z_{\mathrm{Dirac}}^{(0)}=123 < Z_{\mathrm{fiss}}=126 < Z_{\mathrm{Feyn}}=137 < Z_{\mathrm{QED}}=172..173 < N_{\mathrm{island}}=184. \tag{42}
        $$

        Горячий синтез [symb:auto:m41847176]{acronym-label="symb:auto:m41847176" acronym-form="singular+short"} ([symb:auto:md02c1c47]{acronym-label="symb:auto:md02c1c47" acronym-form="singular+short"}) и [symb:auto:meb215662]{acronym-label="symb:auto:meb215662" acronym-form="singular+short"} ([symb:auto:m51f0ccef]{acronym-label="symb:auto:m51f0ccef" acronym-form="singular+short"}) реализуется каналами [symb:auto:m6c786056]{acronym-label="symb:auto:m6c786056" acronym-form="singular+short"}, [symb:auto:m857add52]{acronym-label="symb:auto:m857add52" acronym-form="singular+short"}, [symb:auto:m49b8253f]{acronym-label="symb:auto:m49b8253f" acronym-form="singular+short"}, [symb:auto:m85f5cf6a]{acronym-label="symb:auto:m85f5cf6a" acronym-form="singular+short"}, [symb:auto:m77c20cea]{acronym-label="symb:auto:m77c20cea" acronym-form="singular+short"}, а в столкновении двух ядер урана [symb:auto:mc4e28567]{acronym-label="symb:auto:mc4e28567" acronym-form="singular+short"} ([symb:auto:mad09eb3b]{acronym-label="symb:auto:mad09eb3b" acronym-form="singular+short"}, [symb:auto:ma32b0cfe]{acronym-label="symb:auto:ma32b0cfe" acronym-form="singular+short"}) сброс двух внутренних нейтронных сфер [symb:auto:md50cc84b]{acronym-label="symb:auto:md50cc84b" acronym-form="singular+short"} оставляет в точности магическое число нейтронов острова стабильности [symb:auto:macf41dae]{acronym-label="symb:auto:macf41dae" acronym-form="singular+short"} для пиков [symb:auto:md039cdab]{acronym-label="symb:auto:md039cdab" acronym-form="singular+short"}, [symb:auto:m861b7eaf]{acronym-label="symb:auto:m861b7eaf" acronym-form="singular+short"} и [symb:auto:m570d71ac]{acronym-label="symb:auto:m570d71ac" acronym-form="singular+short"}.

        В протопланетном диске оператор планетогенеза классифицирует все 6 зон конденсации планетных ядер и мантий по замкнутым оболочкам кубооктаэдра: (I) газовые гиганты и коричневые карлики: [symb:auto:m79a96819]{acronym-label="symb:auto:m79a96819" acronym-form="singular+short"}, [symb:auto:mf99c9265]{acronym-label="symb:auto:mf99c9265" acronym-form="singular+short"}; (II) суперионные ледяные гиганты и криогенные льды: [symb:auto:md080fa41]{acronym-label="symb:auto:md080fa41" acronym-form="singular+short"} и [symb:auto:m3a4ee8fa]{acronym-label="symb:auto:m3a4ee8fa" acronym-form="singular+short"}; (III) карбидные экзопланеты: [symb:auto:m488eb5e3]{acronym-label="symb:auto:m488eb5e3" acronym-form="singular+short"}; (IV) железо-никелевые ядра и дифференциация силикатной мантии: [symb:auto:m80ca4072]{acronym-label="symb:auto:m80ca4072" acronym-form="singular+short"} и [symb:auto:m1f0fb71a]{acronym-label="symb:auto:m1f0fb71a" acronym-form="singular+short"}; (V) эвтектические сульфидно-силицидные ядра и карбонаты глубокой мантии на второй сфере [symb:auto:ma487c7f7]{acronym-label="symb:auto:ma487c7f7" acronym-form="singular+short"}: [symb:auto:m8a836983]{acronym-label="symb:auto:m8a836983" acronym-form="singular+short"}; (VI) тугоплавкие корундовые ядра, перовскитовая мантия и хондритовый оливин: [symb:auto:mce36860a]{acronym-label="symb:auto:mce36860a" acronym-form="singular+short"} (магическая оболочка 50), [symb:auto:m2d083bdb]{acronym-label="symb:auto:m2d083bdb" acronym-form="singular+short"}, и радиогенный геодинамо-двигатель [symb:auto:m1bd8f183]{acronym-label="symb:auto:m1bd8f183" acronym-form="singular+short"} ([symb:auto:m627ce98b]{acronym-label="symb:auto:m627ce98b" acronym-form="singular+short"}, [symb:auto:m5ed6d83b]{acronym-label="symb:auto:m5ed6d83b" acronym-form="singular+short"}, [symb:auto:m12781795]{acronym-label="symb:auto:m12781795" acronym-form="singular+short"}). Синфазная фокусировка 12 лучей [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} на фазе [symb:auto:mbb658f1d]{acronym-label="symb:auto:mbb658f1d" acronym-form="singular+short"} ([symb:auto:m883f1825]{acronym-label="symb:auto:m883f1825" acronym-form="singular+short"}) снижает кулоновский барьер в

        <a id="eq:barrier-collapse-587"></a>

        $$
        \left\lfloor\frac{D_{\max}(3)}{D_{\mathrm{coh}}(3)}\right\rfloor \;=\; \left\lfloor\frac{6\,823\,936}{11\,616}\right\rfloor \;=\; 587 \;=\; 512 + 3\times 5^2 \text{ раз,} \tag{43}
        $$

        а синглетная пара Купера [symb:auto:m9d782183]{acronym-label="symb:auto:m9d782183" acronym-form="singular+short"} испытывает полный возврат фазы в эффекте Ааронова–Бома [symb:auto:m59afe378]{acronym-label="symb:auto:m59afe378" acronym-form="singular+short"} на полуобороте Паули [symb:auto:m59cb1192]{acronym-label="symb:auto:m59cb1192" acronym-form="singular+short"} с замыканием оболочек сверхпроводников [symb:auto:m0a1dff0f]{acronym-label="symb:auto:m0a1dff0f" acronym-form="singular+short"}, [symb:auto:m97fd686a]{acronym-label="symb:auto:m97fd686a" acronym-form="singular+short"}, [symb:auto:mc9d1ea22]{acronym-label="symb:auto:mc9d1ea22" acronym-form="singular+short"}, [symb:auto:mc8d904e7]{acronym-label="symb:auto:mc8d904e7" acronym-form="singular+short"} и [symb:auto:m087c5d7a]{acronym-label="symb:auto:m087c5d7a" acronym-form="singular+short"}.

    4.  **Универсальная космобиология в трёх планетарных окнах ([symb:auto:mb676f879]{acronym-label="symb:auto:mb676f879" acronym-form="singular+short"}), автономное открытие 6 биометаллов, защита 400 стыков ДНК, сквозной компилятор «фенотип [symb:auto:mc13147a1]{acronym-label="symb:auto:mc13147a1" acronym-form="singular+short"} ДНК [symb:auto:mc13147a1]{acronym-label="symb:auto:mc13147a1" acronym-form="singular+short"} белок [symb:auto:mc13147a1]{acronym-label="symb:auto:mc13147a1" acronym-form="singular+short"} орган», три режима аллометрии, кортикальная колонка мозга, межэтажный изоморфизм оболочек и кремниевый фотокаскад ([symb:auto:m2a74babd]{acronym-label="symb:auto:m2a74babd" acronym-form="singular+short"}):** делитель водородной связи [symb:auto:m175f3928]{acronym-label="symb:auto:m175f3928" acronym-form="singular+short"} задаёт три планетарных окна жизни [symb:auto:m7684136e]{acronym-label="symb:auto:m7684136e" acronym-form="singular+short"} с шагами фотонного резонанса [symb:auto:m2e27290f]{acronym-label="symb:auto:m2e27290f" acronym-form="singular+short"} и толщинами мембран [symb:auto:m87359039]{acronym-label="symb:auto:m87359039" acronym-form="singular+short"}; пептидное звено замыкает [symb:auto:mf6e20cba]{acronym-label="symb:auto:mf6e20cba" acronym-form="singular+short"}, силазановое звено — [symb:auto:m3d1e8ae0]{acronym-label="symb:auto:m3d1e8ae0" acronym-form="singular+short"}, а ароматические кольца бензола и боразина в плоскости [symb:auto:m1778cd99]{acronym-label="symb:auto:m1778cd99" acronym-form="singular+short"} — вторую сферу [symb:auto:m43df0c2b]{acronym-label="symb:auto:m43df0c2b" acronym-form="singular+short"}. Оператор `discoverBioMetalInCageOp` без внешней подсказки находит в таблице Менделеева шестёрку кофакторов металлоферментов по замыканию координационных клеток тетрапиррола [symb:auto:m440f638c]{acronym-label="symb:auto:m440f638c" acronym-form="singular+short"}, гексагистидина [symb:auto:m081c5279]{acronym-label="symb:auto:m081c5279" acronym-form="singular+short"} и тетратиолата [symb:auto:me625fab6]{acronym-label="symb:auto:me625fab6" acronym-form="singular+short"}: магний [symb:auto:md6f79e05]{acronym-label="symb:auto:md6f79e05" acronym-form="singular+short"} в хлорофилле ([symb:auto:me5cb1c94]{acronym-label="symb:auto:me5cb1c94" acronym-form="singular+short"}), кобальт [symb:auto:m3ccfe8b3]{acronym-label="symb:auto:m3ccfe8b3" acronym-form="singular+short"} в витамине [symb:auto:m51c4bcaa]{acronym-label="symb:auto:m51c4bcaa" acronym-form="singular+short"} ([symb:auto:m426a8837]{acronym-label="symb:auto:m426a8837" acronym-form="singular+short"}), никель [symb:auto:mfeb0ce88]{acronym-label="symb:auto:mfeb0ce88" acronym-form="singular+short"} в коферменте [symb:auto:mc6e7b0ec]{acronym-label="symb:auto:mc6e7b0ec" acronym-form="singular+short"} ([symb:auto:m3a07c9e5]{acronym-label="symb:auto:m3a07c9e5" acronym-form="singular+short"}, а также в криогенном метаболизме [symb:auto:mdb9f3d90]{acronym-label="symb:auto:mdb9f3d90" acronym-form="singular+short"} и термофильном [symb:auto:m45c2a587]{acronym-label="symb:auto:m45c2a587" acronym-form="singular+short"}), железо [symb:auto:mfd1c2878]{acronym-label="symb:auto:mfd1c2878" acronym-form="singular+short"} в оксигемоглобине ([symb:auto:m651b3e2a]{acronym-label="symb:auto:m651b3e2a" acronym-form="singular+short"}) и дыхательных кластерах ([symb:auto:m5e852b28]{acronym-label="symb:auto:m5e852b28" acronym-form="singular+short"}), цинк [symb:auto:ma4f95574]{acronym-label="symb:auto:ma4f95574" acronym-form="singular+short"} в цинковых пальцах транскрипции ([symb:auto:mc8a76b74]{acronym-label="symb:auto:mc8a76b74" acronym-form="singular+short"}) и молибден [symb:auto:me2662aaf]{acronym-label="symb:auto:me2662aaf" acronym-form="singular+short"} в гипертермофильном центре ([symb:auto:m97542739]{acronym-label="symb:auto:m97542739" acronym-form="singular+short"}).

        Все 20 канонических триплетных кодонов аминокислот с кето-чётностью третьего основания обратимы на [symb:auto:ma86220e7]{acronym-label="symb:auto:ma86220e7" acronym-form="singular+short"} ([symb:auto:m7f28718c]{acronym-label="symb:auto:m7f28718c" acronym-form="singular+short"}, виток нуклеосомы [symb:auto:mda2f816b]{acronym-label="symb:auto:mda2f816b" acronym-form="singular+short"}), все [symb:auto:ma568e147]{acronym-label="symb:auto:ma568e147" acronym-form="singular+short"} парных кодонных стыков защищены от внефазного старт-кодона [symb:auto:me5ec662b]{acronym-label="symb:auto:me5ec662b" acronym-form="singular+short"}, ко-трансляционный фолдинг белка по тетраэдрическим пазам [symb:K4]{acronym-label="symb:K4" acronym-form="singular+short"} выполняется за линейное время [symb:auto:m169adbff]{acronym-label="symb:auto:m169adbff" acronym-form="singular+short"}, а компилятор `compilePhenotypeToDnaSequenceOp` переводит целевую топологию органа [symb:auto:m843dd981]{acronym-label="symb:auto:m843dd981" acronym-form="singular+short"} в 6-нуклеотидную ДНК, транслируемую в белок и сворачивающую 3D-ткань во всех трёх планетарных окнах (с обратимой терапевтической редифференцировкой противофазным потоком на одеяле Маркова и сбросом эпигенетического дрейфа [symb:auto:ma9468318]{acronym-label="symb:auto:ma9468318" acronym-form="singular+short"}). Показатели метаболической аллометрии [symb:auto:m9789a4e3]{acronym-label="symb:auto:m9789a4e3" acronym-form="singular+short"} при ранге транспортного ветвления [symb:auto:m8c6ac35e]{acronym-label="symb:auto:m8c6ac35e" acronym-form="singular+short"} дают режимы Рубнера ([symb:auto:ma8792c02]{acronym-label="symb:auto:ma8792c02" acronym-form="singular+short"}), Клейбера ([symb:auto:mcc80df1f]{acronym-label="symb:auto:mcc80df1f" acronym-form="singular+short"}) и активного полёта ([symb:auto:mb298eb30]{acronym-label="symb:auto:mb298eb30" acronym-form="singular+short"}), а 6-слойная кортикальная колонка неокортекса ([symb:auto:m421c3347]{acronym-label="symb:auto:m421c3347" acronym-form="singular+short"}, [symb:auto:m290b9ccc]{acronym-label="symb:auto:m290b9ccc" acronym-form="singular+short"}, [symb:auto:m745439e2]{acronym-label="symb:auto:m745439e2" acronym-form="singular+short"}) утраивает ([symb:auto:m5e224982]{acronym-label="symb:auto:m5e224982" acronym-form="singular+short"}) гомеостатический бюджет циклов жизни (`corticalLongevityMultiplierOp`). При этом шесть канонических чисел кубооктаэдра [symb:auto:m0d5f2aba]{acronym-label="symb:auto:m0d5f2aba" acronym-form="singular+short"} связывают сквозным изоморфизмом квантовый, ядерный, планетарный и биологический этажи, а в кремниевой фотовольтаике сопряжение тетрацена ([symb:auto:meb215662]{acronym-label="symb:auto:meb215662" acronym-form="singular+short"}) с координатным октетом ([symb:auto:m121ed875]{acronym-label="symb:auto:m121ed875" acronym-form="singular+short"}) замыкает седловину четверти кольца [symb:auto:mca5aa501]{acronym-label="symb:auto:mca5aa501" acronym-form="singular+short"}, расщепляя синий фотон [symb:auto:mf3b71afb]{acronym-label="symb:auto:mf3b71afb" acronym-form="singular+short"} на два триплетных экситона [symb:auto:m7400b5cf]{acronym-label="symb:auto:m7400b5cf" acronym-form="singular+short"} ([symb:auto:m394804a9]{acronym-label="symb:auto:m394804a9" acronym-form="singular+short"}) в бесфононном коридоре Гейзенберга [symb:auto:md06fef8e]{acronym-label="symb:auto:md06fef8e" acronym-form="singular+short"}.

???+ success "Доказательство"

    В пункте (1) теорема о вириале для решёточного кулоновского потенциала [symb:auto:mcb197ca3]{acronym-label="symb:auto:mcb197ca3" acronym-form="singular+short"} на радиусе первой боровской орбиты [symb:auto:maee33e8d]{acronym-label="symb:auto:maee33e8d" acronym-form="singular+short"} даёт [symb:auto:mbd125d9a]{acronym-label="symb:auto:mbd125d9a" acronym-form="singular+short"}. В пункте (2) при максимальной противофазе Паули [symb:auto:m5d4a0524]{acronym-label="symb:auto:m5d4a0524" acronym-form="singular+short"} ([symb:auto:m3cbd7114]{acronym-label="symb:auto:m3cbd7114" acronym-form="singular+short"}) и амплитуде [symb:auto:m00efb8a1]{acronym-label="symb:auto:m00efb8a1" acronym-form="singular+short"} защищённый знаменатель импеданса равен [symb:auto:mdca7e9a7]{acronym-label="symb:auto:mdca7e9a7" acronym-form="singular+short"}, а отношение булева куба грани к размерности равно [symb:auto:madd1a530]{acronym-label="symb:auto:madd1a530" acronym-form="singular+short"} и [symb:auto:md8c9f56b]{acronym-label="symb:auto:md8c9f56b" acronym-form="singular+short"}. В пункте (3) подстановка [symb:auto:m2944a689]{acronym-label="symb:auto:m2944a689" acronym-form="singular+short"} ([symb:auto:m73d2b50c]{acronym-label="symb:auto:m73d2b50c" acronym-form="singular+short"}) даёт [symb:auto:m17a4c2a5]{acronym-label="symb:auto:m17a4c2a5" acronym-form="singular+short"} и [symb:auto:m5e2d094c]{acronym-label="symb:auto:m5e2d094c" acronym-form="singular+short"}; для пары Купера [symb:auto:mfd5ff96a]{acronym-label="symb:auto:mfd5ff96a" acronym-form="singular+short"} и [symb:auto:m7eafe547]{acronym-label="symb:auto:m7eafe547" acronym-form="singular+short"}. В пункте (4) вычисления [symb:auto:m0a74381e]{acronym-label="symb:auto:m0a74381e" acronym-form="singular+short"}, [symb:auto:m0dac86de]{acronym-label="symb:auto:m0dac86de" acronym-form="singular+short"}, [symb:auto:m8006a913]{acronym-label="symb:auto:m8006a913" acronym-form="singular+short"}, [symb:auto:m2a74babd]{acronym-label="symb:auto:m2a74babd" acronym-form="singular+short"} и [symb:auto:m7545aa57]{acronym-label="symb:auto:m7545aa57" acronym-form="singular+short"} завершают доказательство. ◻

## Двусортное проективно-ретракционное соответствие носителей [symb:auto:m71ba06c5]{acronym-label="symb:auto:m71ba06c5" acronym-form="singular+short"}: Трёхзаконная целочисленная механика Ньютона на [symb:auto:m244a9a95]{acronym-label="symb:auto:m244a9a95" acronym-form="singular+short"} и пять следствий дискретности решётки {#sec:newtonian-homeomorphism}

Центральный структурный вывод Теорем [Теорема 2](#thm:d3-uniqueness)--[Теорема 6](#thm:sm-alpha) состоит в том, что **все разделы фундаментальной физики, химии, молекулярной биологии и инженерии сводятся через двусортное проективно-ретракционное соответствие носителей [symb:auto:m1fa6f097]{acronym-label="symb:auto:m1fa6f097" acronym-form="singular+short"} к классической механике трёх законов Ньютона в точных целых числах на решётке кубооктаэдра [symb:auto:m244a9a95]{acronym-label="symb:auto:m244a9a95" acronym-form="singular+short"}**:

1.  **Закон инерции в подпороговом зазоре зацепления ([symb:auto:m4afe2e1d]{acronym-label="symb:auto:m4afe2e1d" acronym-form="singular+short"}):** при нулевом надпороговом моменте [symb:auto:mf08e7f4b]{acronym-label="symb:auto:mf08e7f4b" acronym-form="singular+short"} и [symb:auto:m85595650]{acronym-label="symb:auto:m85595650" acronym-form="singular+short"} (`thm1`, `thm36`). Стационарные орбиты в атоме, сверхпроводимость, баллистические экситоны и обратимые логические вентили Канала 1 движутся по инерции без излучения и без тепла Ландауэра ([symb:auto:m5002b1a5]{acronym-label="symb:auto:m5002b1a5" acronym-form="singular+short"}).

2.  **Симплектический закон динамики второго порядка с переменной инерцией узла ([symb:auto:mf9b43915]{acronym-label="symb:auto:mf9b43915" acronym-form="singular+short"}):** единственная обратимая во времени рекурсия [(8)](#eq:verlet-law) есть второй закон Ньютона [symb:auto:m32f71c2c]{acronym-label="symb:auto:m32f71c2c" acronym-form="singular+short"} на [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}, где импеданс узла [symb:auto:med686377]{acronym-label="symb:auto:med686377" acronym-form="singular+short"} играет роль локального момента инерции.

3.  **Равенство действия и противодействия по всем 12 валам кубооктаэдра ([symb:auto:m851d8cae]{acronym-label="symb:auto:m851d8cae" acronym-form="singular+short"}):** в силу нечётности синус-проекции парные потоки между любыми двумя соседними узлами в сумме тождественно равны нулю ([symb:auto:mb627b122]{acronym-label="symb:auto:mb627b122" acronym-form="singular+short"}), напрямую обеспечивая сохранение импульса, момента импульса, заряда и тождества [symb:auto:m7be7e2e9]{acronym-label="symb:auto:m7be7e2e9" acronym-form="singular+short"}, [symb:auto:mcaf83d06]{acronym-label="symb:auto:mcaf83d06" acronym-form="singular+short"}.

Все эффекты, для которых в континуальных теориях XX века (НКМ, СТО, ОТО, КТП) вводились отдельные постулаты, возникают не из отказа от трёх законов Ньютона, а из **пяти механических свойств самой дискретной решётки [symb:auto:m244a9a95]{acronym-label="symb:auto:m244a9a95" acronym-form="singular+short"}**, сведённых в Таблицу [1](#tab:newtonian-homeomorphism).

<a id="tab:newtonian-homeomorphism"></a>

  **Раздел и свойство решётки**                                                                                **Континуальная идеализация на $\mathcal{T}$-слое ($\mathbb{R}^{3,1}$)**                                                          **Дискретная ньютоновская механика на $\mathcal{M}$-слое ($O_2(3)\times\mathbb{Z}_{512}$)**
  ------------------------------------------------------------------------------------------------------------ --------------------------------------------------------------------------------------------------------------------------------- ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------
  **1. Кинематика и релятивизм**`<br>`{=html}($1$ ребро $h_L$ за такт $h_T$, $c_0=\sqrt{2}c$)                  Постулирует сокращение пространства-времени Минковского и трактует запутанность как нелокальное дальнодействие.                   Жёсткая ньютоновская решётка $\mathbb{Z}^3$ и такты $t\in\mathbb{Z}$; потолок скорости по ребру $c_0 = h_L/h_T = \sqrt{2}c$ замедляет внутренние роторы движущихся частиц и передаёт фазу запутанности по рёбрам со скоростью $c_0$ (граница Цирельсона $2\sqrt{2}$).
  **2. Гравитация и космология**`<br>`{=html}($D(\mathbf{x})\in[\varepsilon,833\varepsilon]$, фактор $16/3$)   Искривляет пустой континуум ($G_{\mu\nu}=8\pi T_{\mu\nu}$), порождая сингулярности чёрных дыр и требуя $85\%$ тёмной материи.     Второй закон Ньютона $\Delta^2\varphi = \lfloor N/D(\mathbf{x})\rfloor$ в среде с переменной инерцией; потолок Паули $D_{\max}=833\varepsilon$ исключает сингулярности, а вороновское гало $16/3$ даёт плоские кривые вращения галактик без тёмной материи.
  **3. Квантовая механика**`<br>`{=html}(Люфт зацепления зуба $\Delta\varphi_{\mathrm{disc}}=41$)              Заменяет траектории волнами вероятности в гильбертовом пространстве, коллапсом при измерении и теплом $k_{\mathrm{B}}T\ln 2$.     Детерминированная траектория Верле в каждой ячейке; целочисленный порог $\hat{n}_E = \lfloor|\Delta\varphi|/41\rfloor$ даёт нулевое излучение при $|\Delta\varphi|\le 40$ (инерция по Закону I) и правило Борна $P(\mu)=\mu^2/512$ при $72^2=5\,184$ скрытых состояниях.
  **4. Электродинамика и КТП**`<br>`{=html}(Кольцо $\mathbb{Z}_{512}$, упор Паули $256$)                       Постулирует калибровочные расслоения и требует УФ-перенормировки расходящихся петлевых интегралов.                                Проскок на оборот $\Delta\varphi = 512 q + r$ даёт квантованный вихревой поток $(d_1 r)_f = 512 n_f$ и законы Максвелла ($d^2\equiv 0$); противофаза $256$ создаёт упор Паули с жёстким УФ-потолком $\hat{n}_E\le 6$.
  **5. Химия, биология и инженерия**`<br>`{=html}($12$ валов $O_2(3)$, седловина $Q_\square=128$)              Опирается на эмпирические правила орбиталей, уравнения Навье--Стокса, предел Шокли и Квайссера $33\%$ и коэффициенты усталости.   Слои $S_k=10k^2+2$ и $\mathcal{C}_{13}$ порождают таблицу Менделеева; седловина $Q_\square=128$ ($\mathcal{C}_3=0$) даёт катализ $587\times$, $C_4$-шлюз $\mathrm{RyR1}$ и бесфононную кремниевую ячейку $120+8=128$; $12$-лучевой расщепитель ($256/12=21<41$) выпрямляет тепло без памяти.

  : Двусортное проективно-ретракционное соответствие носителей [symb:auto:m71ba06c5]{acronym-label="symb:auto:m71ba06c5" acronym-form="singular+short"}: сведение континуальных физических и инженерных постулатов к трёхзаконной целочисленной механике Ньютона на [symb:auto:m244a9a95]{acronym-label="symb:auto:m244a9a95" acronym-form="singular+short"}. {#tab:newtonian-homeomorphism}

<a id="thm:scale-cancellation-fractals"></a>
!!! note "Теорема 11 (Сокращение масштаба [symb:auto:me0d9f311]{acronym-label='symb:auto:me0d9f311' acronym-form='singular+short'})"

    При переходе к любому когерентному макроэтажу с целочисленным шагом ребра [symb:auto:me0d9f311]{acronym-label="symb:auto:me0d9f311" acronym-form="singular+short"} ([symb:auto:m8ebe9270]{acronym-label="symb:auto:m8ebe9270" acronym-form="singular+short"}, и ):

    1.  **Тождественное сокращение [symb:auto:m2820b253]{acronym-label="symb:auto:m2820b253" acronym-form="singular+short"} во втором законе Ньютона и инвариантность кванта действия [symb:auto:m2a0cc21c]{acronym-label="symb:auto:m2a0cc21c" acronym-form="singular+short"}:** при перемасштабировании этажа [symb:auto:me0370f1c]{acronym-label="symb:auto:me0370f1c" acronym-form="singular+short"} и [symb:auto:m2e0a51ae]{acronym-label="symb:auto:m2e0a51ae" acronym-form="singular+short"} числитель момента и знаменатель инерции в [symb:auto:mf9b43915]{acronym-label="symb:auto:mf9b43915" acronym-form="singular+short"} однородны степени 2 по [symb:Kscale]{acronym-label="symb:Kscale" acronym-form="singular+short"}:

        <a id="eq:scale-k2-cancel"></a>

        $$
        N_{\mathrm{torque}}^{(K)}\cdot D^{(1)} \;\equiv\; N_{\mathrm{torque}}^{(1)}\cdot D^{(K)}, \tag{44}
        $$

        а сопряжённый шаг импульса [symb:auto:m779bb90b]{acronym-label="symb:auto:m779bb90b" acronym-form="singular+short"} сохраняет квант действия [symb:auto:m2e4f439f]{acronym-label="symb:auto:m2e4f439f" acronym-form="singular+short"} и 9-битное кольцо [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} на всех этажах масштаба [symb:Kscale]{acronym-label="symb:Kscale" acronym-form="singular+short"}.

    2.  **Сплошное самоподобие ячеек Вороного вакуумного носителя ([symb:auto:m6272fefc]{acronym-label="symb:auto:m6272fefc" acronym-form="singular+short"}):** макро-ячейка Вигнера–Зейтца (ромбический додекаэдр с ребром [symb:auto:me0d9f311]{acronym-label="symb:auto:me0d9f311" acronym-form="singular+short"}) содержит [symb:auto:mdb011d8c]{acronym-label="symb:auto:mdb011d8c" acronym-form="singular+short"} элементарных ячеек и удовлетворяет мультипликативному самоподобию [symb:auto:m0f25ab03]{acronym-label="symb:auto:m0f25ab03" acronym-form="singular+short"} с целой размерностью Хаусдорфа и Морана [symb:auto:m76e29131]{acronym-label="symb:auto:m76e29131" acronym-form="singular+short"}, сохраняя теорему Гаусса и закон [symb:auto:m6a965132]{acronym-label="symb:auto:m6a965132" acronym-form="singular+short"} в вакууме.

    3.  **Происхождение природных фракталов как подкубических каскадов отбора ([symb:auto:m066da73a]{acronym-label="symb:auto:m066da73a" acronym-form="singular+short"}):** когда локальные правила отбора автомата оставляют на шаге масштаба [symb:Kscale]{acronym-label="symb:Kscale" acronym-form="singular+short"} активное подмножество [symb:auto:m940d6fd0]{acronym-label="symb:auto:m940d6fd0" acronym-form="singular+short"} (с непустым вырезанным дополнением [symb:auto:m1b86cb5b]{acronym-label="symb:auto:m1b86cb5b" acronym-form="singular+short"}), итерация по [symb:Mmass]{acronym-label="symb:Mmass" acronym-form="singular+short"} вложенным этажам порождает пористый дискретный фрактал с [symb:auto:me067fb8c]{acronym-label="symb:auto:me067fb8c" acronym-form="singular+short"} узлами и дробной размерностью Хаусдорфа и Морана [symb:auto:mc0141547]{acronym-label="symb:auto:mc0141547" acronym-form="singular+short"}:

        -   *Октантная губка Серпинского и Поста в Канале 2 и 3-SAT ([symb:auto:m7c41ad61]{acronym-label="symb:auto:m7c41ad61" acronym-form="singular+short"}):* [symb:auto:m02b56792]{acronym-label="symb:auto:m02b56792" acronym-form="singular+short"}, что даёт [symb:auto:m427bda8a]{acronym-label="symb:auto:m427bda8a" acronym-form="singular+short"};

        -   *Кубооктаэдрическая губка [symb:C13]{acronym-label="symb:C13" acronym-form="singular+short"} в кубе Мура [symb:auto:mba8c538a]{acronym-label="symb:auto:mba8c538a" acronym-form="singular+short"} ([symb:auto:mce19d12a]{acronym-label="symb:auto:mce19d12a" acronym-form="singular+short"}):* каузальность одного такта сохраняет [symb:auto:m834649a9]{acronym-label="symb:auto:m834649a9" acronym-form="singular+short"} узлов, давая [symb:auto:m05fb348d]{acronym-label="symb:auto:m05fb348d" acronym-form="singular+short"};

        -   *Иерархическая кластеризация связанной материи на лестнице тонкой структуры ([symb:auto:m7d5560a4]{acronym-label="symb:auto:m7d5560a4" acronym-form="singular+short"}):* замкнутые оболочечные кластеры [symb:auto:md40d2bbe]{acronym-label="symb:auto:md40d2bbe" acronym-form="singular+short"} дают [symb:auto:m9268ac84]{acronym-label="symb:auto:m9268ac84" acronym-form="singular+short"};

        -   *Фрактальные сосудистые и бронхиальные деревья живых организмов (`allometryExponentRatioOp`):* 4-кратное ветвление по квадратной грани кубооктаэдра [symb:auto:mde46d007]{acronym-label="symb:auto:mde46d007" acronym-form="singular+short"} в 3-мерном пространстве даёт показатель метаболической аллометрии Клейбера [symb:auto:m41a42d0b]{acronym-label="symb:auto:m41a42d0b" acronym-form="singular+short"}.

    4.  **Операторы логарифма [symb:auto:m3b628599]{acronym-label="symb:auto:m3b628599" acronym-form="singular+short"} и рациональной степени/корня [symb:auto:m657c5d1b]{acronym-label="symb:auto:m657c5d1b" acronym-form="singular+short"} на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} и обращение размерностей Хаусдорфа и Морана [symb:auto:m483b1ee3]{acronym-label="symb:auto:m483b1ee3" acronym-form="singular+short"} (`rotatorLog2HomogQOp`, `rotatorLogBaseRatQOp`, `rotatorPowRatQOp`):** для любого четверть-периода [symb:auto:m1fb06a99]{acronym-label="symb:auto:m1fb06a99" acronym-form="singular+short"} на кольце [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} разложение [symb:auto:m18db4534]{acronym-label="symb:auto:m18db4534" acronym-form="singular+short"} на характеристику [symb:auto:md1f3c0fa]{acronym-label="symb:auto:md1f3c0fa" acronym-form="singular+short"} и фазу мантиссы первого квадранта [symb:auto:m04f69398]{acronym-label="symb:auto:m04f69398" acronym-form="singular+short"} ([symb:auto:mc57a0e5d]{acronym-label="symb:auto:mc57a0e5d" acronym-form="singular+short"}, [symb:auto:m1d2282b4]{acronym-label="symb:auto:m1d2282b4" acronym-form="singular+short"}) задаёт однородный числитель двоичного логарифма

        <a id="eq:log2-homog-q"></a>

        $$
        \operatorname{Log2}_{d,Q}(k,\mu) \;:=\; \bigl(d_{\mathrm{in}}(\square)\,N_{\mathrm{tri}}(d)\bigr)Q^2\bigl(k Q + \mathcal{S}_Q(\mu)\bigr) + \mathcal{C}_Q(\mu)\mathcal{S}_Q(\mu)\Bigl(\bigl(|V_{O_2}(d)|-\mu_{\mathrm{vac}}(d)\bigr)Q + d\bigl(\mathcal{C}_Q(\mu)-\mathcal{S}_Q(\mu)\bigr)\Bigr) \tag{45}
        $$

        и обратный числитель мантиссы экспоненты

        <a id="eq:exp2-homog-q"></a>

        $$
        \operatorname{Exp2Mant}_{d,Q}(r) \;:=\; \bigl(d_{\mathrm{in}}(\square)\,N_{\mathrm{tri}}(d)\bigr)Q^2\mathcal{S}_Q(r) - \mathcal{C}_Q(r)\mathcal{S}_Q(r)\Bigl(\bigl(|V_{O_2}(d)|-\mu_{\mathrm{vac}}(d)\bigr)Q - d\bigl(\mathcal{C}_Q(r)-\mathcal{S}_Q(r)\bigr)\Bigr), \tag{46}
        $$

        удовлетворяющие кубической однородности [symb:auto:m22152bee]{acronym-label="symb:auto:m22152bee" acronym-form="singular+short"} и [symb:auto:mca939df1]{acronym-label="symb:auto:mca939df1" acronym-form="singular+short"}. Благодаря этому масштаб [symb:auto:m47409f92]{acronym-label="symb:auto:m47409f92" acronym-form="singular+short"} тождественно сокращается в отношении [symb:auto:m536f4891]{acronym-label="symb:auto:m536f4891" acronym-form="singular+short"}, а композиция [symb:auto:mfb5a64be]{acronym-label="symb:auto:mfb5a64be" acronym-form="singular+short"} при целочисленном аргументе [symb:auto:m4f4aa792]{acronym-label="symb:auto:m4f4aa792" acronym-form="singular+short"} задаёт оператор произвольной рациональной степени и корня [symb:auto:m7d0efd45]{acronym-label="symb:auto:m7d0efd45" acronym-form="singular+short"}. При [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} и [symb:auto:md4cf8bb2]{acronym-label="symb:auto:md4cf8bb2" acronym-form="singular+short"} эти операторы вычисляют [symb:auto:m86940b9b]{acronym-label="symb:auto:m86940b9b" acronym-form="singular+short"}, [symb:auto:me55037c5]{acronym-label="symb:auto:me55037c5" acronym-form="singular+short"}, [symb:auto:m03f78d0f]{acronym-label="symb:auto:m03f78d0f" acronym-form="singular+short"}, [symb:auto:m233468c6]{acronym-label="symb:auto:m233468c6" acronym-form="singular+short"}, [symb:auto:m0648c1aa]{acronym-label="symb:auto:m0648c1aa" acronym-form="singular+short"}, [symb:auto:mf340edda]{acronym-label="symb:auto:mf340edda" acronym-form="singular+short"}, точные степени и корни [symb:auto:m66fe0646]{acronym-label="symb:auto:m66fe0646" acronym-form="singular+short"}, [symb:auto:ma130f904]{acronym-label="symb:auto:ma130f904" acronym-form="singular+short"}, [symb:auto:m72dd821d]{acronym-label="symb:auto:m72dd821d" acronym-form="singular+short"}, [symb:auto:me5564a73]{acronym-label="symb:auto:me5564a73" acronym-form="singular+short"}, [symb:auto:m9065ac4e]{acronym-label="symb:auto:m9065ac4e" acronym-form="singular+short"}, аллометрию Клейбера [symb:auto:mdd42997e]{acronym-label="symb:auto:mdd42997e" acronym-form="singular+short"}, подходящую дробь Пелля [symb:auto:m288a7826]{acronym-label="symb:auto:m288a7826" acronym-form="singular+short"}, [symb:auto:m77c801f9]{acronym-label="symb:auto:m77c801f9" acronym-form="singular+short"} и обращают [symb:auto:m483b1ee3]{acronym-label="symb:auto:m483b1ee3" acronym-form="singular+short"}: [symb:auto:m988c1150]{acronym-label="symb:auto:m988c1150" acronym-form="singular+short"}, [symb:auto:m837aee6b]{acronym-label="symb:auto:m837aee6b" acronym-form="singular+short"} и [symb:auto:maecc7e6d]{acronym-label="symb:auto:maecc7e6d" acronym-form="singular+short"}.

???+ success "Доказательство"

    В пункте (1) при замене [symb:auto:m5c7b9919]{acronym-label="symb:auto:m5c7b9919" acronym-form="singular+short"} каждая квадратичная форма по амплитудам умножается на [symb:auto:m2820b253]{acronym-label="symb:auto:m2820b253" acronym-form="singular+short"}, откуда [symb:auto:m386bf1a3]{acronym-label="symb:auto:m386bf1a3" acronym-form="singular+short"} и [symb:auto:m62b3dbc5]{acronym-label="symb:auto:m62b3dbc5" acronym-form="singular+short"}, что даёт [(44)](#eq:scale-k2-cancel). В пункте (2) объём ромбического додекаэдра со стороной [symb:auto:me90154c9]{acronym-label="symb:auto:me90154c9" acronym-form="singular+short"} равен [symb:auto:m65446aab]{acronym-label="symb:auto:m65446aab" acronym-form="singular+short"}, откуда [symb:auto:m809366ed]{acronym-label="symb:auto:m809366ed" acronym-form="singular+short"}. В пункте (4) при замене [symb:auto:me29c765a]{acronym-label="symb:auto:me29c765a" acronym-form="singular+short"} имеем [symb:auto:m75ee66be]{acronym-label="symb:auto:m75ee66be" acronym-form="singular+short"} и [symb:auto:mce35a340]{acronym-label="symb:auto:mce35a340" acronym-form="singular+short"}, поэтому каждое слагаемое в [(45)](#eq:log2-homog-q) и [(46)](#eq:exp2-homog-q) является однородным многочленом третьей степени от [symb:auto:mb8120a81]{acronym-label="symb:auto:mb8120a81" acronym-form="singular+short"} и приобретает общий множитель [symb:auto:m4673943f]{acronym-label="symb:auto:m4673943f" acronym-form="singular+short"}, который сокращается в отношении [symb:auto:m8f95a54a]{acronym-label="symb:auto:m8f95a54a" acronym-form="singular+short"}. ◻

## Формальная верификация в Lean 4

Все теоремы настоящей работы формально верифицированы в пакете `lean/MtCarrier/` в репозиториях <https://github.com/AI-Guiders/discrete-quantum-mechanics> и <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

### Литература / References

1.  А. И. Мальцев, *Алгебраические системы*, М.: Наука, 1970 (англ. пер.: Springer-Verlag, 1973).
2.  Л. Д. Ландау, Е. М. Лифшиц, *Теоретическая физика*, Т. I--IV, М.: Наука / Физматлит.
3.  L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Формальная верификация в Lean 4 и аналитическая разработка выполнены при участии ИИ-партнёра *Луч* (*Luch*, AI-Guiders). Работа распространяется на условиях лицензии строгого взаимного Copyleft: текст и таблицы --- Creative Commons Attribution-ShareAlike 4.0 International (`CC-BY-SA-4.0`); код формальных доказательств Lean 4 --- GNU General Public License v3.0 or later (`GPL-3.0-or-later`).
