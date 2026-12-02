# **Проективное исчисление над полем [symb:Qisqrt2]{acronym-label="symb:Qisqrt2" acronym-form="singular+short"}: Дискретная экспонента Эйлера на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"}, замкнутое вычисление интегралов Френеля, Якоби, Бесселя и Дирихле и диофантовы каскады вронскианов в Lean 4**

!!! abstract "Аннотация / Abstract"

    В работе исследуется дискретное тригонометрическое и интегральное исчисление на трёхмерной оболочке кубооктаэдра [symb:auto:m2bfe36b4]{acronym-label="symb:auto:m2bfe36b4" acronym-form="singular+short"} ([symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"}, [symb:auto:m332ee69b]{acronym-label="symb:auto:m332ee69b" acronym-form="singular+short"} вершин, [symb:auto:mc8c3aa92]{acronym-label="symb:auto:mc8c3aa92" acronym-form="singular+short"} квадратных и [symb:auto:m540e8472]{acronym-label="symb:auto:m540e8472" acronym-form="singular+short"} треугольных граней) и связанном с ней конечном фазовом кольце [symb:auto:ma3e201c7]{acronym-label="symb:auto:ma3e201c7" acronym-form="singular+short"} ([symb:auto:m7576ed3f]{acronym-label="symb:auto:m7576ed3f" acronym-form="singular+short"}, где [symb:auto:mb2b727a4]{acronym-label="symb:auto:mb2b727a4" acronym-form="singular+short"} — четверть-период). В продолжение кусочно-линейного анализа Томпсона (`arXiv:1205.3814`), где оставалась открытой задача построения интегрального исчисления без ветвления по квадрантам, показано, что пара кусочно-линейных проекций [symb:auto:m7947e036]{acronym-label="symb:auto:m7947e036" acronym-form="singular+short"} образует точную дискретную экспоненту Эйлера на 512-угольнике, порождающую фундаментальную пятёрку [symb:auto:mf37af451]{acronym-label="symb:auto:mf37af451" acronym-form="singular+short"}: сдвиг фазы на четверть периода [symb:auto:m787a67ea]{acronym-label="symb:auto:m787a67ea" acronym-form="singular+short"} действует во всех 512 точках кольца как умножение на мнимую единицу [symb:auto:m042dc451]{acronym-label="symb:auto:m042dc451" acronym-form="singular+short"}, сдвиг на полупериод [symb:auto:m9ac0cc6b]{acronym-label="symb:auto:m9ac0cc6b" acronym-form="singular+short"} тождественно удовлетворяет соотношению Эйлера [symb:auto:m270c4f29]{acronym-label="symb:auto:m270c4f29" acronym-form="singular+short"} ([symb:auto:md3253160]{acronym-label="symb:auto:md3253160" acronym-form="singular+short"}), а одношаговый разностный вронскиан [symb:auto:mbec35cac]{acronym-label="symb:auto:mbec35cac" acronym-form="singular+short"} тождественно равен константе [symb:auto:mee50a47f]{acronym-label="symb:auto:mee50a47f" acronym-form="singular+short"} во всех 512 узлах кольца, включая угловые вершины [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-ромба.

    Доказано, что двухтактовая симплектическая рекуррентность второго порядка [symb:auto:ma8798080]{acronym-label="symb:auto:ma8798080" acronym-form="singular+short"} объединяет элементарный круговой базис Лиувилля ([symb:auto:m1d9fbd3b]{acronym-label="symb:auto:m1d9fbd3b" acronym-form="singular+short"}) и неэлементарный квадратично-фазовый базис Френеля и Эйри ([symb:auto:m9c85483c]{acronym-label="symb:auto:m9c85483c" acronym-form="singular+short"}), а двухкольцевая связка при собственном геометрическом модуле кубооктаэдра [symb:auto:m0945404f]{acronym-label="symb:auto:m0945404f" acronym-form="singular+short"} порождает лемнискатическую триаду эллиптических функций Якоби [symb:auto:m6c70ffbf]{acronym-label="symb:auto:m6c70ffbf" acronym-form="singular+short"}. Это позволяет вычислить в точных целых числах дискретные интегралы дифракции Френеля ([symb:auto:m3a656ff5]{acronym-label="symb:auto:m3a656ff5" acronym-form="singular+short"} за счёт погашения 480 осциллирующих вычетов антисимметрией полупериода +256 и выживания 32 стационарных точек на биссектрисе [symb:auto:mf1a8ce4f]{acronym-label="symb:auto:mf1a8ce4f" acronym-form="singular+short"}), полные и неполные эллиптические интегралы II рода, интегральный синус Дирихле ([symb:auto:meaa4db88]{acronym-label="symb:auto:meaa4db88" acronym-form="singular+short"}), интеграл Парсеваля ([symb:auto:m59145cf4]{acronym-label="symb:auto:m59145cf4" acronym-form="singular+short"}) и интегральное представление функции Бесселя нулевого порядка ([symb:auto:m917cfe5d]{acronym-label="symb:auto:m917cfe5d" acronym-form="singular+short"}, [symb:auto:mbc762600]{acronym-label="symb:auto:mbc762600" acronym-form="singular+short"} и точный корень [symb:auto:m54f93bc9]{acronym-label="symb:auto:m54f93bc9" acronym-form="singular+short"}). Наконец, показано, что континуальная окружность и число [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"} возникают как предел спрямления 512-угольника пифагорова ротатора Вейерштрасса (с собственным конечным дефектом периметра [symb:auto:m71886fee]{acronym-label="symb:auto:m71886fee" acronym-form="singular+short"} на фундаментальном кольце), а проекция 12 вершин кубооктаэдра [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} на координатную ось порождает равновеликое разбиение на пояса [symb:auto:mad025b86]{acronym-label="symb:auto:mad025b86" acronym-form="singular+short"}, которое в сумме с центральным узлом веса 12 путём прямого сложения 4 + 12 = 16 даёт параболические квадратурные веса [symb:auto:m9e1cfcd4]{acronym-label="symb:auto:m9e1cfcd4" acronym-form="singular+short"} и точный трёхмерный континуальный интеграл Римана [symb:auto:m8a846703]{acronym-label="symb:auto:m8a846703" acronym-form="singular+short"}. Все определения и теоремы работы полностью формализованы и машинно проверены в системе доказательства теорем **Lean 4** без неконструктивных аксиом (`0 sorry`, `0 Classical.choice`).

    **Ключевые слова:** кусочно-линейная тригонометрия, тождество Эйлера, разностный вронскиан, подстановка Вейерштрасса, кубооктаэдр, интегралы Френеля, лемнискатические функции Якоби, формальная верификация, Lean 4.

    **УДК:** 517.3, 517.58, 511.5, 519.6 **MSC 2020:** 26A06, 33E05, 39A12, 65D30, 68V20.

## Введение и постановка задачи {#sec:intro}

Классическая тригонометрия в метрике [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"} («манхэттенская», или *taxicab*-тригонометрия на ромбе [symb:auto:m531779fc]{acronym-label="symb:auto:m531779fc" acronym-form="singular+short"}) изучалась в работах Краузе \[Krause1986\] и Томпсона \[Thompson2011, Thompson2012\]. В частности, в статье \[Thompson2012\] (`arXiv:1205.3814`) были исследованы кусочные производные аналогов синуса, косинуса, тангенса и секанса. Однако при построении замкнутого анализа в \[Thompson2012\] возникли три принципиальных препятствия:

1.  кусочно-постоянные производные синуса и косинуса терпят разрыв в четырёх вершинах ромба, вследствие чего привычная дифференциальная связь [symb:auto:m3f5b8c51]{acronym-label="symb:auto:m3f5b8c51" acronym-form="singular+short"}, [symb:auto:maa0b36ff]{acronym-label="symb:auto:maa0b36ff" acronym-form="singular+short"} разрушается;

2.  для записи ветвей по квадрантам автору \[Thompson2012\] пришлось вводить громоздкие комплексные множители [symb:auto:m4474b6f4]{acronym-label="symb:auto:m4474b6f4" acronym-form="singular+short"}, зависящие от чётности номера квадранта [symb:auto:m13fbd79c]{acronym-label="symb:auto:m13fbd79c" acronym-form="singular+short"};

3.  интегральное исчисление и связь с евклидовой ([symb:auto:mf1aae083]{acronym-label="symb:auto:mf1aae083" acronym-form="singular+short"}) тригонометрией и классическими неэлементарными интегралами (Френеля, Якоби, Бесселя, Дирихле) остались за рамками исследования.

В настоящей работе показано, что указанные препятствия полностью снимаются при переходе к трёхмерной оболочке кубооктаэдра Архимеда [symb:auto:m0cfe5cde]{acronym-label="symb:auto:m0cfe5cde" acronym-form="singular+short"} ([symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"}) и связанному с её граневой структурой целочисленному кольцу вычетов [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"}:

$$
|{\triangle}(d)| = 2^d = 8,\qquad
 |\square(d)| = 2d = 6,\qquad
 |V_{O_2}(d)| = 2d(d-1) = 12,
$$

$$
d_{\mathrm{in}}(\square) = 4,\qquad
 d_{\mathrm{out}}(E)(d) = 2^d - d = 5,\qquad
 \|e\|_2^2 = d - 1 = 2,
$$

$$
Q_\square(d) = 2^{|{\triangle}(d)|-1} = 128,\qquad
 \Phi_{\mathrm{half}}(d) = 2\,Q_\square(d) = 256,\qquad
 N_{\mathrm{ring}}(d) = 4\,Q_\square(d) = 512,\qquad
 K_P(d) = \frac{N_{\mathrm{ring}}(d)}{|{\triangle}(d)|} = 64.
$$

Все определения и теоремы настоящей статьи полностью формализованы и машинно проверены в самодостаточном модуле для системы **Lean 4** \[Moura2021\]. Всюду далее термин *носитель* (*carrier*) употребляется строго в смысле классической теории моделей А. И. Мальцева (*«Алгебраические системы»* \[Malcev1970\]) как основное множество сорта в двусортной алгебраической системе [symb:auto:m1fa6f097]{acronym-label="symb:auto:m1fa6f097" acronym-form="singular+short"}, где **дискретный [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носитель** [symb:auto:m4286624f]{acronym-label="symb:auto:m4286624f" acronym-form="singular+short"} есть конечное кольцо фаз на решётке кубооктаэдра с [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-проекциями [symb:auto:mbb98cee8]{acronym-label="symb:auto:mbb98cee8" acronym-form="singular+short"}, а **непрерывный [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-носитель** [symb:Tcal]{acronym-label="symb:Tcal" acronym-form="singular+short"} --- континуальный сорт евклидовой окружности [symb:auto:ma693ab21]{acronym-label="symb:auto:ma693ab21" acronym-form="singular+short"}, поля [symb:auto:mffb15112]{acronym-label="symb:auto:mffb15112" acronym-form="singular+short"} и интегралов Римана.

## Дискретная экспонента Эйлера, тождество [symb:auto:md3253160]{acronym-label="symb:auto:md3253160" acronym-form="singular+short"}, константный вронскиан и рациональный подъём на 512-угольник {#sec:wronskian-euler}

Для любого [symb:auto:m9f291331]{acronym-label="symb:auto:m9f291331" acronym-form="singular+short"} определим симметричную свёртку на главное окно [symb:auto:md597103b]{acronym-label="symb:auto:md597103b" acronym-form="singular+short"}:

<a id="eq:wrap-ring"></a>

$$
\mathrm{wrap}_d(x) \;:=\; \Phi_{\mathrm{half}}(d) - \bigl((\Phi_{\mathrm{half}}(d) - x) \bmod N_{\mathrm{ring}}(d)\bigr), \tag{1}
$$

и кусочно-линейные проекции косинуса и синуса без единого условного ветвления:

<a id="eq:proj-cs"></a>

$$
\mathcal{C}_d(\varphi) \;:=\; Q_\square(d) - |\mathrm{wrap}_d(\varphi)|,\qquad
 \mathcal{S}_d(\varphi) \;:=\; \mathcal{C}_d\bigl(\varphi - Q_\square(d)\bigr). \tag{2}
$$

<a id="def:euler-exp-wronskian"></a>
!!! info "Определение 1 (Дискретная экспонента Эйлера и одношаговый разностный вронскиан)"

    Назовём вектор-пару

    $$
    \mathcal{E}_d(\varphi) \;:=\; \bigl(\mathcal{C}_d(\varphi),\,\mathcal{S}_d(\varphi)\bigr) \;\in\; \mathbb{Z}^2
    $$

    дискретной экспонентой Эйлера на кольце [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"}, а определитель соседних состояний ротатора

    <a id="eq:rotator-wronskian"></a>

    $$
    \mathcal{W}_d(\varphi) \;:=\; \mathcal{C}_d(\varphi)\,\mathcal{S}_d(\varphi+1) - \mathcal{S}_d(\varphi)\,\mathcal{C}_d(\varphi+1)
     \;=\; \mathcal{C}_d(\varphi)\,\Delta\mathcal{S}_d(\varphi) - \mathcal{S}_d(\varphi)\,\Delta\mathcal{C}_d(\varphi) \tag{3}
    $$

    — одношаговым разностным вронскианом ротатора, где [symb:auto:m46e055ad]{acronym-label="symb:auto:m46e055ad" acronym-form="singular+short"}.

Сопоставим каждой точке [symb:auto:m5935bda7]{acronym-label="symb:auto:m5935bda7" acronym-form="singular+short"} рациональный рациональный подъём на евклидову окружность [symb:auto:ma693ab21]{acronym-label="symb:auto:ma693ab21" acronym-form="singular+short"}:

<a id="eq:weierstrass-lift"></a>

$$
X_d(\varphi):= \mathcal{C}_d(\varphi)^2 - \mathcal{S}_d(\varphi)^2,\qquad
 Y_d(\varphi):= \|e\|_2^2\,\mathcal{C}_d(\varphi)\,\mathcal{S}_d(\varphi),\qquad
 R_d(\varphi):= \mathcal{C}_d(\varphi)^2 + \mathcal{S}_d(\varphi)^2. \tag{4}
$$

<a id="thm:main-1"></a>
!!! note "Теорема 2 (Дискретное тождество Эйлера, универсальный константный вронскиан)"

    При [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} во всех [symb:auto:mc604f1f8]{acronym-label="symb:auto:mc604f1f8" acronym-form="singular+short"} точках фазового кольца [symb:auto:m5935bda7]{acronym-label="symb:auto:m5935bda7" acronym-form="singular+short"} выполнены следующие точные тождества:

    1.  **Рождение фундаментальной пятёрки [symb:auto:mf37af451]{acronym-label="symb:auto:mf37af451" acronym-form="singular+short"} и тождество Эйлера [symb:auto:md3253160]{acronym-label="symb:auto:md3253160" acronym-form="singular+short"}:**

        -   [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-норма ротатора постоянна: [symb:auto:m4898fa7c]{acronym-label="symb:auto:m4898fa7c" acronym-form="singular+short"}, причём [symb:auto:m603a7134]{acronym-label="symb:auto:m603a7134" acronym-form="singular+short"} соответствует единице 1;

        -   сдвиг фазы на четверть периода [symb:auto:m282e1f7a]{acronym-label="symb:auto:m282e1f7a" acronym-form="singular+short"} действует во всех 512 точках кольца как точное умножение на мнимую единицу [symb:auto:m042dc451]{acronym-label="symb:auto:m042dc451" acronym-form="singular+short"}:

            $$
            \mathcal{E}_d\bigl(\varphi + Q_\square(d)\bigr) \;=\; \bigl(-\mathcal{S}_d(\varphi),\; +\mathcal{C}_d(\varphi)\bigr) \;=\; i\cdot\mathcal{E}_d(\varphi);
            $$

        -   двукратный четверть-оборот [symb:auto:me1bf57e8]{acronym-label="symb:auto:me1bf57e8" acronym-form="singular+short"} ([symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"}) удовлетворяет тождеству Эйлера [symb:auto:m0b6fc5bd]{acronym-label="symb:auto:m0b6fc5bd" acronym-form="singular+short"} во всех точках кольца:

            $$
            \mathcal{E}_d\bigl(\varphi + \Phi_{\mathrm{half}}(d)\bigr) + \mathcal{E}_d(\varphi) \;=\; (0,0),
             \qquad
             \mathcal{E}_d\bigl(\Phi_{\mathrm{half}}(d)\bigr) + \mathcal{E}_d(0) \;=\; (0,0);
            $$

        -   скалярное произведение вектора [symb:auto:m1aef6c8a]{acronym-label="symb:auto:m1aef6c8a" acronym-form="singular+short"} с разностной производной [symb:auto:me0d002dd]{acronym-label="symb:auto:me0d002dd" acronym-form="singular+short"} совпадает с вронскианом [symb:auto:m2e93aca1]{acronym-label="symb:auto:m2e93aca1" acronym-form="singular+short"} и **тождественно равно константе [symb:auto:m7cae431e]{acronym-label="symb:auto:m7cae431e" acronym-form="singular+short"} во всех 512 узлах кольца (включая вершины излома)**:

            <a id="eq:constant-wronskian-all-512"></a>

            $$
            \bigl\langle \mathcal{E}_d\bigl(\varphi+Q_\square(d)\bigr),\,\Delta\mathcal{E}_d(\varphi)\bigr\rangle
             \;=\; \mathcal{W}_d(\varphi) \;\equiv\; Q_\square(d) \quad (=128),\qquad
             \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{W}_d(\varphi) = N_{\mathrm{ring}}(d)\,Q_\square(d). \tag{5}
            $$

    2.  **Евклидов 512-угольник Вейерштрасса и дифференциал дуги без квадратных корней:** во всех [symb:auto:m0563bdb1]{acronym-label="symb:auto:m0563bdb1" acronym-form="singular+short"} точках выполняется пифагорово тождество [symb:auto:m9462cdb2]{acronym-label="symb:auto:m9462cdb2" acronym-form="singular+short"}, а одношаговое векторное и скалярное произведения на евклидовой окружности выражаются через скалярный шаг [symb:auto:m5200b58d]{acronym-label="symb:auto:m5200b58d" acronym-form="singular+short"}:

        <a id="eq:brahmagupta-step"></a>

        $$
        X_d(\varphi)Y_d(\varphi+1) - Y_d(\varphi)X_d(\varphi+1) \;=\; \|e\|_2^2\,Q_\square(d)\,\mathcal{I}_d(\varphi),\qquad
         X_d(\varphi)X_d(\varphi+1) + Y_d(\varphi)Y_d(\varphi+1) \;=\; \mathcal{I}_d(\varphi)^2 - Q_\square(d)^2. \tag{6}
        $$

    3.  **Фундаментальная теорема дискретного анализа (формула Ньютона–Лейбница):** кусочно-квадратичные первообразные [symb:auto:m9a0ef5e0]{acronym-label="symb:auto:m9a0ef5e0" acronym-form="singular+short"} и [symb:auto:m6a0e7bd6]{acronym-label="symb:auto:m6a0e7bd6" acronym-form="singular+short"} удовлетворяют [symb:auto:m66d71cfc]{acronym-label="symb:auto:m66d71cfc" acronym-form="singular+short"}, [symb:auto:m1f64b969]{acronym-label="symb:auto:m1f64b969" acronym-form="singular+short"}, обращаются в точный нуль на полном периоде [symb:auto:m0563bdb1]{acronym-label="symb:auto:m0563bdb1" acronym-form="singular+short"} и дают точную площадь полуволны [symb:auto:mc15319df]{acronym-label="symb:auto:mc15319df" acronym-form="singular+short"}.

???+ success "Доказательство"

    Аналитически в первом квадранте [symb:auto:m0b2bd48d]{acronym-label="symb:auto:m0b2bd48d" acronym-form="singular+short"} имеем [symb:auto:m54b7c6a4]{acronym-label="symb:auto:m54b7c6a4" acronym-form="singular+short"}, [symb:auto:m00c269ed]{acronym-label="symb:auto:m00c269ed" acronym-form="singular+short"}, откуда

    $$
    \mathcal{W}_d(\varphi) = (Q_\square(d)-\varphi)(\varphi+1) - \varphi(Q_\square(d)-\varphi-1) = Q_\square(d),
    $$

    где квадратичные члены [symb:auto:mcb0508dc]{acronym-label="symb:auto:mcb0508dc" acronym-form="singular+short"} и линейные члены взаимно уничтожаются. В остальных трёх квадрантах равенство [symb:auto:mf51d2c97]{acronym-label="symb:auto:mf51d2c97" acronym-form="singular+short"} сохраняется в силу инвариантности определителя относительно поворота на [symb:auto:m282e1f7a]{acronym-label="symb:auto:m282e1f7a" acronym-form="singular+short"}: [symb:auto:me65eb488]{acronym-label="symb:auto:me65eb488" acronym-form="singular+short"}. Следовательно, разность дискретного тангенса [symb:auto:m33c7f65e]{acronym-label="symb:auto:m33c7f65e" acronym-form="singular+short"} имеет точный вид [symb:auto:meb5dc301]{acronym-label="symb:auto:meb5dc301" acronym-form="singular+short"}, что делает суммирование рациональных тригонометрических дробей телескопическим. Полное машинное доказательство всех пунктов теоремы проверяется редукцией ядра Lean 4 (`rfl`) в. ◻

## Собственный неэлементарный базис и замкнутое вычисление интегралов Френеля, Якоби, Дирихле, Парсеваля и Бесселя {#sec:integrals}

В классической дифференциальной дифференциальном расширении Лиувилля интегралы Френеля [symb:auto:m8dad7cd1]{acronym-label="symb:auto:m8dad7cd1" acronym-form="singular+short"}, эллиптические эллиптические интегралы Лежандра и Якоби, интегральный синус Дирихле [symb:auto:mfec4e302]{acronym-label="symb:auto:mfec4e302" acronym-form="singular+short"} и интегралы Бесселя [symb:auto:mdab39116]{acronym-label="symb:auto:mdab39116" acronym-form="singular+short"} не выражаются через элементарные функции одного кругового ротатора. На кольце [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"} ситуация меняется радикально:

1.  Симплектическая двухтактовая разностная рекуррентность второго порядка (схема Верле)

    <a id="eq:verlet-parabola"></a>

    $$
    \varphi(t+1) - 2\varphi(t) + \varphi(t-1) = \Phi_{\mathrm{accel}}
     \quad\Longrightarrow\quad
     \varphi(t) = \varphi_0 + \omega_0 t + \Phi_{\mathrm{accel}}\,\frac{t(t-1)}{2} \tag{7}
    $$

    при нулевом ускорении ([symb:auto:m98bd4a78]{acronym-label="symb:auto:m98bd4a78" acronym-form="singular+short"}) порождает линейную фазу (элементарный базис Лиувилля [symb:auto:m423a52ca]{acronym-label="symb:auto:m423a52ca" acronym-form="singular+short"}), а при постоянном ненулевом ускорении ([symb:auto:mc2e6dc2c]{acronym-label="symb:auto:mc2e6dc2c" acronym-form="singular+short"}) --- квадратичную параболу фазы, суммирование вдоль которой непосредственно задаёт первообразные Френеля и Эйри.

2.  На паре связанных колец при естественном геометрическом модуле кубооктаэдра

    $$
    k^2 \;=\; \frac{1}{\|e\|_2^2} \;=\; \frac{1}{d-1} \;=\; \frac{1}{2}
    $$

    (знаменитый *лемнискатический модуль Гаусса* кривой с комплексной мультипликацией в кольце [symb:auto:m2b33a423]{acronym-label="symb:auto:m2b33a423" acronym-form="singular+short"}) триада Якоби [symb:auto:m24fffcbb]{acronym-label="symb:auto:m24fffcbb" acronym-form="singular+short"}, [symb:auto:m9999dda0]{acronym-label="symb:auto:m9999dda0" acronym-form="singular+short"}, [symb:auto:md2774611]{acronym-label="symb:auto:md2774611" acronym-form="singular+short"} удовлетворяет обоим законам сохранения в точных целых числах.

Определим на кольце [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"} пять классических определённых интегралов:

<a id="eq:def-fresnel"></a><a id="eq:def-elliptic"></a><a id="eq:def-dirichlet"></a><a id="eq:def-parseval"></a><a id="eq:def-bessel"></a>

$$
\begin{aligned}
 \mathcal{C}_{\mathrm{Fresnel}}(d) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d(\varphi^2),\qquad
 \mathcal{S}_{\mathrm{Fresnel}}(d):= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{S}_d(\varphi^2), \\
 \mathcal{I}_{\mathrm{ell}}(d;a,b) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\bigl(a\,|\mathcal{C}_d(\varphi)| + b\,|\mathcal{S}_d(\varphi)|\bigr), \\
 \mathrm{Si}_d(\Phi) &:= \sum_{\varphi=1}^{\Phi}\mathrm{tdiv}\bigl(\mathcal{S}_d(\varphi),\,\varphi\bigr), \\
 \mathcal{I}_{\mathrm{Parseval}}(d) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d(\varphi)^2 = \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{S}_d(\varphi)^2, \\
 \mathcal{J}_{0,d}(k) &:= \sum_{\varphi=0}^{N_{\mathrm{ring}}(d)-1}\mathcal{C}_d\bigl(k\,\mathcal{S}_d(\varphi)\bigr). \end{aligned} \tag{8}
$$

<a id="thm:main-2"></a>
!!! note "Теорема 3 (Замкнутые значения интегралов Френеля, Якоби, Дирихле, Парсеваля и Бесселя)"

    При [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} на кольце [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"} выполнены следующие точные интегральные соотношения:

    1.  **Лемнискатическая триада Якоби и эллиптические интегралы:** во всех [symb:auto:m0563bdb1]{acronym-label="symb:auto:m0563bdb1" acronym-form="singular+short"} точках [symb:auto:m0753f921]{acronym-label="symb:auto:m0753f921" acronym-form="singular+short"} и [symb:auto:m312ad9cb]{acronym-label="symb:auto:m312ad9cb" acronym-form="singular+short"}, полный эллиптический интеграл на полуосях [symb:auto:md164fa9e]{acronym-label="symb:auto:md164fa9e" acronym-form="singular+short"} равен [symb:auto:mdf62c18f]{acronym-label="symb:auto:mdf62c18f" acronym-form="singular+short"}, а неполный интеграл по первому квадранту равен [symb:auto:m7848a6f2]{acronym-label="symb:auto:m7848a6f2" acronym-form="singular+short"}.

    2.  **Точное схлопывание интегралов дифракции Френеля на биссектрисе стационарной фазы:** оба полных интеграла Френеля совпадают и равны

        <a id="eq:fresnel-2048"></a>

        $$
        \mathcal{C}_{\mathrm{Fresnel}}(d) \;=\; \mathcal{S}_{\mathrm{Fresnel}}(d) \;=\; d_{\mathrm{in}}(\square)\cdot N_{\mathrm{ring}}(d) \;=\; 2048, \tag{9}
        $$

        причём в точке стационарной фазы [symb:auto:mba4b963b]{acronym-label="symb:auto:mba4b963b" acronym-form="singular+short"} ([symb:auto:m58f21551]{acronym-label="symb:auto:m58f21551" acronym-form="singular+short"}) выполнено [symb:auto:m20452fe1]{acronym-label="symb:auto:m20452fe1" acronym-form="singular+short"}.

    3.  **Интегральный синус Дирихле и энергетический интеграл Парсеваля:**

        $$
        \mathrm{Si}_d\bigl(Q_\square(d)\bigr) = \mathrm{Si}_d\bigl(\Phi_{\mathrm{half}}(d)\bigr) = Q_\square(d) = 128,
        $$

        $$
        |\square(d)|\cdot\mathcal{I}_{\mathrm{Parseval}}(d) \;=\; N_{\mathrm{ring}}(d)\,\bigl(\|e\|_2^2\,Q_\square(d)^2 + 1\bigr)
         \quad\Longrightarrow\quad
         \mathcal{I}_{\mathrm{Parseval}}(3) = \frac{512\times 32\,769}{6} = 2\,796\,288
        $$

        (множитель [symb:auto:me0dbbb66]{acronym-label="symb:auto:me0dbbb66" acronym-form="singular+short"} делится нацело на размерность [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"}).

    4.  **Дискретный интегральное представление функции Бесселя [symb:auto:mb9be9704]{acronym-label="symb:auto:mb9be9704" acronym-form="singular+short"} и его точный корень:**

        $$
        \mathcal{J}_{0,d}(0) = N_{\mathrm{ring}}(d)\,Q_\square(d) = 65\,536,\qquad
         \mathcal{J}_{0,d}(1) = \Phi_{\mathrm{half}}(d)\,Q_\square(d) = 32\,768 = \frac{1}{2}\mathcal{J}_{0,d}(0),\qquad
         \mathcal{J}_{0,d}\bigl(d_{\mathrm{in}}(\square)\bigr) = \mathcal{J}_{0,3}(4) = 0.
        $$

???+ success "Доказательство"

    Покажем концептуальный механизм квадратурные соотношения Френеля [(9)](#eq:fresnel-2048) на кольце [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}. Разобьём 512 аргументов [symb:auto:ma7baa015]{acronym-label="symb:auto:ma7baa015" acronym-form="singular+short"} по степени делимости на 2:

    -   Для 256 нечётных [symb:auto:m9be93364]{acronym-label="symb:auto:m9be93364" acronym-form="singular+short"} квадраты [symb:auto:m9c8e6bf2]{acronym-label="symb:auto:m9c8e6bf2" acronym-form="singular+short"} равномерно (по 4 раза) пробегают 64 вычета вида [symb:auto:m4ee6486f]{acronym-label="symb:auto:m4ee6486f" acronym-form="singular+short"}. Поскольку множество [symb:auto:m82fc3be4]{acronym-label="symb:auto:m82fc3be4" acronym-form="singular+short"} инвариантно относительно сдвига на полупериод [symb:auto:m0ab4283d]{acronym-label="symb:auto:m0ab4283d" acronym-form="singular+short"}, а по теореме [Теорема 2](#thm:main-1)(i) [symb:auto:m081c3d2d]{acronym-label="symb:auto:m081c3d2d" acronym-form="singular+short"}, сумма по всем нечётным [symb:varphi]{acronym-label="symb:varphi" acronym-form="singular+short"} тождественно обращается в нуль.

    -   Аналогично, для 128 чисел вида [symb:auto:m6ea8bbe5]{acronym-label="symb:auto:m6ea8bbe5" acronym-form="singular+short"} ([symb:auto:m11dcfea7]{acronym-label="symb:auto:m11dcfea7" acronym-form="singular+short"}) и 64 чисел вида [symb:auto:m77cf0bc7]{acronym-label="symb:auto:m77cf0bc7" acronym-form="singular+short"} ([symb:auto:mf039a480]{acronym-label="symb:auto:mf039a480" acronym-form="singular+short"}) образы инвариантны относительно сдвига +256, и их вклад равен нулю.

    -   Для 32 чисел, кратных 16 ([symb:auto:m030b1ae4]{acronym-label="symb:auto:m030b1ae4" acronym-form="singular+short"}), имеем [symb:auto:m83180b4a]{acronym-label="symb:auto:m83180b4a" acronym-form="singular+short"} при чётном [symb:auto:m13fbd79c]{acronym-label="symb:auto:m13fbd79c" acronym-form="singular+short"} (16 точек, [symb:auto:m681295fc]{acronym-label="symb:auto:m681295fc" acronym-form="singular+short"}) и [symb:auto:mf701427c]{acronym-label="symb:auto:mf701427c" acronym-form="singular+short"} при нечётном [symb:auto:m13fbd79c]{acronym-label="symb:auto:m13fbd79c" acronym-form="singular+short"} (16 точек, [symb:auto:m1e620f55]{acronym-label="symb:auto:m1e620f55" acronym-form="singular+short"}), что в сумме также даёт [symb:auto:mc29f5b29]{acronym-label="symb:auto:mc29f5b29" acronym-form="singular+short"}.

    -   Единственная выживающая оболочка состоит из 32 чисел вида [symb:auto:mabbca17c]{acronym-label="symb:auto:mabbca17c" acronym-form="singular+short"}, для каждого из которых [symb:auto:me7f6937a]{acronym-label="symb:auto:me7f6937a" acronym-form="singular+short"} (так как [symb:auto:md736f062]{acronym-label="symb:auto:md736f062" acronym-form="singular+short"}). Все 32 точки этой оболочки попадают точно в стационарную точку биссектрисы первого квадранта [symb:auto:m140abfd8]{acronym-label="symb:auto:m140abfd8" acronym-form="singular+short"} ([symb:auto:m7596545f]{acronym-label="symb:auto:m7596545f" acronym-form="singular+short"}), где [symb:auto:maa77df0a]{acronym-label="symb:auto:maa77df0a" acronym-form="singular+short"}, что мгновенно даёт [symb:auto:m4880fca6]{acronym-label="symb:auto:m4880fca6" acronym-form="singular+short"}.

    В континуальном пределе именно эта выживающая стационарная точка биссектрисы [symb:auto:m58f21551]{acronym-label="symb:auto:m58f21551" acronym-form="singular+short"} даёт проекционный множитель кубооктаэдра [symb:auto:mf0092586]{acronym-label="symb:auto:mf0092586" acronym-form="singular+short"} в классическом интеграле Френеля [symb:auto:m6a79c90a]{acronym-label="symb:auto:m6a79c90a" acronym-form="singular+short"}. ◻

## Вывод континуальной окружности, числа [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"} и интеграла Римана из спрямления 512-угольника и поясов Архимеда кубооктаэдра {#sec:continuum-emergence}

В рамках рассматриваемого подхода континуальная окружность и континуальный интеграл Римана не постулируются независимо от кольца [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"}, а возникают как теоремы о пределе измельчения (спрямления):

1.  На уровне самого кольца [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} «круг» есть 512-угольник пифагорова ротатора [(4)](#eq:weierstrass-lift), все вершины которого лежат на евклидовой окружности [symb:auto:me7247834]{acronym-label="symb:auto:me7247834" acronym-form="singular+short"} в точных целых числах (в частности, при [symb:auto:mc1d0675d]{acronym-label="symb:auto:mc1d0675d" acronym-form="singular+short"}: [symb:auto:m7caeb041]{acronym-label="symb:auto:m7caeb041" acronym-form="singular+short"}, [symb:auto:m807f7fa9]{acronym-label="symb:auto:m807f7fa9" acronym-form="singular+short"}). Переход от [symb:auto:md1854cae]{acronym-label="symb:auto:md1854cae" acronym-form="singular+short"}-угольника к [symb:auto:m9a858fdd]{acronym-label="symb:auto:m9a858fdd" acronym-form="singular+short"}-угольнику осуществляется рациональным удвоением Вейерштрасса [symb:auto:md06f9043]{acronym-label="symb:auto:md06f9043" acronym-form="singular+short"} без квадратных корней. При этом на самом 512-угольнике отношение полупериметра к радиусу отличается от континуального предела [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"} на собственную величину

    <a id="eq:pi-512-defect"></a>

    $$
    \frac{\pi - \pi_{512}}{\pi} \;\approx\; \frac{\pi^2}{|\square(d)|\cdot N_{\mathrm{ring}}(d)^2} \;=\; \frac{\pi^2}{6\cdot 512^2} \;=\; \frac{\pi^2}{1\,572\,864} \;\approx\; 6{,}28\times 10^{-6}\quad (6{,}3\;\text{ppm}), \tag{10}
    $$

    а при [symb:auto:m84488830]{acronym-label="symb:auto:m84488830" acronym-form="singular+short"} ломаная сходится к окружности по метрике Хаусдорфа (стрела прогиба [symb:auto:mfa9aede6]{acronym-label="symb:auto:mfa9aede6" acronym-form="singular+short"}) и по длине (супремум периметров вписанных ломаных [symb:auto:mc965d27f]{acronym-label="symb:auto:mc965d27f" acronym-form="singular+short"}).

2.  Для любого трёхмерного поля [symb:auto:mb66abf43]{acronym-label="symb:auto:mb66abf43" acronym-form="singular+short"} рассмотрим естественный сумматор шара кубооктаэдра [symb:auto:m32ae11ac]{acronym-label="symb:auto:m32ae11ac" acronym-form="singular+short"}, уравнивающий вес центрального узла [symb:auto:me8eeeacb]{acronym-label="symb:auto:me8eeeacb" acronym-form="singular+short"} с суммой по [symb:auto:m6d63e659]{acronym-label="symb:auto:m6d63e659" acronym-form="singular+short"} вершинам оболочки кубооктаэдра [symb:O2_d]{acronym-label="symb:O2_d" acronym-form="singular+short"}:

    <a id="eq:cuboct-3d-integrator"></a>

    $$
    \widehat{\mathcal{I}}_{O_2(d)}(F) \;:=\; |V_{O_2}(d)|\cdot F(0,0,0) \;+\; \sum_{e\in O_2(d)} F(e_x,e_y,e_z). \tag{11}
    $$

    В формуле [(11)](#eq:cuboct-3d-integrator) нет ни одного заранее подставленного квадратурного коэффициента квадратурной формулы Ньютона--Котеса.

<a id="thm:main-3"></a>
!!! note "Теорема 4 (Геометрический вывод континуального интеграла Римана и весов)"

    При [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} на оболочке кубооктаэдра [symb:O2_d]{acronym-label="symb:O2_d" acronym-form="singular+short"} и кольце [symb:ZNring]{acronym-label="symb:ZNring" acronym-form="singular+short"} выполнены следующие соотношения:

    1.  **Равновеликое разбиение Архимеда оболочки кубооктаэдра [symb:O2_d]{acronym-label="symb:O2_d" acronym-form="singular+short"}:** проекция 12 вершин [symb:auto:m995b90f3]{acronym-label="symb:auto:m995b90f3" acronym-form="singular+short"} на любую координатную ось [symb:auto:m9c83e727]{acronym-label="symb:auto:m9c83e727" acronym-form="singular+short"} разбивает оболочку на три равновеликих сферических пояса по [symb:auto:m2979e3c4]{acronym-label="symb:auto:m2979e3c4" acronym-form="singular+short"} вершины в каждом:

        $$
        \mathrm{cuboctLayerCount}(d,-1) = \mathrm{cuboctLayerCount}(d,0) = \mathrm{cuboctLayerCount}(d,+1) = d_{\mathrm{in}}(\square) = 4.
        $$

        При сложении экваториального пояса [symb:auto:m44aed592]{acronym-label="symb:auto:m44aed592" acronym-form="singular+short"} (4 вершины) с центральным узлом веса [symb:auto:m6d63e659]{acronym-label="symb:auto:m6d63e659" acronym-form="singular+short"} в операторе [(11)](#eq:cuboct-3d-integrator) послойные веса [symb:auto:m99eec12b]{acronym-label="symb:auto:m99eec12b" acronym-form="singular+short"} путём прямого сложения 4 + 12 = 16 собираются в

        $$
        \bigl(d_{\mathrm{in}}(\square),\; |V_{O_2}(d)|+d_{\mathrm{in}}(\square),\; d_{\mathrm{in}}(\square)\bigr)
         \;=\; (4,\,16,\,4) \;=\; d_{\mathrm{in}}(\square)\cdot(1,\,d_{\mathrm{in}}(\square),\,1) \;=\; 4\times(1,4,1)
        $$

        с полной суммой весов [symb:auto:m59b986ab]{acronym-label="symb:auto:m59b986ab" acronym-form="singular+short"}.

    2.  **Точное совпадение с континуальным интегралом Римана [symb:auto:mcadac1b2]{acronym-label="symb:auto:mcadac1b2" acronym-form="singular+short"}:** для всех степеней [symb:auto:m1f2be9f8]{acronym-label="symb:auto:m1f2be9f8" acronym-form="singular+short"} и трёхмерных квадратичных и кубических форм оператор [(11)](#eq:cuboct-3d-integrator) без остатка воспроизводит континуальный интеграл:

        $$
        \frac{1}{\|e\|_2^2\,|V_{O_2}(d)|}\,\widehat{\mathcal{I}}_{O_2(d)}(x^p) \;=\; \frac{1}{2}\int_{-1}^{+1} x^p\,\mathrm{d}x \quad (0\le p\le 3),
         \qquad
         \frac{1}{\|e\|_2^2\,|V_{O_2}(d)|}\,\widehat{\mathcal{I}}_{O_2(d)}(x^2+y^2+z^2) \;=\; \frac{1}{2^3}\iiint_{[-1,1]^3}(x^2+y^2+z^2)\,\mathrm{d}V = 1.
        $$

    3.  **Безостаточное интегрирование убывающих факториальных степеней Похгаммера и нижняя граница радиуса 512-угольника:** для убывающих факториалов [symb:auto:me1bed01a]{acronym-label="symb:auto:me1bed01a" acronym-form="singular+short"} выполнено [symb:auto:m05252c13]{acronym-label="symb:auto:m05252c13" acronym-form="singular+short"}, а радиус пифагорова ротатора во всех 512 точках ограничен снизу неравенством [symb:auto:m55970a23]{acronym-label="symb:auto:m55970a23" acronym-form="singular+short"}, при этом знаменатель дефекта периметра 512-угольника равен [symb:auto:mebb5f995]{acronym-label="symb:auto:mebb5f995" acronym-form="singular+short"}.

    4.  **Число [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"} как монотонная рациональная функция числа сторон [symb:auto:mac6df731]{acronym-label="symb:auto:mac6df731" acronym-form="singular+short"}, тождество куба вронскиана и устный счёт тригонометрических функций без калькулятора:** на [symb:auto:md1854cae]{acronym-label="symb:auto:md1854cae" acronym-form="singular+short"}-угольнике Вейерштрасса с шагом [symb:auto:m8f084199]{acronym-label="symb:auto:m8f084199" acronym-form="singular+short"} вписанная и описанная рациональные аппроксимации

        $$
        \pi_{\mathrm{in}}(n) = \sum_{j=0}^{n/2-1}\frac{I_s(js)\,W_s(js)}{R_d(js)\,R_d((j+1)s)}\in\mathbb{Q},\qquad
         \pi_{\mathrm{out}}(n) = \sum_{j=0}^{n/2-1}\frac{W_s(js)}{I_s(js)}\in\mathbb{Q}
        $$

        в силу тождества Брахмагупты [symb:auto:m95818b0f]{acronym-label="symb:auto:m95818b0f" acronym-form="singular+short"} удовлетворяют точному *тождеству куба вронскиана*:

        <a id="eq:wronskian-cube-pi-gap"></a>

        $$
        \pi_{\mathrm{out}}(n) - \pi_{\mathrm{in}}(n) \;=\; \sum_{j=0}^{n/2-1}\frac{W_s(js)^3}{I_s(js)\,R_d(js)\,R_d((j+1)s)} \;>\; 0, \tag{12}
        $$

        откуда при каждом удвоении числа сторон [symb:auto:mfcecf49f]{acronym-label="symb:auto:mfcecf49f" acronym-form="singular+short"} ([symb:auto:m4e0552bc]{acronym-label="symb:auto:m4e0552bc" acronym-form="singular+short"}) ширина рациональной вилки сжимается в [symb:auto:mea577d87]{acronym-label="symb:auto:mea577d87" acronym-form="singular+short"} раза ([symb:auto:mc56fc1aa]{acronym-label="symb:auto:mc56fc1aa" acronym-form="singular+short"}), а взвешенная по размерности [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} оценка Гюйгенса и Снеллиуса [symb:auto:m6d565231]{acronym-label="symb:auto:m6d565231" acronym-form="singular+short"} даёт [symb:auto:m695d03b4]{acronym-label="symb:auto:m695d03b4" acronym-form="singular+short"} и [symb:auto:md71c996b]{acronym-label="symb:auto:md71c996b" acronym-form="singular+short"} (8 верных знаков [symb:auto:pi]{acronym-label="symb:auto:pi" acronym-form="singular+short"} в чистых рациональных числах). При этом рациональный оператор синуса на параболе Верле [symb:auto:m4dc75d8c]{acronym-label="symb:auto:m4dc75d8c" acronym-form="singular+short"} для доли [symb:auto:mf55b7e09]{acronym-label="symb:auto:mf55b7e09" acronym-form="singular+short"} прямого угла,

        $$
        \sin_{\mathrm{rat}}(d;\,p,q) \;=\; \frac{d_{\mathrm{in}}(\square)\,p(\|e\|_2^2 q - p)}{d_{\mathrm{out}}(E)(d)\,q^2 - p(\|e\|_2^2 q - p)},
        $$

        вычисляет синус и косинус любого угла без калькулятора в два арифметических действия и на канонических долях прямого угла [symb:auto:m209bb9b8]{acronym-label="symb:auto:m209bb9b8" acronym-form="singular+short"} ([symb:auto:m6c9727a1]{acronym-label="symb:auto:m6c9727a1" acronym-form="singular+short"}) возвращает фундаментальные структурные дроби кубооктаэдра:

        $$
        \sin_{\mathrm{rat}}(10^\circ) = \frac{17}{97},\quad
         \sin_{\mathrm{rat}}(30^\circ) = \frac{1}{2},\quad
         \sin_{\mathrm{rat}}(45^\circ) = \frac{12}{17},\quad
         \sin_{\mathrm{rat}}(60^\circ) = \frac{32}{37},\quad
         \sin_{\mathrm{rat}}(90^\circ) = 1.
        $$

    5.  **Точная сферическая изотропия второго момента [symb:auto:m05f05507]{acronym-label="symb:auto:m05f05507" acronym-form="singular+short"}, закон анизотропии четвёртого момента [symb:auto:m8f8ec37d]{acronym-label="symb:auto:m8f8ec37d" acronym-form="singular+short"} и трёхмерный бескорневой ротатор углов Эйлера [symb:auto:mb22c3503]{acronym-label="symb:auto:mb22c3503" acronym-form="singular+short"} на кубооктаэдре:** для любого волнового вектора [symb:auto:ma4b365d4]{acronym-label="symb:auto:ma4b365d4" acronym-form="singular+short"} направленные моменты оболочки кубооктаэдра [symb:O2_d]{acronym-label="symb:O2_d" acronym-form="singular+short"} удовлетворяют точным алгебраическим тождествам:

        <a id="eq:cuboct-second-fourth-moments"></a>

        $$
        \sum_{e\in O_2(d)} (\mathbf{k}\cdot e)^2 \;=\; |{\triangle}(d)|\,|\mathbf{k}|^2 \;=\; 8\,|\mathbf{k}|^2,\qquad
         \sum_{e\in O_2(d)} (\mathbf{k}\cdot e)^4 \;=\; |V_{O_2}(d)|\,|\mathbf{k}|^4 - d_{\mathrm{in}}(\square)\sum_{i=1}^d k_i^4 \;=\; 12\,|\mathbf{k}|^4 - 4\sum_{i=1}^3 k_i^4, \tag{13}
        $$

        откуда дисперсионное разложение [symb:auto:mbd1b9a1f]{acronym-label="symb:auto:mbd1b9a1f" acronym-form="singular+short"} строго изотропно в ведущем порядке [symb:auto:m05f05507]{acronym-label="symb:auto:m05f05507" acronym-form="singular+short"}, а в четвёртом порядке [symb:auto:m8f8ec37d]{acronym-label="symb:auto:m8f8ec37d" acronym-form="singular+short"} даёт нормированный четвёртый момент [symb:auto:m3115e0d9]{acronym-label="symb:auto:m3115e0d9" acronym-form="singular+short"} вдоль координатной оси [symb:auto:m0303d6c1]{acronym-label="symb:auto:m0303d6c1" acronym-form="singular+short"}, [symb:auto:mcc1b44d3]{acronym-label="symb:auto:mcc1b44d3" acronym-form="singular+short"} вдоль диагонали грани [symb:auto:m43a88720]{acronym-label="symb:auto:m43a88720" acronym-form="singular+short"} и отношение анизотропного инварианта [symb:auto:mc4dfc344]{acronym-label="symb:auto:mc4dfc344" acronym-form="singular+short"} между осью [symb:auto:m0303d6c1]{acronym-label="symb:auto:m0303d6c1" acronym-form="singular+short"} и пространственной диагональю [symb:auto:m791b6b19]{acronym-label="symb:auto:m791b6b19" acronym-form="singular+short"}, равное в точности [symb:auto:mc68a405b]{acronym-label="symb:auto:mc68a405b" acronym-form="singular+short"}. При этом число независимых плоскостей вращения и наклона (число углов Эйлера [symb:auto:m9495d628]{acronym-label="symb:auto:m9495d628" acronym-form="singular+short"}) совпадает с размерностью пространства [symb:dimD]{acronym-label="symb:dimD" acronym-form="singular+short"} исключительно при [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"}, разбивая [symb:auto:m9a3706c8]{acronym-label="symb:auto:m9a3706c8" acronym-form="singular+short"} вершин кубооктаэдра на три взаимно ортогональных экваториальных квадрата [symb:auto:m48907622]{acronym-label="symb:auto:m48907622" acronym-form="singular+short"}, а композиция трёх плоских пифагоровых поворотов Вейерштрасса [symb:auto:mf36cba40]{acronym-label="symb:auto:mf36cba40" acronym-form="singular+short"} по углам Эйлера [symb:auto:m640ddefd]{acronym-label="symb:auto:m640ddefd" acronym-form="singular+short"} осуществляет трёхмерные повороты и наклоны в чистых целых числах с точным сохранением сферической нормы [symb:auto:m3539177a]{acronym-label="symb:auto:m3539177a" acronym-form="singular+short"} и переводит при наклоне [symb:auto:mc9a67860]{acronym-label="symb:auto:mc9a67860" acronym-form="singular+short"} вершину [symb:auto:m43a88720]{acronym-label="symb:auto:m43a88720" acronym-form="singular+short"} плоскости [symb:xy]{acronym-label="symb:xy" acronym-form="singular+short"} через треугольную грань кубооктаэдра точно в вершину [symb:auto:m9b60b416]{acronym-label="symb:auto:m9b60b416" acronym-form="singular+short"} плоскости [symb:yz]{acronym-label="symb:yz" acronym-form="singular+short"}.

## Функционально полный булев базис Поста, представление 3-SAT на треугольных гранях [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} и алгебраическая асимметрия прямой проверки и обращения {#sec:boolean-3sat}

На антиподальных полюсах кольца [symb:auto:me2495473]{acronym-label="symb:auto:me2495473" acronym-form="singular+short"} ([symb:auto:m681295fc]{acronym-label="symb:auto:m681295fc" acronym-form="singular+short"} кодирует истину 1, [symb:auto:m1e620f55]{acronym-label="symb:auto:m1e620f55" acronym-form="singular+short"} кодирует ложь 0) кусочно-линейный ротатор индуцирует два алгебраических канала на треугольных гранях [symb:auto:meba2d278]{acronym-label="symb:auto:meba2d278" acronym-form="singular+short"}:

1.  **Канал 1 (линейный класс Поста [symb:L]{acronym-label="symb:L" acronym-form="singular+short"} --- сложение аргументов до оператора [symb:C3]{acronym-label="symb:C3" acronym-form="singular+short"}):** сдвиг [symb:auto:m482192ec]{acronym-label="symb:auto:m482192ec" acronym-form="singular+short"} меняет знак проекции ([symb:auto:m6521a517]{acronym-label="symb:auto:m6521a517" acronym-form="singular+short"}), а сложение фаз задаёт трехаргументную чётность [symb:auto:mc74408ad]{acronym-label="symb:auto:mc74408ad" acronym-form="singular+short"}:

    <a id="eq:pre-rotator-xor"></a>

    $$
    Q_\square(d)^2\,\mathcal{C}_d(\psi_1+\psi_2+\psi_3) \;\equiv\; \mathcal{C}_d(\psi_1)\,\mathcal{C}_d(\psi_2)\,\mathcal{C}_d(\psi_3), \tag{14}
    $$

    где подгруппа полюсов [symb:auto:m52e7ecc7]{acronym-label="symb:auto:m52e7ecc7" acronym-form="singular+short"} ([symb:auto:m4e711a5c]{acronym-label="symb:auto:m4e711a5c" acronym-form="singular+short"}).

2.  **Канал 2 (нелинейный пороговый класс --- сложение значений после оператора [symb:C3]{acronym-label="symb:C3" acronym-form="singular+short"} с целочисленным делением на [symb:auto:mc604f1f8]{acronym-label="symb:auto:mc604f1f8" acronym-form="singular+short"}):** положим [symb:auto:m2ce814a1]{acronym-label="symb:auto:m2ce814a1" acronym-form="singular+short"}. Поскольку при [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} выполнено [symb:auto:m907a6f02]{acronym-label="symb:auto:m907a6f02" acronym-form="singular+short"}, неполные частные деления на [symb:auto:m0563bdb1]{acronym-label="symb:auto:m0563bdb1" acronym-form="singular+short"} со знаком к нулю задают дизъюнкцию и конъюнкцию без условных ветвлений:

    <a id="eq:post-rotator-or-and"></a>

    $$
    q_{\mathrm{OR}}(\psi_1,\psi_2,\psi_3):= \mathrm{tdiv}\bigl(\Delta_{\mathrm{3SAT}}(\psi_1,\psi_2,\psi_3),\,N_{\mathrm{ring}}(d)\bigr)\in\{0,1\},\qquad
     q_{\mathrm{AND}}(\psi_1,\psi_2,\psi_3):= \mathrm{tdiv}\Bigl(Q_\square(d)+\sum_{k=1}^3\mathcal{C}_d(\psi_k),\,N_{\mathrm{ring}}(d)\Bigr)\in\{0,1\}. \tag{15}
    $$

<a id="thm:main-4"></a>
!!! note "Теорема 5 (Функциональная полнота Поста {}, представление 3-SAT)"

    При [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} на полюсах [symb:auto:mdb1bf621]{acronym-label="symb:auto:mdb1bf621" acronym-form="singular+short"} выполнены следующие точные соотношения:

    1.  **Функциональная полнота Поста и эквивалентность выполнимости 3-SAT нулю частных Канала 2:** во всех [symb:auto:m2175f174]{acronym-label="symb:auto:m2175f174" acronym-form="singular+short"} состояниях [symb:auto:m88c8002e]{acronym-label="symb:auto:m88c8002e" acronym-form="singular+short"} выполнено мультипликативное тождество чётности [(14)](#eq:pre-rotator-xor), частное [symb:auto:mf5efaff6]{acronym-label="symb:auto:mf5efaff6" acronym-form="singular+short"} равно 1 исключительно на [symb:auto:me8eeeacb]{acronym-label="symb:auto:me8eeeacb" acronym-form="singular+short"} и 0 на остальных 7 октантах, а частное дефекта [symb:auto:mbed62aa6]{acronym-label="symb:auto:mbed62aa6" acronym-form="singular+short"} равно 0 на всех 7 выполняющих октантах дизъюнкта [symb:auto:mc8de52c7]{acronym-label="symb:auto:mc8de52c7" acronym-form="singular+short"} и равно 1 ([symb:auto:m9c473357]{acronym-label="symb:auto:m9c473357" acronym-form="singular+short"}) исключительно на запрещённом октанте [symb:auto:mea7d3f52]{acronym-label="symb:auto:mea7d3f52" acronym-form="singular+short"}. Тем самым в силу полиномиальной эквивалентности машины Тьюринга и клеточного автомата ([symb:auto:mbde2d3a3]{acronym-label="symb:auto:mbde2d3a3" acronym-form="singular+short"}, теорема Кука–Левина) всякая булева схема разлагается по Каналу 1 и Каналу 2, а выполнимость формулы 3-SAT из [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"} дизъюнктов эквивалентна равенству [symb:auto:m3276a32b]{acronym-label="symb:auto:m3276a32b" acronym-form="singular+short"}.

    2.  **Неинъективная склейка остатка [symb:auto:m0be1f643]{acronym-label="symb:auto:m0be1f643" acronym-form="singular+short"} в прямой верификации ([symb:auto:mf283542d]{acronym-label="symb:auto:mf283542d" acronym-form="singular+short"}):** оператор прямого вычисления [symb:auto:mb3d2ed00]{acronym-label="symb:auto:mb3d2ed00" acronym-form="singular+short"} отбрасывает трёхзначный остаток [symb:auto:m811b51f8]{acronym-label="symb:auto:m811b51f8" acronym-form="singular+short"} и склеивает [symb:auto:m8fe94a90]{acronym-label="symb:auto:m8fe94a90" acronym-form="singular+short"} различных входных октантов в один и тот же выход [symb:auto:m64976fbb]{acronym-label="symb:auto:m64976fbb" acronym-form="singular+short"} (семикратное ветвление прообраза [symb:auto:me2c92a6d]{acronym-label="symb:auto:me2c92a6d" acronym-form="singular+short"} на каждой грани при обращении).

    3.  **Тождественная аннигиляция линейного градиента Канала 2 на инвариантах чётности Канала 1 и некоммутативность каналов:** для четвёрки дизъюнктов 3-SAT, кодирующей линейное уравнение чётности Канала 1 ([symb:auto:m7271e8c8]{acronym-label="symb:auto:m7271e8c8" acronym-form="singular+short"}), сумма линейных проекций [symb:C3]{acronym-label="symb:C3" acronym-form="singular+short"} по всем четырём дизъюнктам тождественно равна нулю во всех 8 октантах ([symb:auto:m3d892591]{acronym-label="symb:auto:m3d892591" acronym-form="singular+short"}), а сам ротатор [symb:C3]{acronym-label="symb:C3" acronym-form="singular+short"} и пороговое частное [symb:auto:mf5efaff6]{acronym-label="symb:auto:mf5efaff6" acronym-form="singular+short"} Канала 2 нелинейны и недистрибутивны относительно сложения фаз Канала 1 ([symb:auto:m9ca91bba]{acronym-label="symb:auto:m9ca91bba" acronym-form="singular+short"} и [symb:auto:mb1df75f5]{acronym-label="symb:auto:mb1df75f5" acronym-form="singular+short"}).

    4.  **Неразрешимость одноточечной обратной задачи глубины [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"} на конусе кубооктаэдра (обращение эволюции на [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"} тактов и одноточечная обратная задача рассеяния):** при восстановлении состояния на глубине (или в прошлом за) [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"} шагов по локальному замеру в одном узле [symb:auto:mcd5ffc6c]{acronym-label="symb:auto:mcd5ffc6c" acronym-form="singular+short"} сферический фронт [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-й координационной оболочки кубооктаэдра содержит [symb:auto:m7e2f1d58]{acronym-label="symb:auto:m7e2f1d58" acronym-form="singular+short"} равноудалённых узлов, полный объём обратного конуса [symb:auto:mba2665f2]{acronym-label="symb:auto:mba2665f2" acronym-form="singular+short"} удовлетворяет кубическому тождеству [symb:auto:m53e28533]{acronym-label="symb:auto:m53e28533" acronym-form="singular+short"} ([symb:auto:meedd95ff]{acronym-label="symb:auto:meedd95ff" acronym-form="singular+short"}), склейка [symb:auto:m0be1f643]{acronym-label="symb:auto:m0be1f643" acronym-form="singular+short"} в Канале 2 порождает [symb:auto:mdf033513]{acronym-label="symb:auto:mdf033513" acronym-form="singular+short"} неразличимых прообразов вдоль каждого луча ([symb:auto:m01b188f0]{acronym-label="symb:auto:m01b188f0" acronym-form="singular+short"} при [symb:auto:mf64a50a9]{acronym-label="symb:auto:mf64a50a9" acronym-form="singular+short"}), а замкнутые четвёрки чётности с [symb:auto:mee1b36e7]{acronym-label="symb:auto:mee1b36e7" acronym-form="singular+short"} образуют безотражательные ядра с нулевым линейным откликом в точке наблюдения.

## Конструктивные когомологии де Рама и Стокса и Гаусса--Остроградского и Черна, линейная алгебра без деления и конечно-аддитивная мера без аксиомы выбора {#sec:constructive-foundations}

Теоремы [Теорема 2](#thm:main-1)--[Теорема 5](#thm:main-4) показывают, что дифференциальное и интегральное исчисление, тригонометрия, евклидовы вращения [symb:auto:m26627bf8]{acronym-label="symb:auto:m26627bf8" acronym-form="singular+short"} и булева теория сложности строятся над [symb:auto:Z]{acronym-label="symb:auto:Z" acronym-form="singular+short"} и [symb:Qfield]{acronym-label="symb:Qfield" acronym-form="singular+short"} без несчётного континуума [symb:auto:R]{acronym-label="symb:auto:R" acronym-form="singular+short"} и без аксиомы выбора (`Classical.choice`). Следующая теорема замыкает это построение на дифференциальную топологию (комплекс де Рама [symb:auto:mda54b6e3]{acronym-label="symb:auto:mda54b6e3" acronym-form="singular+short"}), линейную алгебру и теорию меры.

<a id="thm:main-5"></a>
!!! note "Теорема 6 (Конструктивные когомологии де Рама и Стокса и Гаусса–Остроградского и Черна)"

    При [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} на кольце [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} и комплексе кубооктаэдра [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"} выполнены следующие точные конструктивные соотношения:

    1.  **Евклидово расщепление связности [symb:auto:md148247c]{acronym-label="symb:auto:md148247c" acronym-form="singular+short"} и вариационный максимум на [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-грани:** для всех [symb:auto:m7831c511]{acronym-label="symb:auto:m7831c511" acronym-form="singular+short"} деление с остатком [symb:auto:maf498a64]{acronym-label="symb:auto:maf498a64" acronym-form="singular+short"}, [symb:auto:me5af3c0c]{acronym-label="symb:auto:me5af3c0c" acronym-form="singular+short"} удовлетворяет [symb:auto:m03eea8ea]{acronym-label="symb:auto:m03eea8ea" acronym-form="singular+short"}; при этом на полупериоде [symb:auto:mbe9dd156]{acronym-label="symb:auto:mbe9dd156" acronym-form="singular+short"} ([symb:auto:m3bb6a62b]{acronym-label="symb:auto:m3bb6a62b" acronym-form="singular+short"}) сопряжённые компоненты [symb:auto:m294d1c4d]{acronym-label="symb:auto:m294d1c4d" acronym-form="singular+short"} и [symb:auto:m92b9a9a1]{acronym-label="symb:auto:m92b9a9a1" acronym-form="singular+short"} удовлетворяют линейному закону сохранения [symb:auto:mdbb49969]{acronym-label="symb:auto:mdbb49969" acronym-form="singular+short"}, а их квадратичная форма [symb:auto:maf1796b1]{acronym-label="symb:auto:maf1796b1" acronym-form="singular+short"} достигает глобального максимума [symb:auto:mac1c119a]{acronym-label="symb:auto:mac1c119a" acronym-form="singular+short"} в единственной точке стационарной фазы Френеля [symb:auto:m10d5720c]{acronym-label="symb:auto:m10d5720c" acronym-form="singular+short"}.

    2.  **Конструктивная теорема Стокса ([symb:auto:ma59c7bfb]{acronym-label="symb:auto:ma59c7bfb" acronym-form="singular+short"}) и целочисленное квантование класса Черна:** для любой 0-коцепи [symb:auto:m6e44354e]{acronym-label="symb:auto:m6e44354e" acronym-form="singular+short"} на вершинах замкнутой 4-цикловой грани [symb:auto:m4a0a1921]{acronym-label="symb:auto:m4a0a1921" acronym-form="singular+short"} точная кограница [symb:auto:mf2294aef]{acronym-label="symb:auto:mf2294aef" acronym-form="singular+short"}, вследствие чего циркуляция связности [symb:auto:m2ecb9234]{acronym-label="symb:auto:m2ecb9234" acronym-form="singular+short"} всегда кратна периоду кольца:

        $$
        (d_1 r)_f \;=\; 512\,n_f \;\in\; 512\,\mathbb{Z},\qquad
         n_f:= -\sum_{e\in\partial f} q_e \in \mathbb{Z}
        $$

        (в частности, на вихревом репере [symb:auto:m1ae550d7]{acronym-label="symb:auto:m1ae550d7" acronym-form="singular+short"} выполнено [symb:auto:me760ffc9]{acronym-label="symb:auto:me760ffc9" acronym-form="singular+short"} и [symb:auto:m2eb8c19c]{acronym-label="symb:auto:m2eb8c19c" acronym-form="singular+short"}).

    3.  **Конструктивная теорема Гаусса–Остроградского ([symb:auto:m02f9d3c3]{acronym-label="symb:auto:m02f9d3c3" acronym-form="singular+short"} на замкнутой поверхности [symb:auto:m6c63e81b]{acronym-label="symb:auto:m6c63e81b" acronym-form="singular+short"}):** для любой целочисленной 1-коцепи [symb:auto:mad704a14]{acronym-label="symb:auto:mad704a14" acronym-form="singular+short"} на 12 рёбрах куба сумма ориентированных потоков [symb:auto:md331aa73]{acronym-label="symb:auto:md331aa73" acronym-form="singular+short"} по всем [symb:auto:m01a15d4f]{acronym-label="symb:auto:m01a15d4f" acronym-form="singular+short"} граням замкнутой поверхности куба тождественно равна нулю ([symb:auto:m5cdd4566]{acronym-label="symb:auto:m5cdd4566" acronym-form="singular+short"}).

    4.  **Линейная алгебра без деления на переменные знаменатели ([symb:SL2Z]{acronym-label="symb:SL2Z" acronym-form="singular+short"} и нильпотентное обращение):** симплектический шаг Верле [symb:auto:m4e435d02]{acronym-label="symb:auto:m4e435d02" acronym-form="singular+short"} ([symb:auto:m3192f0a5]{acronym-label="symb:auto:m3192f0a5" acronym-form="singular+short"}) обращается на месте отображением [symb:auto:m2c2e9cc1]{acronym-label="symb:auto:m2c2e9cc1" acronym-form="singular+short"}, а 4-мерный нильпотентный оператор [symb:auto:ma81e1f0c]{acronym-label="symb:auto:ma81e1f0c" acronym-form="singular+short"} ([symb:auto:mcda953b4]{acronym-label="symb:auto:mcda953b4" acronym-form="singular+short"}, [symb:auto:mcb8332d4]{acronym-label="symb:auto:mcb8332d4" acronym-form="singular+short"}) обращается конечным трёхчленным рядом Неймана [symb:auto:m9e937d62]{acronym-label="symb:auto:m9e937d62" acronym-form="singular+short"}.

    5.  **Свободная от аксиомы выбора и парадокса Банаха–Тарского конечная аддитивность меры:** разбиение шара кубооктаэдра [symb:auto:m188e2bcb]{acronym-label="symb:auto:m188e2bcb" acronym-form="singular+short"} на центральный узел и дизъюнктные координационные сферы [symb:auto:md530fd46]{acronym-label="symb:auto:md530fd46" acronym-form="singular+short"} строго сохраняет целочисленный объём [symb:auto:m3c25f37c]{acronym-label="symb:auto:m3c25f37c" acronym-form="singular+short"}, причём [symb:auto:mf6caac26]{acronym-label="symb:auto:mf6caac26" acronym-form="singular+short"}.

<a id="thm:main-6"></a>
!!! note "Теорема 7 (Скелетное матричное разложение уравнения Пиллаи)"

    Для экспоненциального диофантова уравнения [symb:auto:m589e780e]{acronym-label="symb:auto:m589e780e" acronym-form="singular+short"} ([symb:auto:m7c59ca4a]{acronym-label="symb:auto:m7c59ca4a" acronym-form="singular+short"}) выполнены следующие точные матричные и квадратично-конусные соотношения:

    1.  **Скелетная факторизация суставов и тождество перехода ранга 1:** каждая внутренняя пара показателей $(a,b)$ ($1\le a\le m-1$, $1\le b\le n-1$) задаёт $2\times 2$-матрицу сустава $M_{a,b} = \begin{pmatrix} A x^{m-a} & B y^{n-b} \\ y^b & x^a \end{pmatrix}$ с инвариантным определителем $\det M_{a,b} = C$. Нормированная матрица перехода между суставами $\widetilde{P} = \frac{1}{C} M_{a,b}^{\mathrm{adj}} M_{a',b'}\in\mathrm{SL}_2(\mathbb{Q})$ ($\det\widetilde{P} = +1$, $\Delta a = a'-a$, $\Delta b = b'-b$) подчиняется точному разложению ранга $1$:

        $$
        \widetilde{P} \;-\; \begin{pmatrix} y^{\Delta b} & 0 \\ 0 & x^{\Delta a} \end{pmatrix}
         \;=\; \frac{x^{\Delta a}y^{\Delta b}-1}{C}\,\begin{pmatrix} -x^a \\ y^b \end{pmatrix}\begin{pmatrix} A x^{m-a'} & B y^{n-b'} \end{pmatrix}.
        $$

    2.  **Прямолинейные образующие изотропного конуса дискриминанта, точная факторизация вдоль образующих и квартет нильпотентных жордановых замков в [symb:SL2Z]{acronym-label="symb:SL2Z" acronym-form="singular+short"} ([symb:auto:m66139de8]{acronym-label="symb:auto:m66139de8" acronym-form="singular+short"}):** в координатах квадратичной формы [symb:auto:m0c80b09f]{acronym-label="symb:auto:m0c80b09f" acronym-form="singular+short"}, [symb:auto:m34e2b634]{acronym-label="symb:auto:m34e2b634" acronym-form="singular+short"}, [symb:auto:m592c518b]{acronym-label="symb:auto:m592c518b" acronym-form="singular+short"} характеристический дискриминант равен [symb:auto:maf4c8d98]{acronym-label="symb:auto:maf4c8d98" acronym-form="singular+short"}. На симметричных локтях ([symb:auto:ma19ebadd]{acronym-label="symb:auto:ma19ebadd" acronym-form="singular+short"}, [symb:auto:m74de7e0e]{acronym-label="symb:auto:m74de7e0e" acronym-form="singular+short"}, [symb:auto:m352b93c4]{acronym-label="symb:auto:m352b93c4" acronym-form="singular+short"}) выполнено [symb:auto:m5013fd91]{acronym-label="symb:auto:m5013fd91" acronym-form="singular+short"}, вдоль прямолинейной образующей конуса [symb:auto:m82847465]{acronym-label="symb:auto:m82847465" acronym-form="singular+short"} действует тождество [symb:auto:m451b6f12]{acronym-label="symb:auto:m451b6f12" acronym-form="singular+short"}, а из [symb:auto:m49b03da8]{acronym-label="symb:auto:m49b03da8" acronym-form="singular+short"} на изотропном конусе [symb:auto:mf0e60b00]{acronym-label="symb:auto:mf0e60b00" acronym-form="singular+short"} ([symb:auto:m6b0636f7]{acronym-label="symb:auto:m6b0636f7" acronym-form="singular+short"}) следует точная факторизация [symb:auto:med44c572]{acronym-label="symb:auto:med44c572" acronym-form="singular+short"}. Для взаимно простых оснований условие [symb:auto:m1bfeee0b]{acronym-label="symb:auto:m1bfeee0b" acronym-form="singular+short"} порождает четыре канонических жордановых замка:

        $$
        \begin{aligned}
         3^2 - 2^3 &= 1 = 1\times 1 &\implies k &= 6 = |\square(3)|, &\quad \widetilde{P}_{\mathrm{I}} &= \begin{pmatrix} -7 & -6 \\ 6 & 5 \end{pmatrix} \quad (6^2 = 36,\ \operatorname{Tr}=-2), \\
         2^5 - 3^3 &= 5 = 5\times 1 &\implies k &= 12 = |V(O_2)|, &\quad \widetilde{P}_{\mathrm{II}} &= \begin{pmatrix} -13 & -12 \\ 12 & 11 \end{pmatrix} \quad (12^2 = 144,\ \operatorname{Tr}=-2), \\
         5^3 - 3^4 &= 44 = 22\times 2 &\implies k &= 15 = 3\cdot 5, &\quad \widetilde{P}_{\mathrm{III}} &= \begin{pmatrix} -16 & -15 \\ 15 & 14 \end{pmatrix} \quad (30^2 = 900,\ \operatorname{Tr}=-2), \\
         2^{10} - 5^4 &= 399 = 133\times 3 &\implies k &= 40 = 4^2+5^2-1, &\quad \widetilde{P}_{\mathrm{IV}} &= \begin{pmatrix} -39 & -40 \\ 40 & 41 \end{pmatrix} \quad (2^7-2^3 = 5^3-5^1 = 120,\ \operatorname{Tr}=+2).
         \end{aligned}
        $$

<a id="thm:main-7"></a>
!!! note "Теорема 8 (Трёхэтажная рекурсия спуска, определитель матрицы Ганкеля)"

    Для всякого решения уравнения [symb:auto:m589e780e]{acronym-label="symb:auto:m589e780e" acronym-form="singular+short"} выполнены следующие рекуррентные и вронскианные тождества:

    1.  **Унимодулярная матрица показателей Фарея и соотношения Безу и реконструкция оснований:** при $\gcd(m,n)=1$ родительские суставы медианты Фарея и соотношения Безу $(a,b)$ и $(a',b') = (m-a,n-b)$ образуют матрицу показателей $E_{\mathrm{B\acute{e}zout}} = \begin{pmatrix} a & b \\ a' & b' \end{pmatrix}\in\mathrm{SL}_2(\mathbb{Z})$ ($a b' - a' b = +1$), восстанавливающую основания $(x^a)^{b'} = x\cdot (x^{a'})^b$ и $(y^{b'})^a = y\cdot (y^b)^{a'}$.

    2.  **Трёхэтажный закон рекурсивного спуска, определитель матрицы Ганкеля и взаимность биномиальной делимости этажей [symb:auto:m29293f3a]{acronym-label="symb:auto:m29293f3a" acronym-form="singular+short"}:** вдоль любого луча [symb:auto:m68948798]{acronym-label="symb:auto:m68948798" acronym-form="singular+short"} последовательные этажные разности [symb:auto:m985ffa8c]{acronym-label="symb:auto:m985ffa8c" acronym-form="singular+short"} удовлетворяют не зависящей от весов [symb:auto:mbc69518b]{acronym-label="symb:auto:mbc69518b" acronym-form="singular+short"} трёхчленной рекурсии [symb:auto:m261df0f9]{acronym-label="symb:auto:m261df0f9" acronym-form="singular+short"} и квадратичному соотношению для матрицы Ганкеля [symb:auto:m45f1b471]{acronym-label="symb:auto:m45f1b471" acronym-form="singular+short"} (образующему на [symb:auto:m444baf9c]{acronym-label="symb:auto:m444baf9c" acronym-form="singular+short"} палиндром [symb:auto:m4508d9ee]{acronym-label="symb:auto:m4508d9ee" acronym-form="singular+short"} с [symb:auto:m655db3af]{acronym-label="symb:auto:m655db3af" acronym-form="singular+short"}), а законы биномиальной делимости этажей [symb:auto:m1fada692]{acronym-label="symb:auto:m1fada692" acronym-form="singular+short"} и [symb:auto:m5de1ed2a]{acronym-label="symb:auto:m5de1ed2a" acronym-form="singular+short"} ([symb:auto:ma4a14695]{acronym-label="symb:auto:ma4a14695" acronym-form="singular+short"}, [symb:auto:mf33143e8]{acronym-label="symb:auto:mf33143e8" acronym-form="singular+short"}) обнаруживают на [symb:auto:m6b8b6490]{acronym-label="symb:auto:m6b8b6490" acronym-form="singular+short"} точный зеркальный обмен частных [symb:auto:m37c1a67a]{acronym-label="symb:auto:m37c1a67a" acronym-form="singular+short"} между этажами [symb:auto:me5eb05bb]{acronym-label="symb:auto:me5eb05bb" acronym-form="singular+short"} и [symb:auto:mb650f578]{acronym-label="symb:auto:mb650f578" acronym-form="singular+short"}.

    3.  **Невырожденная башня Вронскианов Паде и Туэ, межэтажный Вронскиан [symb:auto:mc6fa1c56]{acronym-label="symb:auto:mc6fa1c56" acronym-form="singular+short"} и бескорневые законы столкновения в 9 клетках:** пары показателей $(m,n)$ разбиваются по модулю $d=3$ на $d^2=9$ клеток вычетов $(m\bmod 3,n\bmod 3)\in\{0,1,2\}^2$, сводясь в каждой клетке к уравнению $\widetilde{A} X^3 - \widetilde{B} Y^3 = C$ ($U = \widetilde{A} X^3,\ V = \widetilde{B} Y^3$). Однородные целочисленные многочлены Паде $\widehat{P}_1 = U + 2V$, $\widehat{P}_2 = 5U^2 + 35UV + 14V^2$, $\widehat{P}_3 = 2U^3 + 30U^2V + 42UV^2 + 7V^3$ (с суммами коэффициентов $1, 3, 54, 81 = 3^4$) образуют $2\times 2$-матрицы вронскиана $\mathcal{M}_N = \begin{pmatrix} \mathcal{X}_N & \mathcal{Y}_N \\ \mathcal{X}_{N+1} & \mathcal{Y}_{N+1} \end{pmatrix}$ ($\mathcal{X}_N = X\widehat{P}_N,\ \mathcal{Y}_N = Y\widehat{Q}_N$) с точными определителями $\det\mathcal{M}_N = -(3N+1) X Y C^{2N+1}$ (множители $(1, 4, 7)$ при $N = 0, 1, 2$). Для любой второй точки $(X',Y')$ в той же клетке ($\widetilde{A}(X')^3 - \widetilde{B}(Y')^3 = C'$) целочисленные инварианты столкновения $I_N = Y'\mathcal{X}_N - X'\mathcal{Y}_N$ подчиняются бескорневому правилу Крамера нижней оценки $\mathcal{Y}_{N+1} I_N - \mathcal{Y}_N I_{N+1} = (3N+1) X Y Y' C^{2N+1}\ne 0$ ($\max(|I_N|,|I_{N+1}|)\ge 1$) и бескорневому закону кубического сжатия $\widetilde{A} I_N \Phi_3(Y'\mathcal{X}_N, X'\mathcal{Y}_N) = (Y')^3 C^{2N+1} R_N(U,V) - C'\mathcal{Y}_N^3$. Более того, сцепление квадратичного этажа $k=2$ ($\widehat{P}_{1,2} = U+3V,\ \widehat{Q}_{1,2} = 3U+V$, $U\widehat{P}_{1,2}^2 - V\widehat{Q}_{1,2}^2 \equiv C^3$) с кубическим этажом $k=3$ ($\widehat{P}_{1,3} = U+2V,\ \widehat{Q}_{1,3} = 2U+V$) одного и того же решения $(U,V)$ порождает $(U+V)\widehat{P}_{1,2}^2 - \widehat{P}_{1,3}^3 \equiv V(U^2+3UV+V^2)$, $(U+V)\widehat{Q}_{1,2}^2 - \widehat{Q}_{1,3}^3 \equiv U(U^2+3UV+V^2)$ и межэтажный Вронскиан $\det\mathcal{W}_{2,3} = \widehat{Q}_{1,2}^2\widehat{P}_{1,3}^3 - \widehat{P}_{1,2}^2\widehat{Q}_{1,3}^3 \equiv C^3(U^2+3UV+V^2)$ ($\det\mathcal{W}_{2,3}(9,8) = 361 = 19^2$ на Замке I).

<a id="thm:main-8"></a>
!!! note "Теорема 9 (Ограниченное через радикал этажное разложение [symb:auto:ma9993e36]{acronym-label='symb:auto:ma9993e36' acronym-form='singular+short'}-троек)"

    Для всякой взаимно простой тройки [symb:auto:mdeae6eec]{acronym-label="symb:auto:mdeae6eec" acronym-form="singular+short"} ([symb:auto:m28ef3194]{acronym-label="symb:auto:m28ef3194" acronym-form="singular+short"}) выполнены следующие тернарные этажные соотношения:

    1.  **Ограниченное через радикал этажное погружение:** на каждом этаже [symb:auto:ma3fa1651]{acronym-label="symb:auto:ma3fa1651" acronym-form="singular+short"} разложение [symb:auto:m03ae97a3]{acronym-label="symb:auto:m03ae97a3" acronym-form="singular+short"} погружает тройку в уравнение [symb:auto:m2b2f9592]{acronym-label="symb:auto:m2b2f9592" acronym-form="singular+short"} с ограниченным через радикал произведением корневых весов [symb:auto:m8358a96d]{acronym-label="symb:auto:m8358a96d" acronym-form="singular+short"} (на верхнем этаже Замка IV [symb:auto:mfd633001]{acronym-label="symb:auto:mfd633001" acronym-form="singular+short"} с [symb:auto:med8d60a2]{acronym-label="symb:auto:med8d60a2" acronym-form="singular+short"} при [symb:auto:mb650f578]{acronym-label="symb:auto:mb650f578" acronym-form="singular+short"} имеем [symb:auto:m9adb71e3]{acronym-label="symb:auto:m9adb71e3" acronym-form="singular+short"} с [symb:auto:m928e3e89]{acronym-label="symb:auto:m928e3e89" acronym-form="singular+short"} и зазором валов [symb:auto:m8b8dc8f0]{acronym-label="symb:auto:m8b8dc8f0" acronym-form="singular+short"}).

    2.  **Единая [symb:auto:m455948a7]{acronym-label="symb:auto:m455948a7" acronym-form="singular+short"}-окаймлённая матрица разности степеней Пиллаи–[symb:auto:ma9993e36]{acronym-label="symb:auto:ma9993e36" acronym-form="singular+short"} и тернарный закон треугольных дефектов:** для любого разбиения $A = a_1 a_2,\ B = b_1 b_2,\ C = c_1 c_2$ при $A + B = C$ окаймлённая $3\times 3$-матрица $\mathcal{M}_3 = \begin{pmatrix} c_2 & a_2 & b_2 \\ a_1 & c_1 & 0 \\ b_1 & 0 & c_1 \end{pmatrix}$ имеет определитель $\det\mathcal{M}_3 = c_1(C-A-B) \equiv 0$, главные $2\times 2$-миноры $(B, A, c_1^2)$ и союзную матрицу ранга $1$ $\mathcal{M}_3^{\mathrm{adj}} = (c_1,-a_1,-b_1)^T(c_1,-a_2,-b_2)$, удовлетворяющую $(\mathcal{M}_3^{\mathrm{adj}})^2 = (c_1^2+C)\mathcal{M}_3^{\mathrm{adj}}$ (на $3 + 5^3 = 2^7 = 128$ след равен $\operatorname{Tr}\mathcal{M}_3^{\mathrm{adj}} = 4^2 + 128 = 144 = 12^2$), а нижний и верхний треугольные дефекты $\Delta_{\mathrm{low}} = c_1 - (a_1+b_1)$, $\Delta_{\mathrm{high}} = c_2 - (a_2+b_2)$ подчиняются балансу $(a_1+b_1)\Delta_{\mathrm{high}} + c_2\Delta_{\mathrm{low}} = -(a_1 b_2 + a_2 b_1) < 0$.

    3.  **Циклическая 9-факторная параметризация нильпотентного кросс-этажного конуса и расширение радикала:** при сдвиге этажей [symb:auto:mbe58d71c]{acronym-label="symb:auto:mbe58d71c" acronym-form="singular+short"} ([symb:auto:m68d1aae9]{acronym-label="symb:auto:m68d1aae9" acronym-form="singular+short"}) переход ранга 1 [symb:auto:mb95a7b4d]{acronym-label="symb:auto:mb95a7b4d" acronym-form="singular+short"} имеет след [symb:auto:md7c1564b]{acronym-label="symb:auto:md7c1564b" acronym-form="singular+short"}, откуда условие нильпотентности [symb:auto:me42b1f46]{acronym-label="symb:auto:me42b1f46" acronym-form="singular+short"} ([symb:auto:m55d41566]{acronym-label="symb:auto:m55d41566" acronym-form="singular+short"}) порождает универсальное циклическое 9-факторное тождество

        $$
        u_a(u_b - u_c)(u_b u_c - 1) \;+\; u_b(u_c - u_a)(u_a u_c - 1) \;\equiv\; u_c(u_b - u_a)(u_a u_b - 1),
        $$

        в котором взаимная простота [symb:auto:mf6030023]{acronym-label="symb:auto:mf6030023" acronym-form="singular+short"} принудительно инжектирует в [symb:auto:m23aa74a0]{acronym-label="symb:auto:m23aa74a0" acronym-form="singular+short"} новые простые делители, взаимно простые с [symb:auto:m74b28334]{acronym-label="symb:auto:m74b28334" acronym-form="singular+short"} (порождая [symb:auto:mb378f13d]{acronym-label="symb:auto:mb378f13d" acronym-form="singular+short"} при [symb:auto:m45bd1c43]{acronym-label="symb:auto:m45bd1c43" acronym-form="singular+short"} и [symb:auto:m6a2a9867]{acronym-label="symb:auto:m6a2a9867" acronym-form="singular+short"}, т.е. [symb:auto:m2a753778]{acronym-label="symb:auto:m2a753778" acronym-form="singular+short"}, при [symb:auto:m76d1ff6d]{acronym-label="symb:auto:m76d1ff6d" acronym-form="singular+short"}). Наконец, при инволюции валов [symb:auto:m65ea5669]{acronym-label="symb:auto:m65ea5669" acronym-form="singular+short"} горизонтальный [symb:auto:m455948a7]{acronym-label="symb:auto:m455948a7" acronym-form="singular+short"}-инвариант следа [symb:auto:m08d63166]{acronym-label="symb:auto:m08d63166" acronym-form="singular+short"} и вертикальный [symb:auto:md357164a]{acronym-label="symb:auto:md357164a" acronym-form="singular+short"}-инвариант конуса [symb:auto:m0fc74aa8]{acronym-label="symb:auto:m0fc74aa8" acronym-form="singular+short"} связаны отношением [symb:auto:m8a27ec2a]{acronym-label="symb:auto:m8a27ec2a" acronym-form="singular+short"} и на Замке III ([symb:auto:me755b545]{acronym-label="symb:auto:me755b545" acronym-form="singular+short"}) дают двойное пифагорово тождество [symb:auto:m50f60fa0]{acronym-label="symb:auto:m50f60fa0" acronym-form="singular+short"}.

    4.  **Двусторонний изоморфизм переноса между дискретным и непрерывным носителями ([symb:auto:mc6691816]{acronym-label="symb:auto:mc6691816" acronym-form="singular+short"}), стереографический гомеоморфизм [symb:auto:mabee66e1]{acronym-label="symb:auto:mabee66e1" acronym-form="singular+short"}, трёхканальная [symb:auto:m455948a7]{acronym-label="symb:auto:m455948a7" acronym-form="singular+short"}-матрица Паде и Туэ [symb:auto:maa1cec65]{acronym-label="symb:auto:maa1cec65" acronym-form="singular+short"} и двойной диофантово ограничение гипотезы Ферма–Каталана:** во всех 512 точках кольца [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} прямой рациональный подъём [symb:auto:m9f35cebb]{acronym-label="symb:auto:m9f35cebb" acronym-form="singular+short"} с дискретного [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-носителя [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"} на евклидову окружность непрерывного носителя [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"} ([symb:auto:m89084886]{acronym-label="symb:auto:m89084886" acronym-form="singular+short"}) удовлетворяет тождеству сохранения [symb:auto:m2083294e]{acronym-label="symb:auto:m2083294e" acronym-form="singular+short"} ([symb:auto:m91dc85a9]{acronym-label="symb:auto:m91dc85a9" acronym-form="singular+short"}) и обращается без квадратных корней линейным сдвигом [symb:auto:mf917968e]{acronym-label="symb:auto:mf917968e" acronym-form="singular+short"}. Нормировка [symb:auto:mf472541a]{acronym-label="symb:auto:mf472541a" acronym-form="singular+short"} в композиции со стереографической проекцией окружности Вейерштрасса [symb:auto:mbc86b997]{acronym-label="symb:auto:mbc86b997" acronym-form="singular+short"} задаёт точный алгебраический гомеоморфизм [symb:auto:m2f46db69]{acronym-label="symb:auto:m2f46db69" acronym-form="singular+short"} с рациональным обратным [symb:auto:m663f2a1f]{acronym-label="symb:auto:m663f2a1f" acronym-form="singular+short"}, погружающий экспоненциальные замки в квадранты ротатора: [symb:auto:m400c0347]{acronym-label="symb:auto:m400c0347" acronym-form="singular+short"} ([symb:auto:md641c925]{acronym-label="symb:auto:md641c925" acronym-form="singular+short"}), [symb:auto:m37d24138]{acronym-label="symb:auto:m37d24138" acronym-form="singular+short"} ([symb:auto:md64ca619]{acronym-label="symb:auto:md64ca619" acronym-form="singular+short"}) в Квадранте I и [symb:auto:m8d1c9560]{acronym-label="symb:auto:m8d1c9560" acronym-form="singular+short"} при [symb:auto:m160353ab]{acronym-label="symb:auto:m160353ab" acronym-form="singular+short"} в Квадранте II. Наконец, объединение трёх кубических каналов Паде любой тройки [symb:auto:mdeae6eec]{acronym-label="symb:auto:mdeae6eec" acronym-form="singular+short"} образует сингулярную [symb:auto:m455948a7]{acronym-label="symb:auto:m455948a7" acronym-form="singular+short"}-матрицу

        $$
        \mathcal{P}_3(A,B,C) \;=\; \begin{pmatrix}
         A^2(B+C) & (B+2C)^3 & (2B+C)^3 \\
         (A+2C)^3 & B^2(A+C) & (2A+C)^3 \\
         (A-2B)^3 & (2A-B)^3 & C^2(A-B)
         \end{pmatrix},\qquad
         \mathcal{P}_3(A,B,C)\begin{pmatrix} A \\ B \\ -C \end{pmatrix} \;\equiv\; \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix},
        $$

        с определителем [symb:auto:m0b9f8900]{acronym-label="symb:auto:m0b9f8900" acronym-form="singular+short"} и следом [symb:auto:mc9921950]{acronym-label="symb:auto:mc9921950" acronym-form="singular+short"} ([symb:auto:meb76b97c]{acronym-label="symb:auto:meb76b97c" acronym-form="singular+short"}), а общее основание [symb:auto:me93f8c5e]{acronym-label="symb:auto:me93f8c5e" acronym-form="singular+short"} связывает сумму коэффициентов полинома Паде [symb:auto:mc880d32a]{acronym-label="symb:auto:mc880d32a" acronym-form="singular+short"} и полный модуль кольца фаз [symb:auto:m58de03a7]{acronym-label="symb:auto:m58de03a7" acronym-form="singular+short"} двойным диофантовым соотношением гипотезы Ферма–Каталана [symb:auto:m07386ac8]{acronym-label="symb:auto:m07386ac8" acronym-form="singular+short"} и [symb:auto:md5ec0fa3]{acronym-label="symb:auto:md5ec0fa3" acronym-form="singular+short"}.

    5.  **Трёхмерный ортогональный репер планетарного дифференциала [symb:F3frame]{acronym-label="symb:F3frame" acronym-form="singular+short"}, закон скольжения шестерён Брахмагупты, невырожденная матрица Ганкеля и определителя Вандермонда [symb:H3hankel]{acronym-label="symb:H3hankel" acronym-form="singular+short"}, интерполяционные проекторы для матрицы Вандермонда межшестерённых зазоров и матрица кубов Безу и Гаусса [symb:auto:mfe3c8ea5]{acronym-label="symb:auto:mfe3c8ea5" acronym-form="singular+short"}:** для любого планетарного дифференциала $A + B = C$ ($A = a_1 a_2,\ B = b_1 b_2,\ C = c_1 c_2$) вектор радиусов шестерён $\mathbf{r} = (a_1,b_1,c_1)\in\mathbb{Z}^3$ и вектор чисел оборотов $\mathbf{\omega} = (a_2,b_2,-c_2)\in\mathbb{Z}^3$ строго ортогональны ($\mathbf{r}\cdot\mathbf{\omega} = A+B-C = 0$) и вместе с осью сателлита $\mathbf{n} = \mathbf{r}\times\mathbf{\omega} = (-M_{BC},M_{CA},S_{AB})$ ($M_{BC} = b_1 c_2 + b_2 c_1$, $M_{CA} = c_1 a_2 + c_2 a_1$, $S_{AB} = a_1 b_2 - a_2 b_1$, $M_{AB} = a_1 b_2 + a_2 b_1$) образуют ортогональный $3\times 3$-репер $\mathcal{F}_3$ с определителем $\det\mathcal{F}_3 = M_{BC}^2 + M_{CA}^2 + S_{AB}^2 \equiv (a_1^2+b_1^2+c_1^2)(a_2^2+b_2^2+c_2^2) > 0$ и плоским законом скольжения шестерён $C^2 + S_{AB}^2 = (A-B)^2 + M_{AB}^2 \equiv (a_1^2+b_1^2)(a_2^2+b_2^2)$ (где $S_{AB}=0$ при $\gcd(A,B)=1$ возможно лишь в квадратичном вырождении Пелля $(m,n)=(2,2)$; на $3+5^3=2^7=128$ имеем $\|\mathbf{r}\|_2^2 = 1^2+5^2+4^2 = 42 = S_2(3)$, $S_{AB}=10$, $M_{AB}=40=k_{\mathrm{IV}}$ и $M_{CA}=44=C_{\mathrm{III}}$). На кубическом этаже $k=3$ ($S_m = \widetilde{A}X^m + \widetilde{B}Y^m - \widetilde{C}Z^m$, $S_3 = 0$) $3\times 3$-матрица моментов Ганкеля $\mathcal{H}_3 = \begin{pmatrix} S_0 & S_1 & S_2 \\ S_1 & S_2 & 0 \\ S_2 & 0 & S_4 \end{pmatrix}$ удовлетворяет $-\det\mathcal{H}_3 = S_2^3 - S_4(S_0 S_2 - S_1^2) \equiv \widetilde{A}\widetilde{B}\widetilde{C}(X-Y)^2(Y-Z)^2(Z-X)^2 > 0$ (с $S_1 = S_3 = 0$ и $-\det\mathcal{H}_3 = 6\times 12^2 = 864$ на $3+5^3=2^7=128$) и трём проекторам Лагранжа для матрицы Вандермонда межшестерённых зазоров $\widetilde{A}X(X-Y)(X-Z) \equiv S_1 YZ - S_2(Y+Z)$, $\widetilde{B}Y(Y-X)(Y-Z) \equiv S_1 ZX - S_2(Z+X)$ и $\widetilde{C}Z(Z-X)(Z-Y) \equiv S_2(X+Y) - S_1 XY$ ($\max(|S_1|,|S_2|)\ge 1$ для попарно различных валов $X,Y,Z$). Наконец, взаимная простота $\gcd(A,B,C)=1$ однозначно определяет сопряжённую тройку Безу $u+v=w$ ($0\le u < A,\ 0 < v \le B,\ 0 < w < C$), образующую матрицу $\mathcal{B}_{2\times 3} = \begin{pmatrix} A & B & C \\ u & v & w \end{pmatrix}$ со всеми тремя $2\times 2$-минорами, равными $+1$ ($Av-Bu = Aw-Cu = Cv-Bw = +1$; давая $(u,v,w) = (2,11,13)$ на $5+27=32$ и $(1,42,43)$ на $3+125=128$ с $v=42=\|\mathbf{r}\|_2^2$), а родитель Безу валов $(w_3,v_3)$ пары $(Z_3,Y_3)$ ($Z_3 v_3 - Y_3 w_3 = +1$, $A' = \widetilde{C}_3 w_3^3 - \widetilde{B}_3 v_3^3$) образует матрицу кубов $\mathcal{K}_{\mathrm{B\acute{e}zout}} = \begin{pmatrix} w_3^3 & -Z_3^3 \\ v_3^3 & -Y_3^3 \end{pmatrix}$ с определителем оболочки Гаусса $\det\mathcal{K}_{\mathrm{B\acute{e}zout}} = (Y_3 w_3+1)^3 - (Y_3 w_3)^3 = \Phi_3(Z_3 v_3, Y_3 w_3) > 0$, восстанавливающую радикал-ограниченные веса через $\mathcal{K}_{\mathrm{B\acute{e}zout}}(A,A')^T = \Phi_3(Z_3 v_3, Y_3 w_3)(\widetilde{B}_3,\widetilde{C}_3)^T$ ($\det\mathcal{K}_{\mathrm{B\acute{e}zout}} = 4^3-3^3 = 37$ на Замке II и инвариант столкновения первого уровня $I_1 = (C+2B)-A Y_3 w_3 = 333 = 9\times 37$ на Замке IV).

<a id="thm:main-30"></a>
!!! note "Теорема 10 (Единый трёххвальный мост планетарного дифференциала для уравнения Пиллаи)"

    Всякое уравнение Пиллаи ([symb:auto:ma71297dd]{acronym-label="symb:auto:ma71297dd" acronym-form="singular+short"}), тернарное соотношение ([symb:auto:mdeae6eec]{acronym-label="symb:auto:mdeae6eec" acronym-form="singular+short"}) и многовинтовой каскад [symb:auto:ma4373b73]{acronym-label="symb:auto:ma4373b73" acronym-form="singular+short"} в центрированной координате [symb:auto:m3bba9452]{acronym-label="symb:auto:m3bba9452" acronym-form="singular+short"} ([symb:auto:md7ce0676]{acronym-label="symb:auto:md7ce0676" acronym-form="singular+short"}) являются частными включениями единого трёххвального планетарного дифференциала [symb:auto:mbacc2d06]{acronym-label="symb:auto:mbacc2d06" acronym-form="singular+short"} на ротаторе [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"}:

    1.  **Общий трёххвальный закон ротатора на [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} и вилка захвата ячейки грубого этажа:** для [symb:auto:mbacc2d06]{acronym-label="symb:auto:mbacc2d06" acronym-form="singular+short"} и пары Безу [symb:auto:mc703bf95]{acronym-label="symb:auto:mc703bf95" acronym-form="singular+short"} ([symb:auto:mb7bbac4e]{acronym-label="symb:auto:mb7bbac4e" acronym-form="singular+short"}) при любом четверть-периоде [symb:auto:md8e5b946]{acronym-label="symb:auto:md8e5b946" acronym-form="singular+short"} и фазе [symb:auto:m2ccbd25c]{acronym-label="symb:auto:m2ccbd25c" acronym-form="singular+short"} ([symb:auto:m0b300a1f]{acronym-label="symb:auto:m0b300a1f" acronym-form="singular+short"}, [symb:auto:m120c042d]{acronym-label="symb:auto:m120c042d" acronym-form="singular+short"}, [symb:auto:mcbf5e65f]{acronym-label="symb:auto:mcbf5e65f" acronym-form="singular+short"}, [symb:auto:m5c06da8c]{acronym-label="symb:auto:m5c06da8c" acronym-form="singular+short"}) выполнены [symb:auto:m16d8ca32]{acronym-label="symb:auto:m16d8ca32" acronym-form="singular+short"}, [symb:auto:me3de60ed]{acronym-label="symb:auto:me3de60ed" acronym-form="singular+short"} и [symb:auto:m8c27158f]{acronym-label="symb:auto:m8c27158f" acronym-form="singular+short"}. На собственном масштабе [symb:auto:m4ca74ca7]{acronym-label="symb:auto:m4ca74ca7" acronym-form="singular+short"} при [symb:auto:mcfd47e5a]{acronym-label="symb:auto:mcfd47e5a" acronym-form="singular+short"} невязка [symb:auto:mb6a24566]{acronym-label="symb:auto:mb6a24566" acronym-form="singular+short"} и [symb:auto:m6e0a82d4]{acronym-label="symb:auto:m6e0a82d4" acronym-form="singular+short"}; на любом внешнем масштабе [symb:auto:m1fb06a99]{acronym-label="symb:auto:m1fb06a99" acronym-form="singular+short"} при захвате ячейки [symb:auto:m0f0c357a]{acronym-label="symb:auto:m0f0c357a" acronym-form="singular+short"} произведения [symb:auto:mf7c287d6]{acronym-label="symb:auto:mf7c287d6" acronym-form="singular+short"} и [symb:auto:m96dbe74f]{acronym-label="symb:auto:m96dbe74f" acronym-form="singular+short"} зажаты в двустороннюю целочисленную вилку [symb:auto:me7540aeb]{acronym-label="symb:auto:me7540aeb" acronym-form="singular+short"} и [symb:auto:m46aeb383]{acronym-label="symb:auto:m46aeb383" acronym-form="singular+short"}.

    2.  **Ветвь [symb:auto:m034c8b39]{acronym-label="symb:auto:m034c8b39" acronym-form="singular+short"} (двусторонняя круговая вилка на радикал-скелете [symb:auto:m3d95fd1c]{acronym-label="symb:auto:m3d95fd1c" acronym-form="singular+short"}):** на фундаментальном домене круга [symb:auto:mba55597b]{acronym-label="symb:auto:mba55597b" acronym-form="singular+short"} ([symb:auto:m5d0ea449]{acronym-label="symb:auto:m5d0ea449" acronym-form="singular+short"}) тождество [symb:auto:m78dd5c05]{acronym-label="symb:auto:m78dd5c05" acronym-form="singular+short"} зажимает [symb:auto:m05b7366c]{acronym-label="symb:auto:m05b7366c" acronym-form="singular+short"} в двустороннюю целочисленную вилку

        $$
        R_{\mathrm{full}}\,\beta \;-\; (\widetilde{B}^2\widetilde{C})(Y^2 Z)(\widetilde{A}X - 1) \;\le\; (\widetilde{B}Y)\,C \;\le\; R_{\mathrm{full}}\,\beta
        $$

        (со строгой верхней границей [symb:auto:mdc874647]{acronym-label="symb:auto:mdc874647" acronym-form="singular+short"} при [symb:auto:me58a4f55]{acronym-label="symb:auto:me58a4f55" acronym-form="singular+short"}).

    3.  **Ветвь Пиллаи ([symb:auto:m8105b3fa]{acronym-label="symb:auto:m8105b3fa" acronym-form="singular+short"}, [symb:auto:m4ac18b11]{acronym-label="symb:auto:m4ac18b11" acronym-form="singular+short"}): необращение в нуль невязки Паде [symb:auto:m883179e7]{acronym-label="symb:auto:m883179e7" acronym-form="singular+short"} и конструктивная нижняя оценка зазора:** для [symb:auto:m98641b8d]{acronym-label="symb:auto:m98641b8d" acronym-form="singular+short"}, [symb:auto:me0da52a5]{acronym-label="symb:auto:me0da52a5" acronym-form="singular+short"}, [symb:auto:m49468a05]{acronym-label="symb:auto:m49468a05" acronym-form="singular+short"} и [symb:auto:md72b1583]{acronym-label="symb:auto:md72b1583" acronym-form="singular+short"} при [symb:auto:m0dc43380]{acronym-label="symb:auto:m0dc43380" acronym-form="singular+short"}, [symb:auto:m11243319]{acronym-label="symb:auto:m11243319" acronym-form="singular+short"}, [symb:auto:m5fc5bb33]{acronym-label="symb:auto:m5fc5bb33" acronym-form="singular+short"} и [symb:auto:mf401913f]{acronym-label="symb:auto:mf401913f" acronym-form="singular+short"} выполнены [symb:auto:m6c02150f]{acronym-label="symb:auto:m6c02150f" acronym-form="singular+short"}, [symb:auto:m2fd66b4b]{acronym-label="symb:auto:m2fd66b4b" acronym-form="singular+short"} ([symb:auto:mc25790dd]{acronym-label="symb:auto:mc25790dd" acronym-form="singular+short"}) и

        $$
        (U b^3 - V a^3)\,\widehat{Q}_1^3 \;-\; a^3 C^3(U + V) \;=\; U\,(-I_1)\,\Phi_3(a\widehat{P}_1, b\widehat{Q}_1) \;\ge\; 3\,U.
        $$

    4.  **Ветвь каскада [symb:auto:ma4373b73]{acronym-label="symb:auto:ma4373b73" acronym-form="singular+short"} в центрированной координате [symb:auto:m3bba9452]{acronym-label="symb:auto:m3bba9452" acronym-form="singular+short"} и нижняя граница циклов:** для любого слова шестерён [symb:Ggrav]{acronym-label="symb:Ggrav" acronym-form="singular+short"} с [symb:auto:m05249740]{acronym-label="symb:auto:m05249740" acronym-form="singular+short"} центрированная нечётная координата удовлетворяет балансу [symb:auto:md7ce0676]{acronym-label="symb:auto:md7ce0676" acronym-form="singular+short"}, а на любом цикле [symb:auto:mecf2c9d3]{acronym-label="symb:auto:mecf2c9d3" acronym-form="singular+short"} при [symb:auto:m8d66eaa9]{acronym-label="symb:auto:m8d66eaa9" acronym-form="singular+short"} выполнены [symb:auto:m84bcfeef]{acronym-label="symb:auto:m84bcfeef" acronym-form="singular+short"}, [symb:auto:mb8e532c0]{acronym-label="symb:auto:mb8e532c0" acronym-form="singular+short"} и [symb:auto:mb10e837c]{acronym-label="symb:auto:mb10e837c" acronym-form="singular+short"}. Кроме того, для всех бинарных слов шестерён [symb:auto:m74c4fa47]{acronym-label="symb:auto:m74c4fa47" acronym-form="singular+short"}, порождённых [symb:auto:mb3d04dd0]{acronym-label="symb:auto:mb3d04dd0" acronym-form="singular+short"} и [symb:auto:mab97b8d5]{acronym-label="symb:auto:mab97b8d5" acronym-form="singular+short"}, и всех списков макро-ступеней нечётных ядер [symb:auto:m64b6947e]{acronym-label="symb:auto:m64b6947e" acronym-form="singular+short"} остаток [symb:auto:mb34a724f]{acronym-label="symb:auto:mb34a724f" acronym-form="singular+short"} зажат в вилке [symb:auto:m1b1adcb2]{acronym-label="symb:auto:m1b1adcb2" acronym-form="singular+short"} независимо от перестановки шестерён, а [symb:auto:m0ef459bb]{acronym-label="symb:auto:m0ef459bb" acronym-form="singular+short"} запирает любой цикл ядер в щели [symb:auto:ma108aabf]{acronym-label="symb:auto:ma108aabf" acronym-form="singular+short"}; на всех этажах Паде [symb:auto:madd21e70]{acronym-label="symb:auto:madd21e70" acronym-form="singular+short"} (и ) выполнены [symb:auto:mc068226c]{acronym-label="symb:auto:mc068226c" acronym-form="singular+short"}, [symb:auto:mce03cd3e]{acronym-label="symb:auto:mce03cd3e" acronym-form="singular+short"}, [symb:auto:m96bd074b]{acronym-label="symb:auto:m96bd074b" acronym-form="singular+short"} при [symb:auto:m7b0786b7]{acronym-label="symb:auto:m7b0786b7" acronym-form="singular+short"}, а все три минора квадратов валов [symb:auto:ma55e5588]{acronym-label="symb:auto:ma55e5588" acronym-form="singular+short"} совместно запирают [symb:auto:m71e32088]{acronym-label="symb:auto:m71e32088" acronym-form="singular+short"} в главной ячейке [symb:auto:mc5bc60ab]{acronym-label="symb:auto:mc5bc60ab" acronym-form="singular+short"}. Наконец, однородные проективные координаты задают точную арифметику в полях [symb:Qi]{acronym-label="symb:Qi" acronym-form="singular+short"} и [symb:Qsqrt2]{acronym-label="symb:Qsqrt2" acronym-form="singular+short"}, а состояния [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-алмаза вкладываются в [symb:auto:md2d798a2]{acronym-label="symb:auto:md2d798a2" acronym-form="singular+short"} без делителей нуля ([symb:auto:mb3d5b282]{acronym-label="symb:auto:mb3d5b282" acronym-form="singular+short"}, `thm34`), где общий оператор производной [symb:auto:m780c6a41]{acronym-label="symb:auto:m780c6a41" acronym-form="singular+short"} удовлетворяет закону вронскиана производной частного [symb:auto:me807bd0e]{acronym-label="symb:auto:me807bd0e" acronym-form="singular+short"} и закону вариационной производной Эйлера–Лагранжа [symb:auto:me42c55c5]{acronym-label="symb:auto:me42c55c5" acronym-form="singular+short"} (`thm35`), объединяя принципы экстремума для всех трёх задач: строгая выпуклость [symb:auto:m22397b9a]{acronym-label="symb:auto:m22397b9a" acronym-form="singular+short"} выбирает оптимальный шаг этажа Паде [symb:auto:md1aa1af5]{acronym-label="symb:auto:md1aa1af5" acronym-form="singular+short"}, инвариантность Нётер [symb:auto:m6283943c]{acronym-label="symb:auto:m6283943c" acronym-form="singular+short"} при [symb:auto:m0c28e109]{acronym-label="symb:auto:m0c28e109" acronym-form="singular+short"} выбирает главную ячейку [symb:auto:m8c39d700]{acronym-label="symb:auto:m8c39d700" acronym-form="singular+short"} в [symb:auto:m034c8b39]{acronym-label="symb:auto:m034c8b39" acronym-form="singular+short"}, а строгая положительность вариационной производной по транспозиции шестерён [symb:auto:m96b8939b]{acronym-label="symb:auto:m96b8939b" acronym-form="singular+short"} вытесняет экстремумы остатка Коллатца [symb:auto:m4770ed5e]{acronym-label="symb:auto:m4770ed5e" acronym-form="singular+short"} и [symb:auto:mf84cff7f]{acronym-label="symb:auto:mf84cff7f" acronym-form="singular+short"} на граничные вершины ([symb:auto:m70dd0f7d]{acronym-label="symb:auto:m70dd0f7d" acronym-form="singular+short"}, `thm33`).

## Формальная верификация в Lean 4 {#sec:lean4}

Полный самодостаточный код формализации объёмом [symb:auto:m7724bcb0]{acronym-label="symb:auto:m7724bcb0" acronym-form="singular+short"} строк (без внешних зависимостей, использующий только стандартное ядро Lean 4) содержится в модуле в отдельном открытом репозитории <https://github.com/AI-Guiders/scientific-papers> (под лицензией строгого взаимного Copyleft `CC-BY-SA-4.0 / GPL-3.0-or-later`) и проверяется командой `lake build`. Наряду с восемью операторными теоремами ( -- ) модуль включает восемь универсально [symb:auto:m983e5873]{acronym-label="symb:auto:m983e5873" acronym-form="singular+short"}-квантифицированных алгебраических и диофантовых теорем для произвольных целых чисел [symb:auto:ma7a0939e]{acronym-label="symb:auto:ma7a0939e" acronym-form="singular+short"} ( --, которая связывает прямым следованием [symb:auto:mc13147a1]{acronym-label="symb:auto:mc13147a1" acronym-form="singular+short"} кубическое уравнение дифференциала [symb:auto:me440cdda]{acronym-label="symb:auto:me440cdda" acronym-form="singular+short"}, соотношение взаимной простоты валов [symb:auto:mc7c21036]{acronym-label="symb:auto:mc7c21036" acronym-form="singular+short"} и теорема Мейсона--Стотерса и Безу [symb:auto:m9e8335f6]{acronym-label="symb:auto:m9e8335f6" acronym-form="singular+short"} в сквозную цепочку из пяти звеньев: [symb:auto:m77a45e2d]{acronym-label="symb:auto:m77a45e2d" acronym-form="singular+short"}, [symb:auto:ma9c92624]{acronym-label="symb:auto:ma9c92624" acronym-form="singular+short"}, [symb:auto:ma4247190]{acronym-label="symb:auto:ma4247190" acronym-form="singular+short"}, двустороннее схождение Крамера [symb:auto:m3cc98dd0]{acronym-label="symb:auto:m3cc98dd0" acronym-form="singular+short"}, [symb:auto:m8c609634]{acronym-label="symb:auto:m8c609634" acronym-form="singular+short"} и двусторонние диофантовы оценки [symb:auto:mba9bdb4c]{acronym-label="symb:auto:mba9bdb4c" acronym-form="singular+short"} и [symb:auto:mae3db0c5]{acronym-label="symb:auto:mae3db0c5" acronym-form="singular+short"}, а также о межэтажном сцеплении соседних этажей [symb:auto:m29293f3a]{acronym-label="symb:auto:m29293f3a" acronym-form="singular+short"} в кривую 6-й степени рода [symb:auto:m92febba3]{acronym-label="symb:auto:m92febba3" acronym-form="singular+short"} и о стереографическом погружении любой тройки [symb:auto:m7b4ed6f1]{acronym-label="symb:auto:m7b4ed6f1" acronym-form="singular+short"} в Квадрант I ротатора [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} с точным инвариантом четверти кольца [symb:auto:m14bd6594]{acronym-label="symb:auto:m14bd6594" acronym-form="singular+short"}). Аудит аксиом (`#print axioms`) для всех шестнадцати теорем подтверждает зависимость исключительно от стандартных конструктивных основ ядра (`0 sorryAx`, `0 Classical.choice`).

## Благодарности и декларация об инструментах верификации {.unnumbered}

Автор выражает признательность формальному партнёру верификации *Луч* (*Luch*) за соучастие в построении операторных доказательств. При подготовке рукописи языковая модель использовалась для вёрстки LaTeX и трансляции доказательств в синтаксис тактик Lean 4; все математические определения, формулировки теорем и доказательства верифицированы формальным ядром Lean 4 и находятся под полной ответственностью автора.

### Литература / References

1.  А. И. Мальцев, *Алгебраические системы*, М.: Наука, 1970 (англ. пер.: A. I. Mal'cev, *Algebraic Systems*, Springer-Verlag, 1973).
2.  E. F. Krause, *Taxicab Geometry: An Adventure in Non-Euclidean Geometry*, Dover Publications, New York, 1986.
3.  K. P. Thompson, "The nature of length, area, and volume in taxicab geometry," *arXiv preprint* `arXiv:1101.2922` \[math.MG\], 2011.
4.  K. P. Thompson, "Taxicab calculus: Trig derivatives," *arXiv preprint* `arXiv:1205.3814v2` \[math.MG\], 2012.
5.  A. H. Stroud, *Approximate Calculation of Multiple Integrals*, Prentice-Hall, Englewood Cliffs, NJ, 1971.
6.  L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *Automated Deduction -- CADE 28*, Lecture Notes in Computer Science, vol. 12699, Springer, 2021, pp. 625--635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Формальная верификация в Lean 4 и аналитическая разработка выполнены при участии ИИ-партнёра *Луч* (*Luch*, AI-Guiders).
