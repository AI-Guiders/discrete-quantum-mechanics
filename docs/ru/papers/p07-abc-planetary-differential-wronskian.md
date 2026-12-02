# **Целочисленная кинематика трёхвальных планетарных дифференциалов [symb:auto:mdeae6eec]{acronym-label="symb:auto:mdeae6eec" acronym-form="singular+short"}: вронскианы Безу и Паде, понижение степени на круге и стереографическое погружение Вейерштрасса в [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} в Lean 4**

!!! abstract "Аннотация / Abstract"

    Всякая взаимно простая аддитивная тройка [symb:auto:mdeae6eec]{acronym-label="symb:auto:mdeae6eec" acronym-form="singular+short"} ([symb:auto:m4f30f2e1]{acronym-label="symb:auto:m4f30f2e1" acronym-form="singular+short"}, с этажным разложением [symb:auto:m03ae97a3]{acronym-label="symb:auto:m03ae97a3" acronym-form="singular+short"} и оценкой весов [symb:auto:m8358a96d]{acronym-label="symb:auto:m8358a96d" acronym-form="singular+short"}) формулируется как трёхвальный планетарный дифференциал с ортогональным [symb:auto:mf18c31fc]{acronym-label="symb:auto:mf18c31fc" acronym-form="singular+short"}-репером [symb:auto:mc6dfbdc7]{acronym-label="symb:auto:mc6dfbdc7" acronym-form="singular+short"} ([symb:auto:m552c4af5]{acronym-label="symb:auto:m552c4af5" acronym-form="singular+short"}), плоским законом скольжения шестерён Брахмагупты [symb:auto:ma6621d30]{acronym-label="symb:auto:ma6621d30" acronym-form="singular+short"}, невырожденной матрицей моментов Ганкеля и определителя Вандермонда [symb:auto:mfd4693fc]{acronym-label="symb:auto:mfd4693fc" acronym-form="singular+short"}, проекторами Лагранжа для матрицы Вандермонда зазоров валов и унимодулярной [symb:auto:ma44bb19c]{acronym-label="symb:auto:ma44bb19c" acronym-form="singular+short"}-матрицей партнёров Безу [symb:auto:m3947a257]{acronym-label="symb:auto:m3947a257" acronym-form="singular+short"} (`thm8`, `thm9`). Далее доказаны пять теорем в кольце [symb:auto:Z]{acronym-label="symb:auto:Z" acronym-form="singular+short"}: обратная аннигиляция кубов Паде и Безу и квадратичный спуск [symb:auto:m982743db]{acronym-label="symb:auto:m982743db" acronym-form="singular+short"} (`thm12`); целочисленный определитель вронскиана в теореме Мейсона–Стотерса и Безу [symb:auto:ma0a3fbfb]{acronym-label="symb:auto:ma0a3fbfb" acronym-form="singular+short"} с определителем четвёртых степеней [symb:auto:ma41459e6]{acronym-label="symb:auto:ma41459e6" acronym-form="singular+short"} (`thm13`); безусловное понижение степени остатком на круге с полным радикал-скелетом валов [symb:auto:m45781596]{acronym-label="symb:auto:m45781596" acronym-form="singular+short"} (`thm14`); межэтажное сцепление [symb:auto:me33a0c9c]{acronym-label="symb:auto:me33a0c9c" acronym-form="singular+short"} на кривой Ферма и Сельмера 6-й степени рода [symb:auto:m92febba3]{acronym-label="symb:auto:m92febba3" acronym-form="singular+short"} (`thm15`); и стереографическое погружение Вейерштрасса в четырёхквадрантный ротатор [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} ([symb:auto:mc7de9ae9]{acronym-label="symb:auto:mc7de9ae9" acronym-form="singular+short"}, включая [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} при [symb:auto:md4cf8bb2]{acronym-label="symb:auto:md4cf8bb2" acronym-form="singular+short"}) с инвариантом четверти кольца [symb:auto:m101b7651]{acronym-label="symb:auto:m101b7651" acronym-form="singular+short"} (`thm16`). Все теоремы верифицированы в (`0 sorryAx`, `0 Classical.choice`).

    **Ключевые слова:** аддитивные диофантовы тройки, [symb:auto:ma9993e36]{acronym-label="symb:auto:ma9993e36" acronym-form="singular+short"}-тройки, определитель вронскиана в теореме Мейсона–Стотерса, аннигиляция Паде и Безу, кривые Ферма и Сельмера, стереографический гомеоморфизм Вейерштрасса, Lean 4.

