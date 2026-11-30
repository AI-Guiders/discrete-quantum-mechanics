# **Матричная кинематика ступенчатых передач на изотропном конусе: параболические жордановы замки $\mathrm{SL}_2(\mathbb{Z})$ и бескорневое целочисленное сжатие Паде--Туэ--Вронского в Lean 4**

!!! abstract "Аннотация / Abstract"

    Строится чисто алгебраический, бескорневой матричный метод и аппарат аппроксимаций Паде--Туэ для показательных диофантовых уравнений $A x^m - B y^n = C$ ($m,n\ge 2$) в кольце $\mathbb{Z}$ без использования иррациональных корней $\sqrt[3]{\widetilde{A}/\widetilde{B}}\in\mathbb{R}$ и аналитических оценок производных классического метода Туэ--Зигеля--Малера. Доказано, что каждая внутренняя пара показателей $(a,b)$ определяет $2\times 2$-матрицу $M_{a,b}$ определителя $C$, переход между которыми $\widetilde{P} = \frac{1}{C}M_{a,b}^{\mathrm{adj}}M_{a',b'}\in\mathrm{SL}_2(\mathbb{Q})$ допускает факторизацию ранга $1$ и погружается в изотропный дискриминантный конус $X^2 + Y^2 - T^2 = \frac{1}{4}(\operatorname{Tr}\widetilde{P}^2 - 4)$. Вдоль линейных образующих конуса $X^2 - T^2 = 0$ ($\operatorname{Tr}\widetilde{P} = \mp 2$) зазор факторизуется в виде $C = (x^{m-a}\mp y^b)(x^a - y^b)$, а условие целочисленности $\widetilde{P}_k = I_2 \pm k N_0\in\mathrm{SL}_2(\mathbb{Z})$ ($N_0^2 = 0$) порождает квартет параболических жордановых замков $k\in\{6,12,15,40\}$ для $(3^2-2^3=1,\ 2^5-3^3=5,\ 5^3-3^4=44,\ 2^{10}-5^4=399)$.

    Доказаны унимодулярная реконструкция оснований через матрицу показателей Фарея--Безу, трёхуровневый рекуррентный спуск $C_0 - (x^k+y^j)C_1 + x^k y^j C_2 = 0$ с квадратичным тождеством Ганкеля--Вронскиана $C_1^2 - C_0 C_2 = A B x^{m-2k}y^{n-2j}(x^k-y^j)^2$, невырожденность башни вронскианов Паде--Туэ $\det\mathcal{M}_N = -(3N+1)X Y C^{2N+1}$, межэтажный вронскиан $\det\mathcal{W}_{2,3} = (U-V)^3(U^2+3UV+V^2)$ (`thm11`) и бескорневое тождество кубического сжатия Паде $U I_1 \Phi_3(a\widehat{P}_1, b\widehat{Q}_1) = a^3(U-V)^3(U+V) - (U b^3 - V a^3)\widehat{Q}_1^3$ в $d^2=9$ клетках вычетов (`thm10`). Все теоремы (`thm6`, `thm7`, `thm10`, `thm11`) формально верифицированы в ядре **Lean 4** (`0 sorryAx`, `0 Classical.choice`).

    **Ключевые слова:** показательные диофантовы уравнения, уравнение Пиллаи, аппроксимации Паде--Туэ, определитель Вронского, изотропный дискриминантный конус, параболические жордановы матрицы $\mathrm{SL}_2(\mathbb{Z})$, Lean 4.

## Матричная декомпозиция на изотропном дискриминантном конусе и квартет параболических жордановых замков $\mathrm{SL}_2(\mathbb{Z})$ {#sec:isotropic-cone}

