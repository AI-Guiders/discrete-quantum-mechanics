# **Целочисленная кинематика трёхвальных планетарных дифференциалов $A + B = C$: вронскианы Безу--Паде, понижение степени на круге и стереографическое погружение Вейерштрасса в $\mathbb{Z}_{4Q}$ в Lean 4**

!!! abstract "Аннотация / Abstract"

    Всякая взаимно простая аддитивная тройка $A + B = C$ ($A = a_1 a_2,\ B = b_1 b_2,\ C = c_1 c_2$, с этажным разложением $A = \widetilde{A}_k X_k^k,\ B = \widetilde{B}_k Y_k^k,\ C = \widetilde{C}_k Z_k^k$ и оценкой весов $\widetilde{A}_k\widetilde{B}_k\widetilde{C}_k \le \operatorname{rad}(ABC)^{k-1}$) формулируется как трёхвальный планетарный дифференциал с ортогональным $3\mathrm{D}$-репером $\mathcal{F}_3 = (\mathbf{r},\mathbf{\omega},\mathbf{r}\times\mathbf{\omega})\in\mathbb{Z}^{3\times 3}$ ($\mathbf{r} = (a_1,b_1,c_1)\perp\mathbf{\omega} = (a_2,b_2,-c_2)$), плоским законом скольжения шестерён Брахмагупты $C^2 + S_{AB}^2 = (A-B)^2 + M_{AB}^2 = (a_1^2+b_1^2)(a_2^2+b_2^2)$, невырожденной матрицей моментов Ганкеля--Вандермонда $-\det\mathcal{H}_3 = \widetilde{A}\widetilde{B}\widetilde{C}(X-Y)^2(Y-Z)^2(Z-X)^2 > 0$, проекторами Лагранжа--Вандермонда зазоров валов и унимодулярной $2\times 3$-матрицей партнёров Безу $\mathcal{B}_{2\times 3}$ (`thm8`, `thm9`). Далее доказаны пять теорем в кольце $\mathbb{Z}$: обратная аннигиляция кубов Паде--Безу и квадратичный спуск $I_2$ (`thm12`); целочисленный вронскиан Мейсона--Стотерса--Безу $W^* = A B^* - B A^* \equiv X^2 Y^2 Z^2$ с определителем четвёртых степеней $-\det\mathcal{W}_{\mathrm{MS}} \equiv X^4 + Y^4 + Z^4$ (`thm13`); безусловное понижение степени остатком на круге с полным радикал-скелетом валов $R_{\mathrm{full}} = (\widetilde{A}\widetilde{B}\widetilde{C})(X Y Z)$ (`thm14`); межэтажное сцепление $k=2\leftrightarrow k=3$ на кривой Ферма--Сельмера 6-й степени рода $g(6)=10\ge 2$ (`thm15`); и стереографическое погружение Вейерштрасса в четырёхквадрантный ротатор $\mathbb{Z}_{4Q}$ ($\forall Q\in\mathbb{Z}$, включая $\mathbb{Z}_{512}$ при $Q=128$) с инвариантом четверти кольца $C\Delta_{\mathrm{rot},Q} - w I_{\mathrm{rot},Q} \equiv Q$ (`thm16`). Все теоремы верифицированы в `AbcPlanetaryWronskian.lean` (`0 sorryAx`, `0 Classical.choice`).

    **Ключевые слова:** аддитивные диофантовы тройки, $abc$-тройки, вронскиан Мейсона--Стотерса, аннигиляция Паде--Безу, кривые Ферма--Сельмера, стереографический гомеоморфизм Вейерштрасса, Lean 4.

## Репер планетарного дифференциала $\mathcal{F}_3$, матрица Ганкеля--Вандермонда $\mathcal{H}_3$ и трёхканальная матрица Паде $\mathcal{P}_3$ {#sec:planetary-frame}