## Репер планетарного дифференциала [symb:F3frame]{acronym-label="symb:F3frame" acronym-form="singular+short"}, матрица Ганкеля и определителя Вандермонда [symb:H3hankel]{acronym-label="symb:H3hankel" acronym-form="singular+short"} и трёхканальная матрица Паде [symb:auto:mcab9b8de]{acronym-label="symb:auto:mcab9b8de" acronym-form="singular+short"} {#sec:planetary-frame}

Следуя терминологии теории моделей А. И. Мальцева (*«Алгебраические системы»* \[Malcev1970\], где *носителем* / *carrier* называется основное множество алгебраического сорта), мы рассматриваем систему как двусортную алгебраическую структуру [symb:auto:m1fa6f097]{acronym-label="symb:auto:m1fa6f097" acronym-form="singular+short"}, связывающую **дискретный [symb:Mlayer]{acronym-label="symb:Mlayer" acronym-form="singular+short"}-носитель** ([symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} с [symb:L1]{acronym-label="symb:L1" acronym-form="singular+short"}-проекциями [symb:auto:m4835478a]{acronym-label="symb:auto:m4835478a" acronym-form="singular+short"}) и **непрерывный евклидов [symb:Ttemp]{acronym-label="symb:Ttemp" acronym-form="singular+short"}-носитель** ([symb:auto:mf1aae083]{acronym-label="symb:auto:mf1aae083" acronym-form="singular+short"}-окружность [symb:auto:ma693ab21]{acronym-label="symb:auto:ma693ab21" acronym-form="singular+short"} и прямую [symb:auto:R]{acronym-label="symb:auto:R" acronym-form="singular+short"}).

<a id="thm:main-8"></a>
!!! note "Теорема 1 (Окаймлённая [symb:auto:m455948a7]{acronym-label='symb:auto:m455948a7' acronym-form='singular+short'}-матрица [symb:auto:mb936f061]{acronym-label='symb:auto:mb936f061' acronym-form='singular+short'})"

    Для всякой аддитивной тройки $A + B = C$ ($A = a_1 a_2,\ B = b_1 b_2,\ C = c_1 c_2$) матрица $\mathcal{M}_3 = \begin{pmatrix} c_2 & a_2 & b_2 \\ a_1 & c_1 & 0 \\ b_1 & 0 & c_1 \end{pmatrix}$ имеет $\det\mathcal{M}_3 = c_1(C-A-B) = 0$ и союзную матрицу ранга $1$ $(\mathcal{M}_3^{\mathrm{adj}})^2 = (c_1^2+C)\mathcal{M}_3^{\mathrm{adj}}$. Вектор радиусов шестерён $\mathbf{r} = (a_1,b_1,c_1)$ и вектор чисел оборотов $\mathbf{\omega} = (a_2,b_2,-c_2)$ ортогональны ($\mathbf{r}\cdot\mathbf{\omega} = 0$), $\det\mathcal{F}_3 = M_{BC}^2 + M_{CA}^2 + S_{AB}^2 \equiv \|\mathbf{r}\|_2^2\|\mathbf{\omega}\|_2^2$, $C^2 + S_{AB}^2 = (A-B)^2 + M_{AB}^2 \equiv (a_1^2+b_1^2)(a_2^2+b_2^2)$, а на этаже $k=3$ ($S_m = \widetilde{A}X^m + \widetilde{B}Y^m - \widetilde{C}Z^m$, $S_3 = 0$) матрица Ганкеля $\mathcal{H}_3$ имеет $-\det\mathcal{H}_3 \equiv \widetilde{A}\widetilde{B}\widetilde{C}(X-Y)^2(Y-Z)^2(Z-X)^2$ и интерполяционные проекторы для матрицы Вандермонда зазоров валов $\widetilde{A}X(X-Y)(X-Z) \equiv S_1 YZ - S_2(Y+Z)$, $\widetilde{B}Y(Y-X)(Y-Z) \equiv S_1 ZX - S_2(Z+X)$ и $\widetilde{C}Z(Z-X)(Z-Y) \equiv S_2(X+Y) - S_1 XY$.