<a id="thm:main-6"></a>
!!! note "Теорема 1"

    (Матричная декомпозиция, образующие изотропного дискриминантного конуса, факторизация $C = (x^{m-a}\mp y^b)(x^a-y^b)$ и параболический жорданов квартет $\mathrm{SL}_2(\mathbb{Z})$ $k\in\{6,12,15,40\}$). Для показательного диофантова уравнения $A x^m - B y^n = C$ ($m,n\ge 2$) выполнены следующие матричные соотношения (`thm6_pillai_skeletal_matrix_decomposition_and_parabolic_sl2_jordan_triptych`):

    1.  каждая внутренняя пара показателей $(a,b)$ определяет матрицу $M_{a,b} = \begin{pmatrix} A x^{m-a} & B y^{n-b} \\ y^b & x^a \end{pmatrix}$ с определителем $\det M_{a,b} = C$, а нормированный переход $\widetilde{P} = \frac{1}{C} M_{a,b}^{\mathrm{adj}} M_{a',b'}\in\mathrm{SL}_2(\mathbb{Q})$ ($\det\widetilde{P} = +1$, $\Delta a = a'-a$, $\Delta b = b'-b$) удовлетворяет факторизации ранга $1$: $$
        \widetilde{P} \;-\; \begin{pmatrix} y^{\Delta b} & 0 \\ 0 & x^{\Delta a} \end{pmatrix}
            \;=\; \frac{x^{\Delta a}y^{\Delta b}-1}{C}\,\begin{pmatrix} -x^a \\ y^b \end{pmatrix}\begin{pmatrix} A x^{m-a'} & B y^{n-b'} \end{pmatrix};
        $$

    2.  в координатах квадрики $X = (\widetilde{P}_{11}-\widetilde{P}_{22})/2$, $Y = (\widetilde{P}_{12}+\widetilde{P}_{21})/2$, $T = (\widetilde{P}_{12}-\widetilde{P}_{21})/2$ дискриминант равен $\frac{1}{4}(\operatorname{Tr}\widetilde{P}^2 - 4) = X^2 + Y^2 - T^2$. На симметричных разбиениях ($m=a+a'$, $n=b+b'$, $A=B=1$) $Y\equiv 0$, образующая $X - T$ удовлетворяет $2C(X - T) = (x^a - y^b)^2 - (x^{a'} - y^{b'})^2$, а на изотропном конусе $X^2 - T^2 = 0$ ($\operatorname{Tr}\widetilde{P} = \mp 2$) зазор факторизуется в виде $C = (x^{m-a}\mp y^b)(x^a - y^b)$, порождая при $\widetilde{P}_k\in\mathrm{SL}_2(\mathbb{Z})$ четыре канонических жордановых замка $k\in\{6,12,15,40\}$.

## Трёхуровневый спуск Ганкеля--Вронскиана, башня Паде--Туэ и бескорневое кубическое сжатие {#sec:pade-thue}