Следуя терминологии теории моделей А. И. Мальцева (*«Алгебраические системы»* [@Malcev1970], где *носителем* / *carrier* называется основное множество алгебраического сорта), мы рассматриваем систему как двусортную алгебраическую структуру $\langle\mathcal{M},\mathcal{T};\,\pi_{M\to T},\,\iota_{T\to M}\rangle$, связывающую **дискретный $M$-носитель** ($\mathbb{Z}_{4Q}$ с $L^1$-проекциями $\mathcal{C}_{4Q},\mathcal{S}_{4Q}$) и **непрерывный евклидов $T$-носитель** ($L^2$-окружность $X^2+Y^2=R^2$ и прямую $\mathbb{R}$).

<a id="thm:main-8"></a>
!!! note "Теорема 1"

    (Окаймлённая $3\times 3$-матрица $\mathcal{M}_3$, ортогональный репер дифференциала $\mathcal{F}_3$ и матрица Ганкеля--Вандермонда $\mathcal{H}_3$, `thm8`). Для всякой аддитивной тройки $A + B = C$ ($A = a_1 a_2,\ B = b_1 b_2,\ C = c_1 c_2$) матрица $\mathcal{M}_3 = \begin{pmatrix} c_2 & a_2 & b_2 \\ a_1 & c_1 & 0 \\ b_1 & 0 & c_1 \end{pmatrix}$ имеет $\det\mathcal{M}_3 = c_1(C-A-B) = 0$ и союзную матрицу ранга $1$ $(\mathcal{M}_3^{\mathrm{adj}})^2 = (c_1^2+C)\mathcal{M}_3^{\mathrm{adj}}$. Вектор радиусов шестерён $\mathbf{r} = (a_1,b_1,c_1)$ и вектор чисел оборотов $\mathbf{\omega} = (a_2,b_2,-c_2)$ ортогональны ($\mathbf{r}\cdot\mathbf{\omega} = 0$), $\det\mathcal{F}_3 = M_{BC}^2 + M_{CA}^2 + S_{AB}^2 \equiv \|\mathbf{r}\|_2^2\|\mathbf{\omega}\|_2^2$, $C^2 + S_{AB}^2 = (A-B)^2 + M_{AB}^2 \equiv (a_1^2+b_1^2)(a_2^2+b_2^2)$, а на этаже $k=3$ ($S_m = \widetilde{A}X^m + \widetilde{B}Y^m - \widetilde{C}Z^m$, $S_3 = 0$) матрица Ганкеля $\mathcal{H}_3$ имеет $-\det\mathcal{H}_3 \equiv \widetilde{A}\widetilde{B}\widetilde{C}(X-Y)^2(Y-Z)^2(Z-X)^2$ и проекторы Лагранжа--Вандермонда зазоров валов $\widetilde{A}X(X-Y)(X-Z) \equiv S_1 YZ - S_2(Y+Z)$, $\widetilde{B}Y(Y-X)(Y-Z) \equiv S_1 ZX - S_2(Z+X)$ и $\widetilde{C}Z(Z-X)(Z-Y) \equiv S_2(X+Y) - S_1 XY$.

<a id="thm:main-9"></a>
!!! note "Теорема 2"

    (Унимодулярная $2\times 3$-матрица партнёров Безу $\mathcal{B}_{2\times 3}$ и трёхканальная матрица Паде $\mathcal{P}_3(A,B,C)$, `thm9`). Для любых $A + B = C$ и пары Безу $A v - B u = 1$ ($w = u + v$) все три минора $2\times 2$ матрицы $\mathcal{B}_{2\times 3} = \begin{pmatrix} A & B & C \\ u & v & w \end{pmatrix}$ равны $+1$ ($Av-Bu = Aw-Cu = Bw-Cv = 1$), а трёхканальная кубическая матрица Паде $\mathcal{P}_3(A,B,C)$ имеет ядро $\mathcal{P}_3(A,B,C)(A,B,-C)^T = \mathbf{0}$ и след $\operatorname{Tr}\mathcal{P}_3(A,B,C) = A C(A+C)$.