<a id="thm:main-9"></a>
!!! note "Теорема 2 (Унимодулярная [symb:auto:ma44bb19c]{acronym-label='symb:auto:ma44bb19c' acronym-form='singular+short'}-матрица партнёров Безу [symb:auto:m3947a257]{acronym-label='symb:auto:m3947a257' acronym-form='singular+short'} и трёхканальная матрица Паде [symb:auto:maa1cec65]{acronym-label='symb:auto:maa1cec65' acronym-form='singular+short'})"

    Для любых $A + B = C$ и пары Безу $A v - B u = 1$ ($w = u + v$) все три минора $2\times 2$ матрицы $\mathcal{B}_{2\times 3} = \begin{pmatrix} A & B & C \\ u & v & w \end{pmatrix}$ равны $+1$ ($Av-Bu = Aw-Cu = Bw-Cv = 1$), а трёхканальная кубическая матрица Паде $\mathcal{P}_3(A,B,C)$ имеет ядро $\mathcal{P}_3(A,B,C)(A,B,-C)^T = \mathbf{0}$ и след $\operatorname{Tr}\mathcal{P}_3(A,B,C) = A C(A+C)$.

## Определитель вронскиана в теореме Мейсона--Стотерса, понижение степени на круге, замок рода 10 и погружение в [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} {#sec:universal-theorems}

<a id="thm:reverse-pade-thm12"></a>
!!! note "Теорема 3 (Обратная аннигиляция кубов Паде и Безу)"

    Для [symb:auto:mb006a711]{acronym-label="symb:auto:mb006a711" acronym-form="singular+short"}, [symb:auto:m3a403b16]{acronym-label="symb:auto:m3a403b16" acronym-form="singular+short"} и [symb:auto:m2038bf86]{acronym-label="symb:auto:m2038bf86" acronym-form="singular+short"}:

    <a id="eq:reverse-pade-bezout"></a>

    $$
    Z^3 I_1 \;+\; A\,w^3(2Zv - Yw) \;\equiv\; \widetilde{B}\,I_0^3(Yw + Zv),\qquad
     Y^3 I_1 \;+\; A\,v^3(2Yw - Zv) \;\equiv\; \widetilde{C}\,I_0^3(Yw + Zv), \tag{1}
    $$

    а между двумя родительскими узлами в дереве Штерна–Броко [symb:auto:m4a5dded7]{acronym-label="symb:auto:m4a5dded7" acronym-form="singular+short"} и [symb:auto:m1f5b1064]{acronym-label="symb:auto:m1f5b1064" acronym-form="singular+short"} медианты Фарея [symb:auto:mccb2f595]{acronym-label="symb:auto:mccb2f595" acronym-form="singular+short"} ([symb:auto:m2897c27d]{acronym-label="symb:auto:m2897c27d" acronym-form="singular+short"}) исключение [symb:auto:m6dcd4ce2]{acronym-label="symb:auto:m6dcd4ce2" acronym-form="singular+short"} сокращает [symb:auto:m820db707]{acronym-label="symb:auto:m820db707" acronym-form="singular+short"} тождественно: [symb:auto:mafc0e0e7]{acronym-label="symb:auto:mafc0e0e7" acronym-form="singular+short"}. Инвариант квадратичного спуска [symb:auto:m49e74c11]{acronym-label="symb:auto:m49e74c11" acronym-form="singular+short"} исключает родителя [symb:auto:m4a5dded7]{acronym-label="symb:auto:m4a5dded7" acronym-form="singular+short"} из правой части ([symb:auto:m1bf2c131]{acronym-label="symb:auto:m1bf2c131" acronym-form="singular+short"}, [symb:auto:m840ad88f]{acronym-label="symb:auto:m840ad88f" acronym-form="singular+short"}) и образует с [symb:auto:md572d898]{acronym-label="symb:auto:md572d898" acronym-form="singular+short"} не зависящую от [symb:auto:m6dcd4ce2]{acronym-label="symb:auto:m6dcd4ce2" acronym-form="singular+short"} систему Вронскиана [symb:auto:md357164a]{acronym-label="symb:auto:md357164a" acronym-form="singular+short"} определителя [symb:auto:madcda75b]{acronym-label="symb:auto:madcda75b" acronym-form="singular+short"}.

