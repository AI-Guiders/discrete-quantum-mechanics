# **Функциональная полнота Поста, полиномиальная редукция 3-SAT, конструктивные когомологии де Рама и барьеры сложности конечных автоматов на [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} в Lean 4**

!!! abstract "Аннотация / Abstract"

    Во второй статье серии устанавливаются булево-логические, теоретико-сложностные, когомологические и теоретико-мерные основания проективного исчисления на фазовом кольце [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} ([symb:auto:m5f8f5706]{acronym-label="symb:auto:m5f8f5706" acronym-form="singular+short"}, [symb:auto:m6b631a91]{acronym-label="symb:auto:m6b631a91" acronym-form="singular+short"}) и 12-вершинном комплексе кубооктаэдра [symb:O2_3]{acronym-label="symb:O2_3" acronym-form="singular+short"}. Доказано, что на антиподальной подгруппе полюсов [symb:auto:m2848d786]{acronym-label="symb:auto:m2848d786" acronym-form="singular+short"} сложение фаз до оператора проекции (Канал 1, линейный класс Поста [symb:L]{acronym-label="symb:L" acronym-form="singular+short"}: [symb:auto:mdb843f12]{acronym-label="symb:auto:mdb843f12" acronym-form="singular+short"}) и сложение проекций дискретной экспоненты Эйлера с целочисленным делением на 512 (Канал 2, нелинейный пороговый класс: [symb:auto:mf90b42fe]{acronym-label="symb:auto:mf90b42fe" acronym-form="singular+short"}) образуют функционально полную систему по критерию Поста, сводя выполнимость формулы 3-SAT из [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"} дизъюнктов к условию [symb:auto:m3276a32b]{acronym-label="symb:auto:m3276a32b" acronym-form="singular+short"}. Установлены закон склейки остатка [symb:auto:m0be1f643]{acronym-label="symb:auto:m0be1f643" acronym-form="singular+short"} в прямой проверке, тождественное зануление линейного градиента Канала 2 на замкнутых 4-дизъюнктных циклах чётности Канала 1 ([symb:auto:mee1b36e7]{acronym-label="symb:auto:mee1b36e7" acronym-form="singular+short"}) и ветвление прообразов [symb:auto:m026f1653]{acronym-label="symb:auto:m026f1653" acronym-form="singular+short"} вдоль лучей обратного конуса объёма [symb:auto:md4696cc6]{acronym-label="symb:auto:md4696cc6" acronym-form="singular+short"}.

    Показано, почему реальная криптографическая стойкость определяется не абстрактной внешней машиной Тьюринга с бесконечной лентой вне системы, а конечными автоматами-наблюдателями, погружёнными *внутрь* самого графа состояний:

    1.  любой внутренний решатель ограничен четырьмя формальными барьерами (ёмкостью регистра самовключения Дирихле, законом квадрата слепоты проекции [symb:auto:m8cd59e26]{acronym-label="symb:auto:m8cd59e26" acronym-form="singular+short"} при переходе от внутреннего [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носителя к внешнему [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-наблюдаемому, задержкой пересечения причинного конуса и обратным возмущением кограницы);

    2.  поскольку внешнее [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-измерение извлекает лишь 1-битный знак из 72-битной четырёхканальной ячейки Верле на [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}, оставляя 71 бит внутренней фазы алгебраически ненаблюдаемым без разрушения квантованной кограницы плакетки [symb:auto:mabf58490]{acronym-label="symb:auto:mabf58490" acronym-form="singular+short"}, фазовая передача на [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носителе реализует встроенный информационно-теоретический блокнот Вернама Шеннона ([symb:auto:m87f20051]{acronym-label="symb:auto:m87f20051" acronym-form="singular+short"}), стойкость которого не зависит от гипотезы [symb:auto:m6f5fb9a7]{acronym-label="symb:auto:m6f5fb9a7" acronym-form="singular+short"}.

    Наконец, доказаны конструктивные тождества когомологий де Рама и Стокса и Гаусса–Остроградского и Черна ([symb:auto:ma59c7bfb]{acronym-label="symb:auto:ma59c7bfb" acronym-form="singular+short"}, [symb:auto:m02f9d3c3]{acronym-label="symb:auto:m02f9d3c3" acronym-form="singular+short"}), обращение нильпотентных матриц без деления ([symb:auto:m77e738f6]{acronym-label="symb:auto:m77e738f6" acronym-form="singular+short"}) и конечно-аддитивная мера без парадокса Банаха–Тарского в ядре **Lean 4** (`thm4`, `thm5`, `0 sorryAx`, `0 Classical.choice`).

    **Ключевые слова:** функциональная полнота Поста, редукция 3-SAT, барьеры внутреннего наблюдателя, шифр Вернама Шеннона, дискретные когомологии де Рама, нильпотентные струи, конструктивная мера, Lean 4.

## Функционально полный булев базис Поста, представление 3-SAT на треугольных гранях [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} и асимметрия проверки и обращения {#sec:boolean-3sat}

На полюсах [symb:auto:m2848d786]{acronym-label="symb:auto:m2848d786" acronym-form="singular+short"} ([symb:auto:m681295fc]{acronym-label="symb:auto:m681295fc" acronym-form="singular+short"}, [symb:auto:m1e620f55]{acronym-label="symb:auto:m1e620f55" acronym-form="singular+short"}) Канал 1 задаёт [symb:auto:m482192ec]{acronym-label="symb:auto:m482192ec" acronym-form="singular+short"} и чётность [symb:auto:mc74408ad]{acronym-label="symb:auto:mc74408ad" acronym-form="singular+short"} по закону [symb:auto:m056002cd]{acronym-label="symb:auto:m056002cd" acronym-form="singular+short"}, а Канал 2 через дефект [symb:auto:m10499348]{acronym-label="symb:auto:m10499348" acronym-form="singular+short"} задаёт [symb:auto:mf3593cd8]{acronym-label="symb:auto:mf3593cd8" acronym-form="singular+short"} и [symb:auto:m264ff5d6]{acronym-label="symb:auto:m264ff5d6" acronym-form="singular+short"}.

<a id="thm:main-4"></a>
!!! note "Теорема 1 (Функциональная полнота Поста, представление 3-SAT и склейка остатка [symb:auto:m0be1f643]{acronym-label='symb:auto:m0be1f643' acronym-form='singular+short'})"

    Для всех [symb:auto:m66ea2f7d]{acronym-label="symb:auto:m66ea2f7d" acronym-form="singular+short"} и всех [symb:auto:m0a4f748d]{acronym-label="symb:auto:m0a4f748d" acronym-form="singular+short"} дефект [symb:auto:m3ea47540]{acronym-label="symb:auto:m3ea47540" acronym-form="singular+short"} тождественно раскладывается в виде:

    $$
    \Delta_{\mathrm{3SAT}}(d;p_1,p_2,p_3) \;=\; N_{\mathrm{ring}}(d)\,q_{\mathrm{OR}}(d;p_1,p_2,p_3) \;+\; r_{\mathrm{drop}}(d;p_1,p_2,p_3).
    $$

    При [symb:auto:m6e65bd21]{acronym-label="symb:auto:m6e65bd21" acronym-form="singular+short"} на полюсах [symb:auto:mdb1bf621]{acronym-label="symb:auto:mdb1bf621" acronym-form="singular+short"}:

    1.  частное [symb:auto:mf5efaff6]{acronym-label="symb:auto:mf5efaff6" acronym-form="singular+short"} равно 1 исключительно на [symb:auto:me8eeeacb]{acronym-label="symb:auto:me8eeeacb" acronym-form="singular+short"}, а частное [symb:auto:mbed62aa6]{acronym-label="symb:auto:mbed62aa6" acronym-form="singular+short"} равно 0 на всех 7 выполняющих октантах дизъюнкта [symb:auto:mc8de52c7]{acronym-label="symb:auto:mc8de52c7" acronym-form="singular+short"} и равно 1 исключительно на [symb:auto:mea7d3f52]{acronym-label="symb:auto:mea7d3f52" acronym-form="singular+short"}, так что выполнимость формулы 3-SAT из [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"} дизъюнктов эквивалентна [symb:auto:m3276a32b]{acronym-label="symb:auto:m3276a32b" acronym-form="singular+short"};

    2.  прямое вычисление [symb:auto:mbed62aa6]{acronym-label="symb:auto:mbed62aa6" acronym-form="singular+short"} отбрасывает остаток [symb:auto:mec3db1ae]{acronym-label="symb:auto:mec3db1ae" acronym-form="singular+short"} и склеивает [symb:auto:m4e642eb1]{acronym-label="symb:auto:m4e642eb1" acronym-form="singular+short"} выполняющих октантов в один выход [symb:auto:m64976fbb]{acronym-label="symb:auto:m64976fbb" acronym-form="singular+short"} (ветвление прообраза [symb:auto:me2c92a6d]{acronym-label="symb:auto:me2c92a6d" acronym-form="singular+short"} на каждой грани).

<a id="thm:main-4b"></a>
!!! note "Теорема 2 (Некоммутативность каналов)"

    Для всех [symb:auto:mc8b2f020]{acronym-label="symb:auto:mc8b2f020" acronym-form="singular+short"}:

    1.  для четвёрки дизъюнктов 3-SAT, кодирующей линейное уравнение чётности Канала 1 ([symb:auto:m7271e8c8]{acronym-label="symb:auto:m7271e8c8" acronym-form="singular+short"}), сумма линейных проекций [symb:C3]{acronym-label="symb:C3" acronym-form="singular+short"} тождественно равна нулю ([symb:auto:mee1b36e7]{acronym-label="symb:auto:mee1b36e7" acronym-form="singular+short"}), а операторы [symb:C3]{acronym-label="symb:C3" acronym-form="singular+short"} и [symb:auto:mf5efaff6]{acronym-label="symb:auto:mf5efaff6" acronym-form="singular+short"} недистрибутивны относительно сложения фаз Канала 1;

    2.  при добавлении [symb:auto:me7ba7a22]{acronym-label="symb:auto:me7ba7a22" acronym-form="singular+short"}-й оболочки кубооктаэдра [symb:auto:m0e1bdaa6]{acronym-label="symb:auto:m0e1bdaa6" acronym-form="singular+short"} к утроенному объёму шара [symb:auto:mbb595cb7]{acronym-label="symb:auto:mbb595cb7" acronym-form="singular+short"} выполняется тождество

        $$
        (10T^3+15T^2+11T+3) + 3\bigl(10(T+1)^2+2\bigr) \;=\; 10(T+1)^3 + 15(T+1)^2 + 11(T+1) + 3,
        $$

        с ветвлением лучевых прообразов [symb:auto:ma44baf87]{acronym-label="symb:auto:ma44baf87" acronym-form="singular+short"} при [symb:auto:mf64a50a9]{acronym-label="symb:auto:mf64a50a9" acronym-form="singular+short"};

    3.  для антиподальных пар [symb:auto:m20f6c213]{acronym-label="symb:auto:m20f6c213" acronym-form="singular+short"}, [symb:auto:m99ebb450]{acronym-label="symb:auto:m99ebb450" acronym-form="singular+short"}, [symb:auto:m6d140928]{acronym-label="symb:auto:m6d140928" acronym-form="singular+short"} и слепых синдромов [symb:auto:mb0f4448a]{acronym-label="symb:auto:mb0f4448a" acronym-form="singular+short"}, [symb:auto:mc3a900dc]{acronym-label="symb:auto:mc3a900dc" acronym-form="singular+short"}, [symb:auto:m9fc65b9a]{acronym-label="symb:auto:m9fc65b9a" acronym-form="singular+short"} в сети [symb:auto:m32310671]{acronym-label="symb:auto:m32310671" acronym-form="singular+short"} сумма на приёмнике тождественно сокращает все промежуточные ключи: [symb:auto:m4411f8de]{acronym-label="symb:auto:m4411f8de" acronym-form="singular+short"}.

## Внутренние конечные вычислители против внешних машин Тьюринга и встроенный блокнот Вернама Шеннона на [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} {#sec:embedded-adversary-vernam}

В терминологии классической теории моделей А. И. Мальцева (*«Алгебраические системы»* \[Malcev1970\]), где *носителем* (*carrier*) называется основное множество алгебраического сорта, рассматриваемое исчисление образует двусортную алгебраическую систему [symb:auto:m1fa6f097]{acronym-label="symb:auto:m1fa6f097" acronym-form="singular+short"} с **дискретным [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носителем** [symb:auto:m4286624f]{acronym-label="symb:auto:m4286624f" acronym-form="singular+short"} (внутренние модулярные фазовые состояния на решётке кубооктаэдра) и **непрерывным [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-носителем** [symb:Tcal]{acronym-label="symb:Tcal" acronym-form="singular+short"} (внешне наблюдаемые пороговые и евклидовы инварианты).

В классической теории сложности взломщик моделируется абстрактной машиной Тьюринга, расположенной *снаружи* фазового пространства с бесконечной внешней лентой и бесплатным чтением состояния. Из Теорем [Теорема 1](#thm:main-4) и [Теорема 3](#thm:main-5) следуют два структурных результата для любого *реализуемого* вычислителя:

1.  **Любой реализуемый вычислитель является конечным подавтоматом внутри носителя и подчинён четырём формальным барьерам обращения:** конечный подкомплекс из [symb:auto:md2cfda71]{acronym-label="symb:auto:md2cfda71" acronym-form="singular+short"} ячеек внутри причинного конуса ограничен: (I) барьером Дирихле самовключения регистра ([symb:auto:m90346420]{acronym-label="symb:auto:m90346420" acronym-form="singular+short"} при [symb:auto:m91d53f34]{acronym-label="symb:auto:m91d53f34" acronym-form="singular+short"} бит на ячейку); (II) законом квадрата слепоты проекции [symb:auto:mf768a7d8]{acronym-label="symb:auto:mf768a7d8" acronym-form="singular+short"} (грубый замер на [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-слое извлекает лишь 1 бит знака из 72 внутренних бит ячейки [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носителя); (III) задержкой распространения по конусу ([symb:auto:m0a6c4bd1]{acronym-label="symb:auto:m0a6c4bd1" acronym-form="singular+short"}); (IV) обратным возмущением кограницы [symb:auto:mf713a6bc]{acronym-label="symb:auto:mf713a6bc" acronym-form="singular+short"} при записи в регистр.

2.  **Встроенный информационно-теоретический блокнот Вернама на дискретном [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носителе [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"}:** поскольку внешнее наблюдение на [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-слое видит лишь 1-битное пороговое частное, тогда как остальные 71 бит внутренней фазы ячейки (и остаток [symb:auto:m811b51f8]{acronym-label="symb:auto:m811b51f8" acronym-form="singular+short"} на ядрах чётности с [symb:auto:mee1b36e7]{acronym-label="symb:auto:mee1b36e7" acronym-form="singular+short"}) остаются алгебраически ортогональными [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-проекции и топологически защищёнными целочисленным классом Черна [symb:auto:mf713a6bc]{acronym-label="symb:auto:mf713a6bc" acronym-form="singular+short"}, фазовая передача на [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носителе обладает встроенным режимом одноразового блокнота Вернама ([symb:auto:mc953f07c]{acronym-label="symb:auto:mc953f07c" acronym-form="singular+short"}). По теореме Шеннона совершенная секретность блокнота Вернама не может быть нарушена никаким вычислителем --- независимо от разрешения гипотезы [symb:auto:m511993d3]{acronym-label="symb:auto:m511993d3" acronym-form="singular+short"} vs. [symb:auto:m530a957c]{acronym-label="symb:auto:m530a957c" acronym-form="singular+short"} для абстрактных внешних лент Тьюринга.

## Конструктивные когомологии де Рама и Стокса и Гаусса--Остроградского и Черна, линейная алгебра без деления и мера без парадокса Банаха--Тарского {#sec:constructive-foundations}

<a id="thm:main-5"></a>
!!! note "Теорема 3 (Евклидово расщепление связности и конструктивные когомологии де Рама и Стокса и)"

    Для всех [symb:auto:m66ea2f7d]{acronym-label="symb:auto:m66ea2f7d" acronym-form="singular+short"}, всех разностей фаз [symb:auto:m190cab22]{acronym-label="symb:auto:m190cab22" acronym-form="singular+short"}, всех 0-коцепей [symb:auto:mb07519e5]{acronym-label="symb:auto:mb07519e5" acronym-form="singular+short"} и всех 1-коцепей [symb:auto:mad704a14]{acronym-label="symb:auto:mad704a14" acronym-form="singular+short"} на 12 рёбрах куба:

    1.  частное [symb:auto:m4cd5df67]{acronym-label="symb:auto:m4cd5df67" acronym-form="singular+short"} и остаток [symb:auto:maebaf3e8]{acronym-label="symb:auto:maebaf3e8" acronym-form="singular+short"} удовлетворяют [symb:auto:mc01e5bba]{acronym-label="symb:auto:mc01e5bba" acronym-form="singular+short"};

    2.  на любом замкнутом 4-цикле грани [symb:auto:m4a0a1921]{acronym-label="symb:auto:m4a0a1921" acronym-form="singular+short"} кограница [symb:auto:m57e2d7d6]{acronym-label="symb:auto:m57e2d7d6" acronym-form="singular+short"}, а циркуляция связности квантована периодом кольца: [symb:auto:me4e8595d]{acronym-label="symb:auto:me4e8595d" acronym-form="singular+short"} ([symb:auto:mf5ad80c7]{acronym-label="symb:auto:mf5ad80c7" acronym-form="singular+short"});

    3.  сумма потоков [symb:auto:md331aa73]{acronym-label="symb:auto:md331aa73" acronym-form="singular+short"} по всем 6 граням замкнутой поверхности куба тождественно равна нулю ([symb:auto:m02f9d3c3]{acronym-label="symb:auto:m02f9d3c3" acronym-form="singular+short"}).

<a id="thm:main-5b"></a>
!!! note "Теорема 4 (Обращение нильпотентных и [symb:SL2Z]{acronym-label='symb:SL2Z' acronym-form='singular+short'} симплектических операторов без деления)"

    Для всех [symb:auto:m3c28a97d]{acronym-label="symb:auto:m3c28a97d" acronym-form="singular+short"} и всех [symb:auto:mc1cf5d54]{acronym-label="symb:auto:mc1cf5d54" acronym-form="singular+short"}:

    1.  4D нильпотентный оператор [symb:auto:m125f2fb5]{acronym-label="symb:auto:m125f2fb5" acronym-form="singular+short"} ([symb:auto:mcda953b4]{acronym-label="symb:auto:mcda953b4" acronym-form="singular+short"}, [symb:auto:m8b94a9e5]{acronym-label="symb:auto:m8b94a9e5" acronym-form="singular+short"}) точно обращается трёхчленным полиномом Неймана [symb:auto:m194b88fb]{acronym-label="symb:auto:m194b88fb" acronym-form="singular+short"};

    2.  симплектический шаг Верле [symb:auto:m12d7c209]{acronym-label="symb:auto:m12d7c209" acronym-form="singular+short"} ([symb:auto:mbcb1a71d]{acronym-label="symb:auto:mbcb1a71d" acronym-form="singular+short"}) точно обращается формулой [symb:auto:m55382b3b]{acronym-label="symb:auto:m55382b3b" acronym-form="singular+short"}.

<a id="thm:main-5c"></a>
!!! note "Теорема 5 (Вариационная оптимизация на [symb:L1]{acronym-label='symb:L1' acronym-form='singular+short'}-грани)"

    Для всех [symb:auto:m2001bccd]{acronym-label="symb:auto:m2001bccd" acronym-form="singular+short"}:

    1.  сопряжённые проекции [symb:auto:m910621bc]{acronym-label="symb:auto:m910621bc" acronym-form="singular+short"} и [symb:auto:mb66458b4]{acronym-label="symb:auto:mb66458b4" acronym-form="singular+short"} удовлетворяют [symb:auto:me4d33cbc]{acronym-label="symb:auto:me4d33cbc" acronym-form="singular+short"}, а квадратичная форма [symb:auto:m54e471f3]{acronym-label="symb:auto:m54e471f3" acronym-form="singular+short"} достигает максимума [symb:auto:ma7cbea8a]{acronym-label="symb:auto:ma7cbea8a" acronym-form="singular+short"} при [symb:auto:m6b81f6b0]{acronym-label="symb:auto:m6b81f6b0" acronym-form="singular+short"};

    2.  послойное разбиение шара кубооктаэдра [symb:auto:maded9b01]{acronym-label="symb:auto:maded9b01" acronym-form="singular+short"} сохраняет целочисленную меру [symb:auto:m0dac86de]{acronym-label="symb:auto:m0dac86de" acronym-form="singular+short"} без аксиомы выбора (`0 Classical.choice`), а на кольце [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} реактивная мощность равна нулю ([symb:auto:m6a4a3d39]{acronym-label="symb:auto:m6a4a3d39" acronym-form="singular+short"}), однополупериодное выпрямление даёт [symb:auto:m4efc4b70]{acronym-label="symb:auto:m4efc4b70" acronym-form="singular+short"}, двухполупериодный мост Греца даёт [symb:auto:m27ef1b8f]{acronym-label="symb:auto:m27ef1b8f" acronym-form="singular+short"}, и противофазные токи LC-резонанса тождественно компенсируются ([symb:auto:ma871ef28]{acronym-label="symb:auto:ma871ef28" acronym-form="singular+short"}, [symb:auto:m55faa229]{acronym-label="symb:auto:m55faa229" acronym-form="singular+short"}).

## Формальная верификация в Lean 4

Формальное доказательство Теорем [Теорема 1](#thm:main-4) и [Теорема 3](#thm:main-5) (`thm4`, `thm5`) содержится в модуле в репозитории <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

### Литература / References

1.  А. И. Мальцев, *Алгебраические системы*, М.: Наука, 1970 (англ. пер.: A. I. Mal'cev, *Algebraic Systems*, Springer-Verlag, 1973).
2.  E. L. Post, *The Two-Valued Iterative Systems of Mathematical Logic*, Princeton University Press, 1941.
3.  C. E. Shannon, "Communication theory of secrecy systems," *Bell System Technical Journal* **28**(4) (1949), 656--715.
4.  L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Формальная верификация в Lean 4 и аналитическая разработка выполнены при участии ИИ-партнёра *Луч* (*Luch*, AI-Guiders).