<a id="thm:main-7"></a>
!!! note "Теорема 2"

    (Унимодулярная матрица Фарея--Безу, трёхуровневый рекуррентный спуск, моноид башни Паде--Туэ, невырожденность соседних этажей $|I_{\mathcal{R}}| + |I_{\mathcal{R}\mathbin{+\!+}[r]}| \ge 1$ и двусторонняя вилка Паде, `thm7`). Для взаимно простых показателей $\gcd(m,n)=1$ уравнения $A x^m - B y^n = C$ родительские узлы медианты Фарея--Безу $(a,b)$ и $(a',b') = (m-a,n-b)$ образуют $E_{\mathrm{B\acute{e}zout}} = \begin{pmatrix} a & b \\ a' & b' \end{pmatrix}\in\mathrm{SL}_2(\mathbb{Z})$ ($a b' - a' b = +1$), восстанавливая основания: $(x^a)^{b'} = x\cdot (x^{a'})^b$ и $(y^{b'})^a = y\cdot (y^b)^{a'}$. Вдоль любого луча $(k,j)$ последовательные разности $C_t = A x^{m-tk} - B y^{n-tj}$ удовлетворяют $C_0 - (x^k+y^j)C_1 + x^k y^j C_2 = 0$ и квадратичному тождеству Ганкеля--Вронскиана $C_1^2 - C_0 C_2 = A B x^{m-2k}y^{n-2j}(x^k-y^j)^2$. На счётном моноиде $\mathbb{Z}^{<\infty}$ $M$-этажных передаточных каскадов Паде--Туэ $\mathcal{R} = [r_0,r_1,\dots,r_{M-1}]$ (`padeTowerP`, `padeTowerQ`, `padeTowerProdPlus`, `padeTowerProdMinus`) композиция удовлетворяет законам $P_{\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2}(C,B) = P_{\mathcal{R}_2}(P_{\mathcal{R}_1},Q_{\mathcal{R}_1})$, $Q_{\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2}(C,B) = Q_{\mathcal{R}_2}(P_{\mathcal{R}_1},Q_{\mathcal{R}_1})$, $\Pi_\pm(\mathcal{R}_1\mathbin{+\!+}\mathcal{R}_2) = \Pi_\pm(\mathcal{R}_1)\Pi_\pm(\mathcal{R}_2)$ ($\Pi_+(\mathcal{R})=\prod_{m=0}^{M-1}r_m$, $\Pi_-(\mathcal{R})=\prod_{m=0}^{M-1}(2-r_m)$), $P_{\mathcal{R}}+Q_{\mathcal{R}} = \Pi_+(\mathcal{R})(C+B)$, $P_{\mathcal{R}}-Q_{\mathcal{R}} = \Pi_-(\mathcal{R})A$ ($A=C-B$) и $Q_{\mathcal{R}}(u-v) - I_{\mathcal{R}} = -u\,\Pi_-(\mathcal{R})A$ для $I_{\mathcal{R}} := u P_{\mathcal{R}} - v Q_{\mathcal{R}}$. Более того, между любым этажом $\mathcal{R}$ и следующим этажом $\mathcal{R}' = \mathcal{R}\mathbin{+\!+}[k+1]$ ($P_{\mathcal{R}'} = P_{\mathcal{R}} + k Q_{\mathcal{R}}$, $Q_{\mathcal{R}'} = k P_{\mathcal{R}} + Q_{\mathcal{R}}$) выполнены межэтажные тождества Вронского: <a id="eq:adjacent-pade-wronskian"></a>$$
    \begin{aligned}
        I_{\mathcal{R}'} - (k+1)I_{\mathcal{R}} &= -k(u+v)\,\Pi_-(\mathcal{R})\,A, &\quad
        I_{\mathcal{R}'} + (k-1)I_{\mathcal{R}} &= k(u-v)\,\Pi_+(\mathcal{R})(C+B), \\
        Q_{\mathcal{R}'}I_{\mathcal{R}} - Q_{\mathcal{R}}I_{\mathcal{R}'} &= k\,u\,\Pi_-(\mathcal{R})\,\Pi_+(\mathcal{R})\,A(C+B), &\quad
        P_{\mathcal{R}'}Q_{\mathcal{R}} - Q_{\mathcal{R}'}P_{\mathcal{R}} &= -k\,\Pi_-(\mathcal{R})\,\Pi_+(\mathcal{R})\,A(C+B).
      \end{aligned} \tag{1}
    $$ Следовательно, при $k(u+v)\,\Pi_-(\mathcal{R})A \ne 0$ две соседние невязки столкновения никогда не обращаются в нуль одновременно: $$
    \neg\bigl(I_{\mathcal{R}} = 0 \;\land\; I_{\mathcal{R}'} = 0\bigr), \qquad
      |I_{\mathcal{R}}| + |I_{\mathcal{R}'}| \;\ge\; 1 \quad\bigl(\max(|I_{\mathcal{R}}|,|I_{\mathcal{R}'}|) \ge 1\bigr),
    $$ а противоположные знаки соседних этажей ($I_{\mathcal{R}} \le 0 \le I_{\mathcal{R}'}$ или $I_{\mathcal{R}'} \le 0 \le I_{\mathcal{R}}$) зажимают пару $(u,v)$ в двустороннюю целочисленную вилку $u P_{\mathcal{R}} \le v Q_{\mathcal{R}} \land v Q_{\mathcal{R}'} \le u P_{\mathcal{R}'}$ (соответственно $u P_{\mathcal{R}'} \le v Q_{\mathcal{R}'} \land v Q_{\mathcal{R}} \le u P_{\mathcal{R}}$).

<a id="thm:main-10"></a>
!!! note "Теорема 3"

    (Произвольно-этажное тождество кубического сжатия Паде на счётной башне $\mathcal{R}\in\mathbb{Z}^{<\infty}$, замкнутая формула кубического остатка $8(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3)$, условие аннигиляции старшего члена $\Pi_+(\mathcal{R})+3\Pi_-(\mathcal{R})=0$ и выход на соседний этаж, `thm10`, `thm10b`, `thm10c`). Для любого слова этажей $\mathcal{R}\in\mathbb{Z}^{<\infty}$ счётной башни Паде ($P_{\mathcal{R}} = \texttt{padeTowerP}\;\mathcal{R}\;U\;V$, $Q_{\mathcal{R}} = \texttt{padeTowerQ}\;\mathcal{R}\;U\;V$) и любых $(U,V,a,b)\in\mathbb{Z}^4$ невязка этажа $I_{\mathcal{R}} = a P_{\mathcal{R}} - b Q_{\mathcal{R}}$ и кубический фактор $\Phi_3(x,y) = x^2 + xy + y^2$ ($\Psi_3(x,y) = x^2 - xy + y^2$) удовлетворяют тождеству <a id="eq:root-free-cubic-compression"></a>$$
    U\,I_{\mathcal{R}}\,\Phi_3\bigl(a P_{\mathcal{R}},\,b Q_{\mathcal{R}}\bigr) \;\equiv\; a^3\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) \;-\; \bigl(U b^3 - V a^3\bigr)\,Q_{\mathcal{R}}^3, \tag{2}
    $$ причём на каждом этаже $\mathcal{R}\in\mathbb{Z}^{<\infty}$ кубический остаток $U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3$ делится на $C = U - V$ ($U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3 = C(\Pi_-(\mathcal{R})U\Phi_3(P_{\mathcal{R}},Q_{\mathcal{R}}) + Q_{\mathcal{R}}^3)$), его удвоение делится на $C(U+V)$ ($2(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3) = C(U+V)(\Pi_-(\mathcal{R})\Phi_3(P_{\mathcal{R}},Q_{\mathcal{R}}) + \Pi_+(\mathcal{R})\Psi_3(P_{\mathcal{R}},Q_{\mathcal{R}}))$), а его восьмикратное значение имеет замкнутое разложение (`thm10c_pillai_arbitrary_floor_closed_cubic_residual_and_annihilation_condition`): <a id="eq:closed-form-cubic-residual-8x"></a>$$
    8\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr)
      \;=\; C(U+V)\Bigl(\Pi_+(\mathcal{R})^2\bigl(\Pi_+(\mathcal{R})+3\Pi_-(\mathcal{R})\bigr)(U+V)^2
      \;+\; \Pi_-(\mathcal{R})^2\bigl(3\Pi_+(\mathcal{R})+\Pi_-(\mathcal{R})\bigr)C^2\Bigr), \tag{3}
    $$ так что на любом этаже $\mathcal{R}$ с условием $\Pi_+(\mathcal{R}) + 3\Pi_-(\mathcal{R}) = 0$ (включая базовый этаж $\mathcal{R}=[3]$, где $\Pi_+([3])=3,\ \Pi_-([3])=-1$) старший член $(U+V)^3$ исчезает тождественно: $U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3 = -\Pi_-(\mathcal{R})^3 C^3(U+V)$. Для любых двух решений $(X,Y)$ и $(X',Y')$ в одной клетке вычетов по модулю $3$ ($U = \widetilde{A}X^3,\ V = \widetilde{B}Y^3,\ C = U-V,\ C' = \widetilde{A}(X')^3 - \widetilde{B}(Y')^3$) подстановка $a = Y'X,\ b = X'Y$ даёт $U b^3 - V a^3 = X^3 Y^3 C'$ и тождественно сокращает $X^3 \ge 1$ на каждом этаже $\mathcal{R}\in\mathbb{Z}^{<\infty}$ (`thm10b_pillai_same_cell_two_solution_collision_and_gap_law`): $$
    \widetilde{A}\,I_{\mathcal{R}}\,\Phi_3\bigl(Y'X P_{\mathcal{R}},\ X'Y Q_{\mathcal{R}}\bigr)
      \;=\; (Y')^3\,\bigl(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3\bigr) \;-\; C'\,Y^3\,Q_{\mathcal{R}}^3.
    $$ Следовательно, на каждом этаже $\mathcal{R}\in\mathbb{Z}^{<\infty}$, где $(Y')^3(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3) < C' Y^3 Q_{\mathcal{R}}^3$ ($\widetilde{A}\ge 1,\ a P_{\mathcal{R}}\ge 1,\ b Q_{\mathcal{R}}\ge 1$), выполнены $I_{\mathcal{R}} \le -1 < 0$ ($I_{\mathcal{R}}\ne 0$) и $3\widetilde{A} \le C' Y^3 Q_{\mathcal{R}}^3 - (Y')^3(U P_{\mathcal{R}}^3 - V Q_{\mathcal{R}}^3)$; а если на этаже $\mathcal{R}$ оказалось $I_{\mathcal{R}} = 0$, то на следующем этаже $\mathcal{R}' = \mathcal{R}\mathbin{+\!+}[k+1]$ ($k(a+b)\Pi_-(\mathcal{R})C \ne 0$) невязка $I_{\mathcal{R}'} = -k(Y'X + X'Y)\Pi_-(\mathcal{R})C \ne 0$ ($|I_{\mathcal{R}'}|\ge 1$).

<a id="thm:main-11"></a>
!!! note "Теорема 4"

    (Тождество межэтажного Вронскиана между этажами $k=2$ и $k=3$, `thm11`). Для любых $(U,V)\in\mathbb{Z}^2$ межэтажный вронскиан между квадратичной парой Паде ($\widehat{P}_{1,2}=U+3V,\ \widehat{Q}_{1,2}=3U+V$) и кубической парой Паде ($\widehat{P}_{1,3}=U+2V,\ \widehat{Q}_{1,3}=2U+V$) факторизуется тождественно: <a id="eq:cross-floor-wronskian"></a>$$
    \det\mathcal{W}_{2,3} \;=\; \widehat{Q}_{1,2}^2\widehat{P}_{1,3}^3 - \widehat{P}_{1,2}^2\widehat{Q}_{1,3}^3 \;\equiv\; (U - V)^3\bigl(U^2 + 3UV + V^2\bigr). \tag{4}
    $$

## Формальная верификация в Lean 4

Формальное доказательство Теорем [Теорема 1](#thm:main-6)--[Теорема 4](#thm:main-11) (`thm6`, `thm7`, `thm10`, `thm10b_pillai_same_cell_two_solution_collision_and_gap_law`, `thm10c_pillai_arbitrary_floor_closed_cubic_residual_and_annihilation_condition`, `thm11`) содержится в модуле `PillaiDiophantine.lean` в репозитории <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

::: thebibliography
9 S. S. Pillai, "On the inequality $0 < a^x - b^y \le n$," *J. Indian Math. Soc.* **19** (1931), 1--11. A. Thue, "Über Annäherungswerte algebraischer Zahlen," *J. reine angew. Math.* **135** (1909), 284--305. L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.
:::

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Формальная верификация в Lean 4 и аналитическая разработка выполнены при участии ИИ-партнёра *Луч* (*Luch*, AI-Guiders).