<a id="thm:countable-pade-tower-thm12b"></a>
!!! note "Теорема 4 (Кубическая аннигиляция по счётной башне аппроксимантов Паде)"

    Для каждого этажа [symb:auto:madd21e70]{acronym-label="symb:auto:madd21e70" acronym-form="singular+short"} счётной башни аппроксимантов Паде [symb:auto:m8fe30376]{acronym-label="symb:auto:m8fe30376" acronym-form="singular+short"}, построенной над [symb:auto:m3f70fce2]{acronym-label="symb:auto:m3f70fce2" acronym-form="singular+short"}, [symb:auto:m056e2089]{acronym-label="symb:auto:m056e2089" acronym-form="singular+short"}, [symb:auto:md2eb73b7]{acronym-label="symb:auto:md2eb73b7" acronym-form="singular+short"} ([symb:auto:mdeae6eec]{acronym-label="symb:auto:mdeae6eec" acronym-form="singular+short"}), и любой пары валов [symb:auto:mfbe78a86]{acronym-label="symb:auto:mfbe78a86" acronym-form="singular+short"} с [symb:auto:mcbff0d55]{acronym-label="symb:auto:mcbff0d55" acronym-form="singular+short"}, [symb:auto:m70d4e9fc]{acronym-label="symb:auto:m70d4e9fc" acronym-form="singular+short"}, [symb:auto:m889f6c75]{acronym-label="symb:auto:m889f6c75" acronym-form="singular+short"} и инвариантом этажа [symb:auto:md555b202]{acronym-label="symb:auto:md555b202" acronym-form="singular+short"}:

    1.  [symb:auto:m17e85522]{acronym-label="symb:auto:m17e85522" acronym-form="singular+short"}, [symb:auto:m5d25fce6]{acronym-label="symb:auto:m5d25fce6" acronym-form="singular+short"}, а на базовом этаже [symb:auto:me58dd0a3]{acronym-label="symb:auto:me58dd0a3" acronym-form="singular+short"} выполнено [symb:auto:m44670b72]{acronym-label="symb:auto:m44670b72" acronym-form="singular+short"};

    2.  При [symb:auto:m010e5ede]{acronym-label="symb:auto:m010e5ede" acronym-form="singular+short"}, [symb:auto:mcaad738d]{acronym-label="symb:auto:mcaad738d" acronym-form="singular+short"} и [symb:auto:m4bdf629c]{acronym-label="symb:auto:m4bdf629c" acronym-form="singular+short"} для всех [symb:auto:m50e42d46]{acronym-label="symb:auto:m50e42d46" acronym-form="singular+short"} множитель [symb:auto:m820db707]{acronym-label="symb:auto:m820db707" acronym-form="singular+short"} тождественно сокращается на каждом этаже [symb:auto:m637f8b93]{acronym-label="symb:auto:m637f8b93" acronym-form="singular+short"}:

        <a id="eq:abc-arbitrary-floor-z3-cancel"></a>

        $$
        \widetilde{C}\,I_{\mathcal{R}}\,\Phi_3(u_Z, v_Y) \;=\; v^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) \;-\; A'\,Y^3 Q_{\mathcal{R}}^3; \tag{2}
        $$

    3.  Между соседними этажами [symb:auto:m637f8b93]{acronym-label="symb:auto:m637f8b93" acronym-form="singular+short"} и [symb:auto:me6e7e53c]{acronym-label="symb:auto:me6e7e53c" acronym-form="singular+short"} выполнено [symb:auto:m72cb7329]{acronym-label="symb:auto:m72cb7329" acronym-form="singular+short"}, откуда при [symb:auto:mc109a8f4]{acronym-label="symb:auto:mc109a8f4" acronym-form="singular+short"} имеем [symb:auto:mb5c3c877]{acronym-label="symb:auto:mb5c3c877" acronym-form="singular+short"}, [symb:auto:m424c0f87]{acronym-label="symb:auto:m424c0f87" acronym-form="singular+short"} и [symb:auto:ma4c86e4f]{acronym-label="symb:auto:ma4c86e4f" acronym-form="singular+short"}.