## Вронскиан Мейсона--Стотерса, понижение степени на круге, замок рода 10 и погружение в $\mathbb{Z}_{4Q}$ {#sec:universal-theorems}

<a id="thm:reverse-pade-thm12"></a>
!!! note "Теорема 3"

    (Обратная аннигиляция кубов Паде--Безу, исключение медианты Штерна--Броко и квадратичный спуск $I_2$, `thm12`). Для $A = \widetilde{C}Z^3 - \widetilde{B}Y^3$, $I_0 = Yw - Zv$ и $I_1 = Yw(\widetilde{C}w^3+2\widetilde{B}v^3) - Zv(2\widetilde{C}w^3+\widetilde{B}v^3)$: <a id="eq:reverse-pade-bezout"></a>$$
    Z^3 I_1 \;+\; A\,w^3(2Zv - Yw) \;\equiv\; \widetilde{B}\,I_0^3(Yw + Zv),\qquad
      Y^3 I_1 \;+\; A\,v^3(2Yw - Zv) \;\equiv\; \widetilde{C}\,I_0^3(Yw + Zv), \tag{1}
    $$ а между двумя родителями Штерна--Броко $(v,w)$ и $(v_m,w_m) = (Y-v,Z-w)$ медианты Фарея $(Y,Z)$ ($p = v_m w,\ q = v w_m,\ K_+ = w^3(2Zv-Yw),\ K_- = w_m^3(2Zv_m-Yw_m)$) исключение $A$ сокращает $Z^3$ тождественно: $I_1 K_- - I_{1m} K_+ \equiv \widetilde{B} I_0^3\bigl((vw + v_m w_m)(p+q) - (p^2+q^2)\bigr)$. Инвариант квадратичного спуска $I_2 := \widetilde{B}Yv^2(3Yw-Zv) - \widetilde{C}Zw^2(3Zv-Yw)$ исключает родителя $(v,w)$ из правой части ($Z^2 I_2 + A w^2(3Zv-Yw) \equiv \widetilde{B}Y I_0^3$, $Y^2 I_2 + A v^2(3Yw-Zv) \equiv \widetilde{C}Z I_0^3$) и образует с $I_1$ не зависящую от $A$ систему Вронскиана $2\times 2$ определителя $3 I_0^3$.