<a id="thm:mason-stothers-thm13"></a>
!!! note "Теорема 5 (Целочисленный кубический определитель вронскиана в теореме Мейсона–Стотерса и)"

    При [symb:auto:m184a0c8c]{acronym-label="symb:auto:m184a0c8c" acronym-form="singular+short"} и [symb:auto:m26341be4]{acronym-label="symb:auto:m26341be4" acronym-form="singular+short"} подстановка [symb:auto:m5795e752]{acronym-label="symb:auto:m5795e752" acronym-form="singular+short"}, [symb:auto:m9dff9669]{acronym-label="symb:auto:m9dff9669" acronym-form="singular+short"}, [symb:auto:mdba680ad]{acronym-label="symb:auto:mdba680ad" acronym-form="singular+short"} даёт [symb:auto:m77a45e2d]{acronym-label="symb:auto:m77a45e2d" acronym-form="singular+short"} ([symb:auto:md3cceefa]{acronym-label="symb:auto:md3cceefa" acronym-form="singular+short"}) с минорами квадратов валов [symb:auto:m994fb40e]{acronym-label="symb:auto:m994fb40e" acronym-form="singular+short"} и точным вронскианом

    <a id="eq:ms-wronskian"></a>

    $$
    W^* \;:=\; A B^* - B A^* \;\equiv\; X^2 Y^2 Z^2,\qquad
     -\det\mathcal{W}_{\mathrm{MS}} \;\equiv\; X^4 + Y^4 + Z^4. \tag{3}
    $$

<a id="thm:circle-remainder-thm14"></a>
!!! note "Теорема 6 (Понижение степени остатком на круге с полным радикал-скелетом валов и)"

    Для полного радикал-скелета с валами [symb:auto:m1eef9a44]{acronym-label="symb:auto:m1eef9a44" acronym-form="singular+short"} выполнено объёмное тождество [symb:auto:m64c553cc]{acronym-label="symb:auto:m64c553cc" acronym-form="singular+short"} и круговое разложение

    <a id="eq:circle-remainder-rfull"></a>

    $$
    (\widetilde{B}Y)\,C \;+\; (\widetilde{B}^2\widetilde{C})(Y^2 Z)\,\alpha \;\equiv\; R_{\mathrm{full}}\,\beta,\qquad
     (\widetilde{A}X)\,\beta \;=\; Z^2 + (\widetilde{B}Y)\,\alpha. \tag{4}
    $$

    Выбор неотрицательного остатка [symb:auto:mc5bc60ab]{acronym-label="symb:auto:mc5bc60ab" acronym-form="singular+short"} на круге длины [symb:auto:mafe44625]{acronym-label="symb:auto:mafe44625" acronym-form="singular+short"} даёт [symb:auto:m6da29bff]{acronym-label="symb:auto:m6da29bff" acronym-form="singular+short"} и [symb:auto:me447e97e]{acronym-label="symb:auto:me447e97e" acronym-form="singular+short"} (откуда [symb:auto:m8ee36477]{acronym-label="symb:auto:m8ee36477" acronym-form="singular+short"} при [symb:auto:m1af5fe34]{acronym-label="symb:auto:m1af5fe34" acronym-form="singular+short"} и [symb:auto:mabc4d910]{acronym-label="symb:auto:mabc4d910" acronym-form="singular+short"} для всех положительных валов и весов). Для [symb:auto:m455948a7]{acronym-label="symb:auto:m455948a7" acronym-form="singular+short"} кубической системы Крамера и Безу [symb:auto:m49027a64]{acronym-label="symb:auto:m49027a64" acronym-form="singular+short"} и [symb:auto:m70981e41]{acronym-label="symb:auto:m70981e41" acronym-form="singular+short"} определитель [symb:auto:m09e1bee5]{acronym-label="symb:auto:m09e1bee5" acronym-form="singular+short"} удовлетворяет [symb:auto:m95a6f871]{acronym-label="symb:auto:m95a6f871" acronym-form="singular+short"}.

<a id="thm:floor-defect-trichotomy-thm14b"></a>
!!! note "Теорема 7 (Трихотомия дефектов нижних этажей Лагранжа для матрицы Вандермонда [symb:auto:m9812a6c4]{acronym-label='symb:auto:m9812a6c4' acronym-form='singular+short'})"

    Для любого радикально-этажного разложения [symb:auto:me4299ebe]{acronym-label="symb:auto:me4299ebe" acronym-form="singular+short"} с замыканием третьего этажа [symb:auto:m75653c17]{acronym-label="symb:auto:m75653c17" acronym-form="singular+short"} и дефектами нижних этажей [symb:auto:me0c47cf3]{acronym-label="symb:auto:me0c47cf3" acronym-form="singular+short"}, [symb:auto:m5389fa9a]{acronym-label="symb:auto:m5389fa9a" acronym-form="singular+short"}:

    1.  **Интерполяционные проекторы для матрицы Вандермонда для полных высот при [symb:auto:mf299498e]{acronym-label="symb:auto:mf299498e" acronym-form="singular+short"}:**

        $$
        C(Z-X)(Z-Y) \;=\; Z^2\bigl(S_2(X+Y) - S_1 XY\bigr), \quad
         A(X-Y)(X-Z) \;=\; X^2\bigl(S_1 YZ - S_2(Y+Z)\bigr), \quad
         B(Y-X)(Y-Z) \;=\; Y^2\bigl(S_1 ZX - S_2(Z+X)\bigr);
        $$

    2.  **Невырожденность нижних этажей и знаковая трихотомия [symb:auto:mae521c0a]{acronym-label="symb:auto:mae521c0a" acronym-form="singular+short"}:** при [symb:auto:mf362b39a]{acronym-label="symb:auto:mf362b39a" acronym-form="singular+short"} выполнено [symb:auto:mc1e82a94]{acronym-label="symb:auto:mc1e82a94" acronym-form="singular+short"}, откуда [symb:auto:ma81fbb94]{acronym-label="symb:auto:ma81fbb94" acronym-form="singular+short"} и [symb:auto:m7b0786b7]{acronym-label="symb:auto:m7b0786b7" acronym-form="singular+short"}: (а) при [symb:auto:m1e98c4cb]{acronym-label="symb:auto:m1e98c4cb" acronym-form="singular+short"} имеем [symb:auto:mf6b020b0]{acronym-label="symb:auto:mf6b020b0" acronym-form="singular+short"} и [symb:auto:m5419fbf6]{acronym-label="symb:auto:m5419fbf6" acronym-form="singular+short"}; (б) при [symb:auto:mff868f2d]{acronym-label="symb:auto:mff868f2d" acronym-form="singular+short"} имеем [symb:auto:m7c9eff66]{acronym-label="symb:auto:m7c9eff66" acronym-form="singular+short"} и [symb:auto:m3e4bd385]{acronym-label="symb:auto:m3e4bd385" acronym-form="singular+short"}; (в) при [symb:auto:m7c9eff66]{acronym-label="symb:auto:m7c9eff66" acronym-form="singular+short"} и [symb:auto:mc4e19390]{acronym-label="symb:auto:mc4e19390" acronym-form="singular+short"} имеем [symb:auto:m1dc7d503]{acronym-label="symb:auto:m1dc7d503" acronym-form="singular+short"} и [symb:auto:m9dec84f5]{acronym-label="symb:auto:m9dec84f5" acronym-form="singular+short"};

    3.  **Трёхствольное замыкание миноров [symb:auto:ma55e5588]{acronym-label="symb:auto:ma55e5588" acronym-form="singular+short"} и совместная двусторонняя вилка в главной ячейке ([symb:auto:mba55597b]{acronym-label="symb:auto:mba55597b" acronym-form="singular+short"}):** когда тройка [symb:auto:m71e32088]{acronym-label="symb:auto:m71e32088" acronym-form="singular+short"} удовлетворяет всем трём минорным законам [symb:auto:mb6d960d3]{acronym-label="symb:auto:mb6d960d3" acronym-form="singular+short"}, [symb:auto:m12ababd9]{acronym-label="symb:auto:m12ababd9" acronym-form="singular+short"}, [symb:auto:m76f6e772]{acronym-label="symb:auto:m76f6e772" acronym-form="singular+short"} и балансу производных [symb:auto:m32f15fc1]{acronym-label="symb:auto:m32f15fc1" acronym-form="singular+short"}, система кругового коллапса объёмов над [symb:auto:m3d95fd1c]{acronym-label="symb:auto:m3d95fd1c" acronym-form="singular+short"} имеет вид [symb:auto:m341a2448]{acronym-label="symb:auto:m341a2448" acronym-form="singular+short"}, [symb:auto:mf3c6e33b]{acronym-label="symb:auto:mf3c6e33b" acronym-form="singular+short"} и [symb:auto:mddd0f112]{acronym-label="symb:auto:mddd0f112" acronym-form="singular+short"}, а в главной фундаментальной ячейке [symb:auto:mba55597b]{acronym-label="symb:auto:mba55597b" acronym-form="singular+short"} ([symb:auto:m2f4c85dd]{acronym-label="symb:auto:m2f4c85dd" acronym-form="singular+short"}) выполнены [symb:auto:m509ec5d9]{acronym-label="symb:auto:m509ec5d9" acronym-form="singular+short"}, [symb:auto:ma0a302f6]{acronym-label="symb:auto:ma0a302f6" acronym-form="singular+short"}, [symb:auto:m29c881cd]{acronym-label="symb:auto:m29c881cd" acronym-form="singular+short"} и

        <a id="eq:bilateral-bezout-height-bracket"></a>

        $$
        \begin{aligned}
         Z^2 &\le (\widetilde{A}X)\beta \le Z^2 + (\widetilde{B}Y)(\widetilde{A}X - 1), &\quad
         R_{\mathrm{full}}\beta - (\widetilde{B}^2\widetilde{C}Y^2 Z)(\widetilde{A}X - 1) &\le (\widetilde{B}Y)C \le R_{\mathrm{full}}\beta, \\
         Y^2 &\le (\widetilde{A}X)\gamma \le Y^2 + (\widetilde{C}Z)(\widetilde{A}X - 1), &\quad
         R_{\mathrm{full}}\gamma - (\widetilde{B}\widetilde{C}^2 Y Z^2)(\widetilde{A}X - 1) &\le (\widetilde{C}Z)B \le R_{\mathrm{full}}\gamma.
         \end{aligned} \tag{5}
        $$