<a id="thm:countable-pade-tower-thm12b"></a>
!!! note "Теорема 4"

    (Кубическая аннигиляция по счётной башне аппроксимантов Паде, исключение $Z^3$ и выход из нулевой ячейки между соседними этажами $\mathcal{R}\in\mathrm{List}\ \mathbb{Z}$, `thm12b_abc_countable_pade_tower_cubic_annihilation_and_adjacent_floor_escape`). Для каждого этажа $\mathcal{R}\in\mathrm{List}\ \mathbb{Z}$ счётной башни аппроксимантов Паде $(P_{\mathcal{R}},Q_{\mathcal{R}}) = (\texttt{padeTowerP}\ \mathcal{R}\ U\ V,\ \texttt{padeTowerQ}\ \mathcal{R}\ U\ V)$, построенной над $U = \widetilde{C}Z^3$, $V = \widetilde{B}Y^3$, $A = U - V$ ($A + B = C$), и любой пары валов $(w,v)$ с $a = v Z$, $b = w Y$, $A' = \widetilde{C}w^3 - \widetilde{B}v^3$ и инвариантом этажа $I_{\mathcal{R}} = a P_{\mathcal{R}} - b Q_{\mathcal{R}}$:

    1.  $P_{\mathcal{R}} - Q_{\mathcal{R}} = \Pi_-(\mathcal{R})\,A$, $P_{\mathcal{R}} + Q_{\mathcal{R}} = \Pi_+(\mathcal{R})\,(U + V)$, а на базовом этаже $\mathcal{R} = [3]$ выполнено $U P_{[3]}^3 - V Q_{[3]}^3 = A^3(U + V)$;

    2.  При $u_Z = a P_{\mathcal{R}}$, $v_Y = b Q_{\mathcal{R}}$ и $\Phi_3(u_Z,v_Y) = u_Z^2 + u_Z v_Y + v_Y^2$ для всех $Z^3 \ge 1$ множитель $Z^3$ тождественно сокращается на каждом этаже $\mathcal{R}$: <a id="eq:abc-arbitrary-floor-z3-cancel"></a>$$
        \widetilde{C}\,I_{\mathcal{R}}\,\Phi_3(u_Z, v_Y) \;=\; v^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) \;-\; A'\,Y^3 Q_{\mathcal{R}}^3; \tag{2}
        $$

    3.  Между соседними этажами $\mathcal{R}$ и $\mathcal{R}' = \mathcal{R}\mathbin{++}[k+1]$ выполнено $I_{\mathcal{R}'} - (k+1)I_{\mathcal{R}} = -k(a+b)\Pi_-(\mathcal{R})A$, откуда при $k(a+b)\Pi_-(\mathcal{R})A \ne 0$ имеем $\neg(I_{\mathcal{R}} = 0 \land I_{\mathcal{R}'} = 0)$, $|I_{\mathcal{R}}| + |I_{\mathcal{R}'}| \ge 1$ и $I_{\mathcal{R}} = 0 \implies I_{\mathcal{R}'} = -k(a+b)\Pi_-(\mathcal{R})A \ne 0$.

<a id="thm:mason-stothers-thm13"></a>
!!! note "Теорема 5"

    (Целочисленный кубический вронскиан Мейсона--Стотерса--Безу и определитель четвёртых степеней, `thm13`). При $\widetilde{A}X^3 + \widetilde{B}Y^3 = \widetilde{C}Z^3$ и $\widetilde{A}Xv_0 - \widetilde{B}Yu_0 = 1$ подстановка $\alpha = u_0 Z^2 + t\widetilde{A}X$, $\beta = v_0 Z^2 + t\widetilde{B}Y$, $\gamma = u_0 X^2 + v_0 Y^2 + t\widetilde{C}Z$ даёт $A^*+B^*=C^*$ ($A^*=\alpha X^2,\ B^*=\beta Y^2,\ C^*=\gamma Z^2$) с минорами квадратов валов $(\widetilde{A}X\beta-\widetilde{B}Y\alpha,\ \widetilde{C}Z\alpha-\widetilde{A}X\gamma,\ \widetilde{C}Z\beta-\widetilde{B}Y\gamma) = (Z^2,Y^2,X^2)$ и точным вронскианом <a id="eq:ms-wronskian"></a>$$
    W^* \;:=\; A B^* - B A^* \;\equiv\; X^2 Y^2 Z^2,\qquad
      -\det\mathcal{W}_{\mathrm{MS}} \;\equiv\; X^4 + Y^4 + Z^4. \tag{3}
    $$

<a id="thm:circle-remainder-thm14"></a>
!!! note "Теорема 6"

    (Понижение степени остатком на круге с полным радикал-скелетом валов и кубический замок Крамера--Безу $3\times 3$, `thm14`). Для полного радикал-скелета с валами $R_{\mathrm{full}} := (\widetilde{A}\widetilde{B}\widetilde{C})(X Y Z)$ выполнено объёмное тождество $A B C \equiv R_{\mathrm{full}} W^*$ и круговое разложение <a id="eq:circle-remainder-rfull"></a>$$
    (\widetilde{B}Y)\,C \;+\; (\widetilde{B}^2\widetilde{C})(Y^2 Z)\,\alpha \;\equiv\; R_{\mathrm{full}}\,\beta,\qquad
      (\widetilde{A}X)\,\beta \;=\; Z^2 + (\widetilde{B}Y)\,\alpha. \tag{4}
    $$ Выбор неотрицательного остатка $0\le\alpha\le\widetilde{A}X-1$ на круге длины $\widetilde{A}X$ даёт $(\widetilde{A}X)\beta \le Z^2 + (\widetilde{B}Y)(\widetilde{A}X-1)$ и $(\widetilde{B}Y)C \le R_{\mathrm{full}}\beta$ (откуда $C \le R_{\mathrm{full}}^2$ при $\beta\le R_{\mathrm{full}}$ и $C \le R_{\mathrm{full}}^3$ для всех положительных валов и весов). Для $3\times 3$ кубической системы Крамера--Безу $U_0 Y^3 - V_0 X^3 = 1$ и $V_1 Z^3 - U_1 Y^3 = 1$ определитель $\Delta_{\mathrm{cube}} := \widetilde{A}U_0 V_1 + \widetilde{B}V_0 V_1 - \widetilde{C}U_1 V_0 \in [1, \widetilde{A}+\widetilde{C}]$ удовлетворяет $\Delta_{\mathrm{cube}}(X^3, Y^3, Z^3) = \bigl(\widetilde{C}(U_0+U_1)-\widetilde{B}V_1,\ \widetilde{A}V_1+\widetilde{C}V_0,\ \widetilde{A}(U_0+U_1)+\widetilde{B}V_0\bigr)$.

<a id="thm:floor-defect-trichotomy-thm14b"></a>
!!! note "Теорема 7"

    (Трихотомия дефектов нижних этажей Лагранжа--Вандермонда $(S_1,S_2,S_3=0)$, трёхствольное замыкание миноров $(Z^2,Y^2,X^2)$ и совместная двусторонняя вилка Безу для $(\alpha,\beta,\gamma)$ в главной ячейке, `thm14b`, `thm14c`). Для любого радикально-этажного разложения $A = \widetilde{A}X^3,\ B = \widetilde{B}Y^3,\ C = \widetilde{C}Z^3$ с замыканием третьего этажа $S_3 = A + B - C = 0$ и дефектами нижних этажей $S_1 = \widetilde{A}X + \widetilde{B}Y - \widetilde{C}Z$, $S_2 = \widetilde{A}X^2 + \widetilde{B}Y^2 - \widetilde{C}Z^2$:

    1.  **Проекторы Лагранжа--Вандермонда для полных высот при $S_3 = 0$:** $$
        C(Z-X)(Z-Y) \;=\; Z^2\bigl(S_2(X+Y) - S_1 XY\bigr), \quad
            A(X-Y)(X-Z) \;=\; X^2\bigl(S_1 YZ - S_2(Y+Z)\bigr), \quad
            B(Y-X)(Y-Z) \;=\; Y^2\bigl(S_1 ZX - S_2(Z+X)\bigr);
        $$

    2.  **Невырожденность нижних этажей и знаковая трихотомия $(S_1,S_2)$:** при $\widetilde{C}\ge 1,\ X\ge 1,\ Y\ge 1,\ X<Z,\ Y<Z$ выполнено $S_2(X+Y) - S_1 XY = \widetilde{C}Z(Z-X)(Z-Y) \ge 1$, откуда $\neg(S_1=0\land S_2=0)$ и $|S_1|+|S_2|\ge 1$: (а) при $S_1 \ge 0$ имеем $\widetilde{C}Z \le \widetilde{A}X + \widetilde{B}Y$ и $C \le (\widetilde{A}X + \widetilde{B}Y)Z^2$; (б) при $S_2 \le 0$ имеем $S_1 \le -1$ и $(-S_1)XY \ge 1$; (в) при $S_1 \le -1$ и $S_2 \ge 1$ имеем $\widetilde{A}X + \widetilde{B}Y + 1 \le \widetilde{C}Z$ и $\widetilde{C}Z^2 + 1 \le \widetilde{A}X^2 + \widetilde{B}Y^2$;

    3.  **Трёхствольное замыкание миноров $(Z^2,Y^2,X^2)$ и совместная двусторонняя вилка в главной ячейке ($0 \le \alpha \le \widetilde{A}X - 1$):** когда тройка $(\alpha,\beta,\gamma)$ удовлетворяет всем трём минорным законам $(\widetilde{A}X)\beta - (\widetilde{B}Y)\alpha = Z^2$, $(\widetilde{A}X)\gamma - (\widetilde{C}Z)\alpha = Y^2$, $(\widetilde{C}Z)\beta - (\widetilde{B}Y)\gamma = X^2$ и балансу производных $X^2\alpha + Y^2\beta = Z^2\gamma$, система кругового коллапса объёмов над $R_{\mathrm{full}} = \widetilde{A}\widetilde{B}\widetilde{C}XYZ$ имеет вид $(\widetilde{B}Y)C + (\widetilde{B}^2\widetilde{C}Y^2 Z)\alpha = R_{\mathrm{full}}\beta$, $(\widetilde{C}Z)B + (\widetilde{B}\widetilde{C}^2 Y Z^2)\alpha = R_{\mathrm{full}}\gamma$ и $(\widetilde{B}Y)(\widetilde{C}Z)A = R_{\mathrm{full}}((\widetilde{C}Z)\beta - (\widetilde{B}Y)\gamma)$, а в главной фундаментальной ячейке $0 \le \alpha \le \widetilde{A}X - 1$ ($\widetilde{A}X,\widetilde{B}Y,\widetilde{C}Z,Y,Z \ge 1$) выполнены $\beta \ge 1$, $\gamma \ge 1$, $Y^2\beta \le Z^2\gamma \le Y^2\beta + A - X^2$ и <a id="eq:bilateral-bezout-height-bracket"></a>$$
        \begin{aligned}
              Z^2 &\le (\widetilde{A}X)\beta \le Z^2 + (\widetilde{B}Y)(\widetilde{A}X - 1), &\quad
              R_{\mathrm{full}}\beta - (\widetilde{B}^2\widetilde{C}Y^2 Z)(\widetilde{A}X - 1) &\le (\widetilde{B}Y)C \le R_{\mathrm{full}}\beta, \\
              Y^2 &\le (\widetilde{A}X)\gamma \le Y^2 + (\widetilde{C}Z)(\widetilde{A}X - 1), &\quad
              R_{\mathrm{full}}\gamma - (\widetilde{B}\widetilde{C}^2 Y Z^2)(\widetilde{A}X - 1) &\le (\widetilde{C}Z)B \le R_{\mathrm{full}}\gamma.
            \end{aligned} \tag{5}
        $$

<a id="thm:genus-10-thm15"></a>
!!! note "Теорема 8"

    (Межэтажное сцепление $k=2 \leftrightarrow k=3$ на кривой рода 10 и трихотомия эйлеровой характеристики, `thm15`). Эйлерова характеристика плоской кривой степени $k$ удовлетворяет тождеству $\chi(\mathcal{C}_k) = 2 - (k-1)(k-2) \equiv k(3-k)$ (обращаясь в нуль при $k = 3$ в соответствии с разложением Пуанкаре--Хегора 3-сферы $S^3 = \mathcal{C}_{13}^{(+)}\cup_{O_2(3)}\mathcal{C}_{13}^{(-)}$, где $\chi(\mathcal{C}_{13}) = +1,\ \chi(O_2(3)) = +2,\ \chi(S^3) = 0$). Сцепление сферического этажа $k=2$ ($A = A_2 X_2^2,\ B = B_2 Y_2^2,\ C = C_2 Z_2^2$, $\chi=+2$) и торового этажа $k=3$ ($A = A_3 X_3^3,\ B = B_3 Y_3^3,\ C = C_3 Z_3^3$, $\chi=0$) в силу $3-2=+1$ поднимает $(U_6,V_6,W_6) = (X_2 Y_3 Z_3, Y_2 X_3 Z_3, Z_2 X_3 Y_3)$ на кривую 6-й степени рода $g(6) = 10 \ge 2$ ($\chi(\mathcal{C}_6) = -18 < 0$): <a id="eq:genus-10-curve"></a>$$
    A_2^3 B_3^2 C_3^2\,U_6^6 \;+\; B_2^3 A_3^2 C_3^2\,V_6^6 \;=\; C_2^3 A_3^2 B_3^2\,W_6^6. \tag{6}
    $$

<a id="thm:main-12-16"></a>
!!! note "Теорема 9"

    (Стереографическое погружение Вейерштрасса в четырёхквадрантный ротатор $\mathbb{Z}_{4Q}$, `thm16`). Для любой тройки $A+B=C\in\mathbb{Z}^3$ с партнёром Безу $A v - B u = 1$ ($u+v=w$) подъём Вейерштрасса $X_T = A^2-B^2,\ Y_T = 2AB,\ R_T = A^2+B^2$ удовлетворяет $X_T^2+Y_T^2=R_T^2$, $R_T+Y_T=C^2$ и $(C^2+X_T,C^2-X_T)=(2CA,2CB)$, а для любого четверть-модуля $Q\in\mathbb{Z}$ на кольце $\mathbb{Z}_{4Q}$ (включая $\mathbb{Z}_{512}$ при $Q = 128$) и любой ячейки ротатора $\varphi_0\in\mathbb{Z}$ ($\mathcal{C}_{4Q}(\varphi_0)=Q-\varphi_0,\ \mathcal{S}_{4Q}(\varphi_0)=\varphi_0,\ I_{\mathrm{rot},Q} = B\mathcal{C}_{4Q}(\varphi_0)-A\mathcal{S}_{4Q}(\varphi_0),\ \Delta_{\mathrm{rot},Q} = \mathcal{C}_{4Q}(\varphi_0)v-\mathcal{S}_{4Q}(\varphi_0)u$) выполняется точный инвариант четверти кольца: <a id="eq:quarter-ring-invariant"></a>$$
    Q\,A \;=\; C\,\mathcal{C}_{4Q}(\varphi_0) - I_{\mathrm{rot},Q},\qquad
      Q\,B \;=\; C\,\mathcal{S}_{4Q}(\varphi_0) + I_{\mathrm{rot},Q},\qquad
      C\cdot\Delta_{\mathrm{rot},Q} \;-\; w\cdot I_{\mathrm{rot},Q} \;\equiv\; Q. \tag{7}
    $$

## Формальная верификация в Lean 4

Формальное доказательство Теорем [Теорема 1](#thm:main-8)--[Теорема 9](#thm:main-12-16) (`thm8`, `thm9`, `thm12`, `thm12b_abc_countable_pade_tower_cubic_annihilation_and_adjacent_floor_escape`, `thm13`, `thm14`, `thm14b_abc_hankel_vandermonde_floor_defect_trichotomy_and_bilateral_bezout_bracket`, `thm14c_abc_three_shaft_minor_closure_and_joint_beta_gamma_brackets`, `thm15`, `thm16`) содержится в модуле `AbcPlanetaryWronskian.lean` в репозитории <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

::: thebibliography
9 А. И. Мальцев, *Алгебраические системы*, М.: Наука, 1970 (англ. пер.: A. I. Mal'cev, *Algebraic Systems*, Springer-Verlag, 1973). R. C. Mason, *Diophantine Equations over Function Fields*, Cambridge University Press, 1984. H. Darmon and A. Granville, "On the equations $z^m = F(x,y)$ and $Ax^p + By^q = Cz^r$," *Bull. London Math. Soc.* **27**(6) (1995), 513--543. L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.
:::

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Формальная верификация в Lean 4 и аналитическая разработка выполнены при участии ИИ-партнёра *Луч* (*Luch*, AI-Guiders).