<a id="thm:genus-10-thm15"></a>
!!! note "Теорема 8 (Межэтажное сцепление [symb:auto:m29293f3a]{acronym-label='symb:auto:m29293f3a' acronym-form='singular+short'} на кривой рода 10 и трихотомия эйлеровой характеристики)"

    Эйлерова характеристика плоской кривой степени [symb:auto:m13fbd79c]{acronym-label="symb:auto:m13fbd79c" acronym-form="singular+short"} удовлетворяет тождеству [symb:auto:m505eb9da]{acronym-label="symb:auto:m505eb9da" acronym-form="singular+short"} (обращаясь в нуль при [symb:auto:m1cb38faa]{acronym-label="symb:auto:m1cb38faa" acronym-form="singular+short"} в соответствии с разложением Пуанкаре и Хегора 3-сферы [symb:auto:m65fb723b]{acronym-label="symb:auto:m65fb723b" acronym-form="singular+short"}, где [symb:auto:m43ff312e]{acronym-label="symb:auto:m43ff312e" acronym-form="singular+short"}). Сцепление сферического этажа [symb:auto:me5eb05bb]{acronym-label="symb:auto:me5eb05bb" acronym-form="singular+short"} ([symb:auto:mb59e1de4]{acronym-label="symb:auto:mb59e1de4" acronym-form="singular+short"}, [symb:auto:m61706fc5]{acronym-label="symb:auto:m61706fc5" acronym-form="singular+short"}) и торового этажа [symb:auto:mb650f578]{acronym-label="symb:auto:mb650f578" acronym-form="singular+short"} ([symb:auto:meff0b095]{acronym-label="symb:auto:meff0b095" acronym-form="singular+short"}, [symb:auto:md868ed66]{acronym-label="symb:auto:md868ed66" acronym-form="singular+short"}) в силу [symb:auto:m8c66a0d0]{acronym-label="symb:auto:m8c66a0d0" acronym-form="singular+short"} поднимает [symb:auto:ma26e973d]{acronym-label="symb:auto:ma26e973d" acronym-form="singular+short"} на кривую 6-й степени рода [symb:auto:m37e0c14f]{acronym-label="symb:auto:m37e0c14f" acronym-form="singular+short"} ([symb:auto:me956d3bb]{acronym-label="symb:auto:me956d3bb" acronym-form="singular+short"}):

    <a id="eq:genus-10-curve"></a>

    $$
    A_2^3 B_3^2 C_3^2\,U_6^6 \;+\; B_2^3 A_3^2 C_3^2\,V_6^6 \;=\; C_2^3 A_3^2 B_3^2\,W_6^6. \tag{6}
    $$

<a id="thm:main-12-16"></a>
!!! note "Теорема 9 (Стереографическое погружение Вейерштрасса в четырёхквадрантный ротатор [symb:Z4Q]{acronym-label='symb:Z4Q' acronym-form='singular+short'})"

    Для любой тройки [symb:auto:m7b4ed6f1]{acronym-label="symb:auto:m7b4ed6f1" acronym-form="singular+short"} с партнёром Безу [symb:auto:m12757209]{acronym-label="symb:auto:m12757209" acronym-form="singular+short"} ([symb:auto:mb7bbac4e]{acronym-label="symb:auto:mb7bbac4e" acronym-form="singular+short"}) рациональный подъём [symb:auto:m94e52518]{acronym-label="symb:auto:m94e52518" acronym-form="singular+short"} удовлетворяет [symb:auto:m656d5b10]{acronym-label="symb:auto:m656d5b10" acronym-form="singular+short"}, [symb:auto:m48cf1179]{acronym-label="symb:auto:m48cf1179" acronym-form="singular+short"} и [symb:auto:ma0e0d2c2]{acronym-label="symb:auto:ma0e0d2c2" acronym-form="singular+short"}, а для любого четверть-модуля [symb:auto:md8e5b946]{acronym-label="symb:auto:md8e5b946" acronym-form="singular+short"} на кольце [symb:Z4Q]{acronym-label="symb:Z4Q" acronym-form="singular+short"} (включая [symb:Z512]{acronym-label="symb:Z512" acronym-form="singular+short"} при [symb:auto:mf80a3bc9]{acronym-label="symb:auto:mf80a3bc9" acronym-form="singular+short"}) и любой ячейки ротатора [symb:auto:m2ccbd25c]{acronym-label="symb:auto:m2ccbd25c" acronym-form="singular+short"} ([symb:auto:me1e2f3ca]{acronym-label="symb:auto:me1e2f3ca" acronym-form="singular+short"}) выполняется точный инвариант четверти кольца:

    <a id="eq:quarter-ring-invariant"></a>

    $$
    Q\,A \;=\; C\,\mathcal{C}_{4Q}(\varphi_0) - I_{\mathrm{rot},Q},\qquad
     Q\,B \;=\; C\,\mathcal{S}_{4Q}(\varphi_0) + I_{\mathrm{rot},Q},\qquad
     C\cdot\Delta_{\mathrm{rot},Q} \;-\; w\cdot I_{\mathrm{rot},Q} \;\equiv\; Q. \tag{7}
    $$

## Формальная верификация в Lean 4

Формальное доказательство Теорем [Теорема 1](#thm:main-8)--[Теорема 9](#thm:main-12-16) (`thm8`, `thm9`, `thm12`, `thm13`, `thm14`, `thm15`, `thm16`) содержится в модуле в репозитории <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

### Литература / References

1.  А. И. Мальцев, *Алгебраические системы*, М.: Наука, 1970 (англ. пер.: A. I. Mal'cev, *Algebraic Systems*, Springer-Verlag, 1973).
2.  R. C. Mason, *Diophantine Equations over Function Fields*, Cambridge University Press, 1984.
3.  H. Darmon and A. Granville, "On the equations [symb:auto:mbff925a2]{acronym-label="symb:auto:mbff925a2" acronym-form="singular+short"} and [symb:auto:m83f24723]{acronym-label="symb:auto:m83f24723" acronym-form="singular+short"}," *Bull. London Math. Soc.* **27**(6) (1995), 513--543.
4.  L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Формальная верификация в Lean 4 и аналитическая разработка выполнены при участии ИИ-партнёра *Луч* (*Luch*, AI-Guiders).
