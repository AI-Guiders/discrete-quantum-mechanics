# **Целочисленная кинематика двухвинтовых планетарных каскадов на кольцах $\mathbb{Z}_{P}$, $\mathbb{Z}_{Q}$ и $\mathbb{Z}_{P - Q}$: встречная склейка шестерён, баланс дифференциала Виллиса и зажатие на группе перестановок ступеней $S_b$ в Lean 4**

!!! abstract "Аннотация / Abstract"

    Задача Коллатца $3n+1$ сформулирована как задача о дискретной динамике траекторий на двусортной алгебраической системе носителей $\langle\mathcal{M},\mathcal{T}\rangle$ (в смысле А. И. Мальцева) над естественными модулярными кольцами $\mathbb{Z}_{2^a}$, $\mathbb{Z}_{3^b}$ и кольцом зазора Пиллаи $\mathbb{Z}_{C_{a,b}}$ ($C_{a,b} = 2^a - 3^b$). Во-первых, установлены композиция двух дуг и хордовый закон Вронскиана $2\times 2$ на замкнутых циклах (`thm18`), унимодулярное разложение показателей в базисе $\mathrm{SL}_2(\mathbb{Z})$ Каталана ($u = 2a - 3b \ge 1,\ v = 2b - a \ge 1$) со знакоположительной суммой Вронскиана (`thm19`) и башня двойственных остаточных дрейфов (`thm20`). Во-вторых, представляя каждый нечётный шаг $3 n_k + 1 = 2^{\alpha_k} n_{k+1}$ как ортогональное звено репера планетарного дифференциала $\mathcal{F}_3$ с единственной стационарной точкой $n^* = 1$ при $2^{\alpha^*} = 4$ (`thm21`) и конструктивной редукцией бесконечного спуска Ферма (`thm22`), мы рассекаем путь к корню $4\text{--}2\text{--}1$ на два встречных каскада передач: прямой ротор в $\mathbb{Z}_{2^{a_1}}$ и встречный ротор в $\mathbb{Z}_{3^{b_2}}^\times$. Доказано, что встречный ротор не имеет тупиковых ветвей по модулю $3$ (`thm23`), сшивается с прямым ротором через строго положительный чисто троичный определитель Сикорского $3^{b_1+b_2}(n_{\mathrm{start}} - n_{\mathrm{mid}})$ (`thm24`) и обладает автоматическим $2$-адическим и $3$-адическим зацеплением зубьев (`thm25`). Наконец, из тождества Вронскиана превышения одного шага (`thm26`) выведены чисто двоичный баланс без тройки и закон сохранения двух дрейфов $D_{a,b} + \mathcal{E}_{a,b} \equiv (4^b - 3^b) n_0$ (`thm27`), финитное центрированное $(2,3)$-разложение и двойственность Плюс-Винта и Минус-Винта $S_+ + S_d \equiv 2^a - 3^b$ (`thm28`), а также двойной $\mathrm{SL}_2(\mathbb{Z})$-замок Безу и безусловный спуск при $r_0 = 0$ для нечётных ядер $q_m = (n^{(m)} + 1)/2^{r_m + 1}$ (`thm29`, верифицировано в `CollatzPlanetarySplice.lean`, `0 sorryAx`, `0 Classical.choice`).

## Уравнение движения на $\mathbb{Z}_{2^a}$, $\mathbb{Z}_{3^b}$ и $\mathbb{Z}_{2^a - 3^b}$ и Вронскиан двух дуг {#sec:two-arc-wronskian}

Всюду далее термин *носитель* (*carrier*) употребляется строго в смысле теории моделей А. И. Мальцева [@Malcev1970] как основное множество сорта в двусортной алгебраической системе $\langle\mathcal{M},\mathcal{T}\rangle$. За $a \ge 1$ двоичных шагов сжатого оператора Коллатца $T(x) = x/2$ ($x$ чётно), $T(x) = (3x+1)/2$ ($x$ нечётно), содержащих $b \in \{0,\dots,a\}$ нечётных шагов на кумулятивных показателях $0 = s_0 < s_1 < \dots < s_{b-1} < s_b = a$ ($\alpha_k = s_{k+1} - s_k \ge 1$), траектория из $n_0 = n_{\mathrm{start}}$ в $n_b = n_{\mathrm{final}} = T^{(a)}(n_0)$ удовлетворяет уравнению <a id="eq:collatz-equation-of-motion"></a>$$
2^a \cdot n_b \;-\; 3^b \cdot n_0 \;=\; D_{a,b}, \qquad
  D_{a,b} \;:=\; \sum_{k=0}^{b-1} 3^{b-1-k}\,2^{s_k}, \qquad
  3^b - 2^b \;\le\; D_{a,b} \;\le\; 2^{a-b}\bigl(3^b - 2^b\bigr). \tag{1}
$$

<a id="thm:two-arc-wronskian"></a>
!!! note "Теорема 1"

    (Композиция двух дуг траектории и хордовый закон Вронскиана $2\times 2$, `thm18`). Для двух последовательных дуг $P_1 n_{\mathrm{mid}} - Q_1 n_{\mathrm{start}} = D_1$ и $P_2 n_{\mathrm{final}} - Q_2 n_{\mathrm{mid}} = D_2$ ($C_i = P_i - Q_i$, $C_{\mathrm{tot}} = P_1 P_2 - Q_1 Q_2 = Q_2 C_1 + P_1 C_2$, $D_{\mathrm{tot}} = Q_2 D_1 + P_1 D_2$) суммарное смещение удовлетворяет $(P_1 P_2)(n_{\mathrm{final}} - n_{\mathrm{start}}) + C_{\mathrm{tot}} n_{\mathrm{start}} \equiv D_{\mathrm{tot}}$. На любом замкнутом цикле ($n_{\mathrm{final}} = n_{\mathrm{start}}$) хордовое смещение равно определителю Вронскиана $2\times 2$: <a id="eq:cycle-wronskian-chord"></a>$$
    C_{\mathrm{tot}}\,n_{\mathrm{start}} = Q_2 D_1 + P_1 D_2, \qquad
      C_{\mathrm{tot}}\,n_{\mathrm{mid}} = P_2 D_1 + Q_1 D_2, \qquad
      C_{\mathrm{tot}}\,\bigl(n_{\mathrm{mid}} - n_{\mathrm{start}}\bigr) \;\equiv\; C_2 D_1 - C_1 D_2. \tag{2}
    $$

<a id="thm:catalan-sl2-basis"></a>
!!! note "Теорема 2"

    (Унимодулярный базис $\mathrm{SL}_2(\mathbb{Z})$ Каталана и знакоположительная сумма Вронскиана на циклах, `thm19`). Унимодулярная матрица $\mathcal{B}_{2,3} = \begin{pmatrix} 2 & 3 \\ 1 & 2 \end{pmatrix} \in \mathrm{SL}_2(\mathbb{Z})$ ($\det\mathcal{B}_{2,3} = +1$) единственным образом раскладывает всякую пару показателей $(a,b)\in\mathbb{Z}^2$ по координатам $u = 2a - 3b$ и $v = 2b - a$ ($2u + 3v = a,\ u + 2v = b$). На всяком сжимающем цикле ($\frac{3}{2} < \frac{a}{b} < 2$) обе координаты строго положительны ($u \ge 1,\ v \ge 1$), раскладывая $2^a = 4^u\cdot 8^v$ и $3^b = 3^u\cdot 9^v$ и превращая [(2)](#eq:cycle-wronskian-chord) между блоками $(4^u,3^u)$ и $(8^v,9^v)$ в сумму двух строго положительных слагаемых без вычитания: <a id="eq:positive-wronskian-sum"></a>$$
    \bigl(2^a - 3^b\bigr)\cdot\bigl(n_{\mathrm{start}} - n_{\mathrm{mid}}\bigr) \;\equiv\; \underbrace{\bigl(9^v - 8^v\bigr)\,D_1}_{> 0} \;+\; \underbrace{\bigl(4^u - 3^u\bigr)\,D_2}_{> 0} \;>\; 0. \tag{3}
    $$

<a id="thm:dual-drift-tower"></a>
!!! note "Теорема 3"

    (Закон циклического сдвига в $\mathbb{Z}_{2^a - 3^b}$ и башня остаточных дрейфов, `thm20`). На каждом шаге $k$ траектории со степенями $(2^a, 3^b)$ ($C_{\mathrm{tot}} = 2^a - 3^b$) полные полиномы дрейфа соседних циклических сдвигов $D_{\mathrm{tot}}^{(k)} = 3^{b-1} + 2^{\alpha_k} D_2^{(k)}$ и $D_{\mathrm{tot}}^{(k+1)} = 2^{a - \alpha_k} + 3 D_2^{(k)} = 3^{b-1} + 2^{\alpha_{k+1}} D_2^{(k+1)}$ удовлетворяют <a id="eq:cyclic-drift-shift"></a>$$
    2^{\alpha_k}\,D_{\mathrm{tot}}^{(k+1)} \;-\; 3\,D_{\mathrm{tot}}^{(k)} \;\equiv\; 2^a - 3^b \;=\; C_{\mathrm{tot}}, \qquad
      2^{\alpha_{k+1}}\,D_2^{(k+1)} \;-\; 3\,D_2^{(k)} \;\equiv\; 2^{a - \alpha_k} \;-\; 3^{b-1}, \tag{4}
    $$ инвариантно перенося делимость $C_{\mathrm{tot}} \mid D_{\mathrm{tot}}^{(k)}$ по всем $b$ циклическим сдвигам ($\gcd(6, C_{\mathrm{tot}}) = 1$) и задавая оценку $(2^a - 3^b) n_k \ge 3^{b-1} + 2^{\alpha_k}(3^{b-1} - 2^{b-1})$ в каждой вершине цикла $n_k$.

## Встречное сцепление каскадов в $\mathbb{Z}_{2^{a_1}} \times \mathbb{Z}_{3^{b_2}}^\times$ и автоматическое зацепление зубьев {#sec:planetary-splice}

<a id="thm:planetary-stationary-point"></a>
!!! note "Теорема 4"

    (Единственность стационарной точки $n^* = 1$ и замыкание дифференциала $3^b n_0 + D_{a,b} = 2^a$, `thm21`). Каждый нечётный шаг Коллатца есть ортогональное звено $\mathbf{r}_k \cdot \mathbf{\omega}_k = 3 n_k + 1 - 2^{\alpha_k} n_{k+1} = 0$ репера планетарного дифференциала $\mathcal{F}_3$ ($\mathbf{r}_k = (3, 1, 2^{\alpha_k})$, $\mathbf{\omega}_k = (n_k, 1, -n_{k+1})$). Уравнение стационарной точки $(2^{\alpha_k} - 3) n^* = 1$ ($n^* \ge 1$) имеет в натуральных числах единственное решение $2^{\alpha^*} = 4$ ($\alpha^* = 2$) и $n^* = 1$, а $b$-шаговый каскад достигает $n_b = 1$ тогда и только тогда, когда $3^b n_0 + D_{a,b} = 2^a$.

<a id="thm:fermat-descent-reduction"></a>
!!! note "Теорема 5"

    (Конструктивная редукция бесконечного спуска Ферма на произвольной ступени $(2^a, 3^b)$, `thm22`). На любой $a$-шаговой дуге $2^a n_b - 3^b n_0 = D_{a,b}$ выполняется $2^a(n_0 - n_b) \equiv (2^a - 3^b) n_0 - D_{a,b}$, так что строгий спуск $n_b < n_0$ равносилен неравенство $(2^a - 3^b) n_0 > D_{a,b}$. По конструктивной полной индукции на $\mathbb{N}$ (`collatz_global_convergence_from_local_descent`, `0 Classical.choice`) локальный спуск для каждого $n_0 > 1$ конструктивно влечёт сходимость в $n^* = 1$ для каждого $n_0 \ge 1$.

<a id="thm:ternary-prefix-closure"></a>
!!! note "Теорема 6"

    (Беступиковое разложение префикса в $\mathbb{Z}_{3^b}^\times$ и модуль конструирования $2^{a+1}$, `thm23`). Для любого префикса из $b - 1$ ступеней $0 = s_0 < s_1 < \dots < s_{b-1}$ с дрейфом префикса $D_{b-1}$ и последней передачей $2^{\alpha_{b-1}}$ ($a = s_{b-1} + \alpha_{b-1}$) полный дрейф расщепляется как $D_{a,b} = 2^{s_{b-1}} + 3 D_{b-1} \equiv 2^{s_{b-1}} \not\equiv 0 \pmod 3$ ($\gcd(D_{a,b}, 3^b) = 1$, ноль тупиков по модулю $3$), а замыкание $3^b n_0 + D_{a,b} = 2^a$ равносильно $2^{s_{b-1}}(2^{\alpha_{b-1}} - 1) = 3(3^{b-1} n_0 + D_{b-1})$. Двойственно, любые два стартовых числа $n_0, n'_0$ с одинаковым $b$-шаговым вектором передач и нечётными выходами $n_b = 2 k_b + 1,\ n'_b = 2 k'_b + 1$ связаны по модулю $2^{a+1}$ равенством $3^b(n_0 - n'_0) = 2^{a+1}(k_b - k'_b)$.

<a id="thm:counter-rotating-splice"></a>
!!! note "Теорема 7"

    (Соосное встречное сцепление каскадов «Вперёд--Назад» в $\mathbb{Z}_{2^{a_1}} \times \mathbb{Z}_{3^{b_2}}^\times$, `thm24`). Рассечение пути из $n_{\mathrm{start}}$ в корень $n^* = 1$ в точке встречи $n_{\mathrm{mid}}$ на прямой ротор $2^{a_1} n_{\mathrm{mid}} = 3^{b_1} n_{\mathrm{start}} + D_1$ в $\mathbb{Z}_{2^{a_1}}$ и встречный ротор $3^{b_2} n_{\mathrm{mid}} = 2^{a_2} - D_2$ в $\mathbb{Z}_{3^{b_2}}^\times$ расщепляет их модулярные условия через <a id="eq:counter-rotating-splice"></a>$$
    3^{b_2}\bigl(3^{b_1} n_{\mathrm{start}} + D_1\bigr) \;=\; 2^{a_1}\bigl(2^{a_2} - D_2\bigr), \qquad
      n_{\mathrm{mid}} \;=\; v\,\bigl(3^{b_1} n_{\mathrm{start}} + D_1\bigr) \;-\; u\,\bigl(2^{a_2} - D_2\bigr) \tag{5}
    $$ ($2^{a_1} v - 3^{b_2} u = 1$) и заменяет знакопеременный знаменатель Пиллаи $2^a - 3^b$ строго положительным чисто троичным определителем Сикорского $3^{b_1 + b_2} > 0$: <a id="eq:pure-ternary-chord-law"></a>$$
    3^{b_1 + b_2}\,\bigl(n_{\mathrm{start}} - n_{\mathrm{mid}}\bigr) \;\equiv\; \det\begin{pmatrix} 2^{a_1} - 3^{b_1} & D_1 \\ 3^{b_2} & 2^{a_2} - D_2 \end{pmatrix} \;=\; \bigl(2^{a_1} - 3^{b_1}\bigr)\,\bigl(2^{a_2} - D_2\bigr) \;-\; 3^{b_2}\,D_1. \tag{6}
    $$

<a id="thm:gear-tooth-meshing"></a>
!!! note "Теорема 8"

    (Автоматическое $2$-адическое и $3$-адическое зацепление зубьев и отщепление звеньев, `thm25`). При записи дрейфа обратного ротора в виде $D_{\mathrm{tot}} = 3^{b-1} + 2^{\alpha_0} D_{\mathrm{rem}}$ ($a > \alpha_0 \ge 1$) одно $3$-адическое уравнение замыкания $3^b n_0 + D_{\mathrm{tot}} = 2^a$ тождественно равносильно $3^{b-1}(3 n_0 + 1) = 2^{\alpha_0}(2^{a - \alpha_0} - D_{\mathrm{rem}})$. Так как $2^{a - \alpha_0}$ чётно, а $D_{\mathrm{rem}} \equiv 3^{b-2} \equiv 1 \pmod 2$ нечётно, сомножитель $2^{a - \alpha_0} - D_{\mathrm{rem}}$ строго нечётен, поэтому прямой шаг Коллатца автоматически включает точную передачу $\nu_2(3 n_0 + 1) = \alpha_0$ ($3 n_0 + 1 = 2^{\alpha_0} n_1$) и отщепляет первое звено в $3^{b-1} n_1 + D_{\mathrm{rem}} = 2^{a - \alpha_0}$.

## Закон сохранения двух дрейфов, двойственность Плюс- и Минус-Винтов и динамика нечётных ядер {#sec:dual-drift-and-odd-cores}

<a id="thm:bernoulli-euler-drift-bound"></a>
!!! note "Теорема 9"

    (Тождество планетарного вронскиана одного шага и оценка Бернулли--Эйлера без $2^a$, `thm26`). Для произвольного аффинного планетарного шага $p_k n_{k+1} = q_{\mathrm{gear}} n_k + c_{\mathrm{tooth}}$ ($q_{\mathrm{gear}},c_{\mathrm{tooth}}\in\mathbb{Z}$) и любой опорной высоты $n_{\mathrm{ref}} \in \mathbb{Z}$ вронскиан шага тождественно сокращает $q_{\mathrm{gear}}$: $$
    (q_{\mathrm{gear}} n_{\mathrm{ref}} + c_{\mathrm{tooth}})\, n_k \;-\; p_k\, n_{\mathrm{ref}}\, n_{k+1} \;\equiv\; c_{\mathrm{tooth}}\,(n_k - n_{\mathrm{ref}}).
    $$ В частности, при $q_{\mathrm{gear}}=3,\ c_{\mathrm{tooth}}=1$ вдоль любой $b$-шаговой дуги без предшествующего спуска ($n_k \ge n_0$ при $0 \le k < b$, откуда $2^a n_0^{b-1} n_b \le (3 n_0 + 1)^b$) полином дрейфа $D_{a,b}$ ограничен сверху независимо от $2^a$: <a id="eq:bernoulli-euler-drift-bound"></a>$$
    n_0^{b-1}\,D_{a,b} \;\le\; \bigl(3\,n_0 + 1\bigr)^b \;-\; \bigl(3\,n_0\bigr)^b, \qquad
      2^a\,n_0^{b-1}\,\bigl(n_0 - n_b\bigr) \;\ge\; 2^a\,n_0^b \;-\; \bigl(3\,n_0 + 1\bigr)^b. \tag{7}
    $$

<a id="thm:pure-binary-dual-drift"></a>
!!! note "Теорема 10"

    (Чисто двоичный баланс без тройки над корнем $n^* = 1$, сохранение двух дрейфов и потолок $F_{a,b}$, `thm27`). Подстановка корневой точки $n_{\mathrm{ref}} = n^* = 1$ ($3 n^* + 1 = 4 = 2^2$) в Теорему [Теорема 9](#thm:bernoulli-euler-drift-bound) устраняет троичное основание $3$ ($4 n_k - 2^{\alpha_k} n_{k+1} \equiv n_k - 1 \ge 0$) и за $b$ шагов даёт $4^b n_0 - 2^a n_b = \mathcal{E}_{a,b} := \sum_{k=0}^{b-1} 4^{b-1-k} 2^{s_k}(n_k - 1) \ge 0$. Сложение с $2^a n_b - 3^b n_0 = D_{a,b} > 0$ сокращает $2^a n_b$, давая не зависящий от пути закон сохранения суммы двух дрейфов <a id="eq:dual-drift-conservation"></a>$$
    D_{a,b} \;+\; \mathcal{E}_{a,b} \;\equiv\; \bigl(4^b - 3^b\bigr)\cdot n_0, \qquad
      2^a\bigl(n_0 - n_b\bigr) \;\equiv\; \bigl(F_{a,b} - (4^b - 2^a)\bigr) n_0 \;-\; F_{a,b} \;+\; \Delta\mathcal{E}_{a,b}, \tag{8}
    $$ где $F_{a,b} = \sum_{k=0}^{b-1} 4^{b-1-k} 2^{s_k}$ и $\Delta\mathcal{E}_{a,b} = \sum_{k=0}^{b-1} 4^{b-1-k} 2^{s_k}(n_k - n_0)$, что на любой дуге без спуска накладывает потолок $(F_{a,b} - (4^b - 2^a)) n_0 + \Delta\mathcal{E}_{a,b} \le F_{a,b}$.

<a id="thm:plus-minus-rotor-duality"></a>
!!! note "Теорема 11"

    (Планетарный баланс водила Виллиса, центрированная координата для $q_{\mathrm{gear}}=2q_{\mathrm{half}}+1$ и двойственность двух полуосей $S_+ + S_d \equiv P_{\mathrm{tot}} - Q_{\mathrm{tot}}$, `thm28`). Согласно кинематической формуле Виллиса для планетарного дифференциала с солнечной шестернёй $z_1$, коронной шестернёй $z_2$ и угловой скоростью водила $\omega_H$, выполнено $z_1(\omega_1 - \omega_H) + z_2(\omega_2 - \omega_H) \equiv (z_1\omega_1 + z_2\omega_2) - (z_1+z_2)\omega_H$. В центрированной координате $m_k = (n_k - 1)/2 \ge 0$ ($n_k = 2 m_k + 1$, корень $n^* = 1$ в $m^* = 0$) любой нечётный шаг $p_k n_{k+1} = q_{\mathrm{gear}} n_k + 1$ ($p_k = 2p_{\mathrm{half}},\ q_{\mathrm{gear}} = 2q_{\mathrm{half}}+1$) имеет вид $p_k m_{k+1} - q_{\mathrm{gear}} m_k = (q_{\mathrm{half}}+1) - p_{\mathrm{half}}$ и обращается в нуль на нейтральной стационарной передаче $p_{\mathrm{half}} = q_{\mathrm{half}}+1$ ($p_k = q_{\mathrm{gear}}+1 = 4$ при $q_{\mathrm{gear}}=3$). Сумма Минус-Винта $S_d := Q_{\mathrm{tot}} m_0 - P_{\mathrm{tot}} m_b$ и сумма Плюс-Винта $S_+ := P_{\mathrm{tot}}(m_b + 1) - Q_{\mathrm{tot}}(m_0 + 1)$ для любых $P_{\mathrm{tot}},Q_{\mathrm{tot}}\in\mathbb{Z}$ ($P_{\mathrm{tot}}=2^a,\ Q_{\mathrm{tot}}=3^b$) удовлетворяют балансу двухпоточного дифференциала: <a id="eq:plus-minus-rotor-duality"></a>$$
    S_+ \;+\; S_d \;\equiv\; P_{\mathrm{tot}} - Q_{\mathrm{tot}}, \qquad
      S_+ \;-\; S_d \;\equiv\; D_{a,b}, \qquad
      \Delta_b \;:=\; m_0 - \frac{S_d}{3^b} \;=\; \frac{2^a}{3^b}\,m_b \;\ge\; 0, \tag{9}
    $$ запирая $S_d/3^b \le m_0$ с $\Delta_b = 0 \iff m_b = 0$ ($n_b = 1$) и после сокращения на стартовый хвост единиц $m_0 + 1 = 2^{r_0} q_0$ ($S_+ = 2^{r_0} S_{+,\mathrm{red}}$) давая редуцированный закон спуска $2^{a - r_0}(m_0 - m_b) \equiv (2^a - 3^b) q_0 - S_{+,\mathrm{red}}$.

<a id="thm:odd-core-dynamics"></a>
!!! note "Теорема 12"

    (Двойной $\mathrm{SL}_2(\mathbb{Z})$-замок Безу на ступени каскада, скачок зазора, включение Плюс- и Минус-Винтов и телескопирование ступенчатых показателей, `thm29`). На каждой макро-ступени планетарного каскада с показателем $r_0 \ge 0$ из $n_0 + 1 = 2^{r_0 + 1} q_0$ ($m_0 = 2^{r_0} q_0 - 1$) и переключением $2^{\beta_0} n_1 + 1 = 3^{r_0 + 1} q_0$ ($\beta_0 \ge 1$) в $n_1 + 1 = 2^{r_1 + 1} q_1$:

    1.  **Двойной замок Безу в $\mathrm{SL}_2(\mathbb{Z})$ и законы Плюс- и Минус-Винтов:** $2^{r_0 + 1} q_0 - n_0 = 1 = 3^{r_0 + 1} q_0 - 2^{\beta_0} n_1$, $2^{\beta_0} n_1 - n_0 = (3^{r_0 + 1} - 2^{r_0 + 1}) q_0$ и $2^{r_0 + 1 + \beta_0} n_1 - 3^{r_0 + 1} n_0 = 3^{r_0 + 1} - 2^{r_0 + 1}$, а на Минус-Винте ($F_k(n_k - 1) = Q_k(n_0 - 1)$ при $F_k > Q_k > 0$) выполнено $F_k n_k - Q_k n_0 = F_k - Q_k$ со строгим сжатием $n_k < n_0$;

    2.  **Не зависящий от вала $q_0$ скачок зазора за ступень:** $q_0$ тождественно сокращается из $3^{r_0 + 1} m_0 - 2^{r_0 + 1 + \beta_0} m_1 \equiv 2^{r_0}(2^{\beta_0} + 1) - 3^{r_0 + 1}$;

    3.  **Переход нечётных валов и критерий одноступенчатого сжатия:** $2^{\beta_0 + r_1 + 1} q_1 - 3^{r_0 + 1} q_0 = 2^{\beta_0} - 1$, откуда $(2^{\beta_0 + r_1 + 1} - 3^{r_0 + 1}) q_0 > 2^{\beta_0} - 1 \iff q_1 < q_0$ (безусловно выполнено при $r_0 = 0,\ q_0 > 1$);

    4.  **Телескопирование промежуточных показателей на произвольном горизонте $M$ ступеней ($q_0 \mapsto q_1 \mapsto \dots \mapsto q_M$):** для любой цепочки из $M$ макро-ступеней с суммарным двоичным показателем $A_M = \sum_{m=0}^{M-1}(\beta_m + r_{m+1} + 1)$ и суммарным троичным показателем $B_M = \sum_{m=0}^{M-1}(r_m + 1)$ все промежуточные показатели ступеней $r_1,\dots,r_{M-1}$ тождественно сокращаются: $$
        A_M - B_M \;\equiv\; \Bigl(\sum_{m=0}^{M-1}\beta_m\Bigr) + r_M - r_0, \qquad
            2 A_M - 3 B_M \;\equiv\; \sum_{m=0}^{M-1}\bigl(2\beta_m - 1 - r_m\bigr) + 2 r_M - 2 r_0,
        $$ и в ротаторных логарифмических координатах $\mathbb{Z}_{4Q}$ ($128 A_M - 203 B_M \equiv 53(2 A_M - 3 B_M) - 22(2 B_M - A_M) \equiv 128(r_M - r_0) + \sum_{m=0}^{M-1}(128\beta_m - 75 R_m)$), где $\Delta u_m = 2\beta_m - 1 - r_m \ge +1$ при $r_m = 0$ и $\Delta u_m \ge 0$ при $r_m = 1$ для всех $\beta_m \ge 1$.

<a id="thm:countable-multi-screw-cascade"></a>
!!! note "Теорема 13"

    (Моноидный гомоморфизм $M$-винтовых каскадов произвольной длины, исключение $2$-адической неподвижной точки $n_\infty = -1 \notin \mathbb{N}$ и глобальная сходимость при покрытии счётным семейством сжимающих винтов, `thm29` и `collatz_global_convergence_from_local_descent`). Для любых двух многовинтовых каскадов $\mathcal{L}_1,\mathcal{L}_2$ произвольной длины (`multiScrewP`, `multiScrewQ`, `multiScrewC`, `multiScrewD` на $\mathrm{List}(\mathbb{Z}\times\mathbb{Z}\times\mathbb{Z})$):

    1.  **Композиция $M$-винтовых каскадов и критерий спуска Ферма:** конкатенация $\mathcal{L}_1\mathbin{++}\mathcal{L}_2$ удовлетворяет законам $P_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}\mathcal{L}_2) = P_{\mathrm{tot}}(\mathcal{L}_1)P_{\mathrm{tot}}(\mathcal{L}_2)$, $Q_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}\mathcal{L}_2) = Q_{\mathrm{tot}}(\mathcal{L}_1)Q_{\mathrm{tot}}(\mathcal{L}_2)$, $D_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}\mathcal{L}_2) = Q_{\mathrm{tot}}(\mathcal{L}_2)D_{\mathrm{tot}}(\mathcal{L}_1) + P_{\mathrm{tot}}(\mathcal{L}_1)D_{\mathrm{tot}}(\mathcal{L}_2)$ и $C_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}\mathcal{L}_2) = P_{\mathrm{tot}}(\mathcal{L}_2)C_{\mathrm{tot}}(\mathcal{L}_1) + Q_{\mathrm{tot}}(\mathcal{L}_1)C_{\mathrm{tot}}(\mathcal{L}_2)$. Вдоль любой составной траектории $P_{\mathrm{tot}}(\mathcal{L})n_{\mathrm{final}} - Q_{\mathrm{tot}}(\mathcal{L})n_0 = D_{\mathrm{tot}}(\mathcal{L})$ ($P_{\mathrm{tot}}(\mathcal{L}) > 0$) выполнено $P_{\mathrm{tot}}(\mathcal{L})(n_0 - n_{\mathrm{final}}) \equiv C_{\mathrm{tot}}(\mathcal{L})n_0 - D_{\mathrm{tot}}(\mathcal{L})$ и $C_{\mathrm{tot}}(\mathcal{L})n_0 > D_{\mathrm{tot}}(\mathcal{L}) \iff n_{\mathrm{final}} < n_0$. При этом всё счётное семейство макро-винтов $\mathcal{W}_{R,\beta} = (2^{R+\beta},3^R,3^R-2^R)$ порождается в моноиде `multiScrew` всего двумя элементарными шестернями --- нечётным Плюс-зубом $\mathcal{G}_{\mathrm{odd}}=(2,3,1)$ (сохраняющим инвариант восходящего винта $D_{\mathrm{tot}}=Q_{\mathrm{tot}}-P_{\mathrm{tot}}$ при $(2,3,1)::\mathcal{L}_1$) и чётным Минус-зубом $\mathcal{G}_{\mathrm{even}}=(2,1,0)$ ($D_{\mathrm{tot}}((p_\beta,1,0)::\mathcal{L}_1)=p_\beta D_{\mathrm{tot}}(\mathcal{L}_1)$ и $D_{\mathrm{tot}}(\mathcal{L}_1\mathbin{++}[(p_\beta,1,0)])=D_{\mathrm{tot}}(\mathcal{L}_1)$) --- и подчиняется закону коммутатора блоков шестерён $$
        D_{\mathrm{tot}}\bigl(\mathcal{L}_1\mathbin{++}[(p_\beta,1,0),(P_R,Q_R,Q_R-P_R)]\mathbin{++}\mathcal{L}_2\bigr) - D_{\mathrm{tot}}\bigl(\mathcal{L}_1\mathbin{++}[(P_R,Q_R,Q_R-P_R),(p_\beta,1,0)]\mathbin{++}\mathcal{L}_2\bigr) \;\equiv\; P_{\mathrm{tot}}(\mathcal{L}_1)\cdot(p_\beta-1)(Q_R-P_R)\cdot Q_{\mathrm{tot}}(\mathcal{L}_2);
        $$

    2.  **Почему конечный набор винтов оставляет непокрытый краевой класс, тогда как счётное семейство винтов полностью разбивает $\mathbb{N}_{\mathrm{odd}}$ ($n_\infty = -1 \notin \mathbb{N}$):** любой конечный набор винтов с порогом двоичного показателя $R$ покрывает лишь долю $\sum_{r=1}^R 2^{-r} = 1 - 2^{-R} < 1$, оставляя непокрытой краевую прогрессию $n_0 = P_R q_0 - 1$ ($P_R = 2^R \ne 3^R = Q_R$), чей $2$-адический предел $n_\infty = \lim_{R\to\infty}(2^R - 1) = -1 \in \mathbb{Z}_2\setminus\mathbb{N}$ является единственной неподвижной точкой восходящего винта $(P_R - Q_R)n_\infty = Q_R - P_R \iff n_\infty = -1 < 0$ (строго вне натуральных чисел $\mathbb{N}_{\ge 1}$: $\forall n_0 \ge 1,\ (P_R - Q_R)n_0 \ne Q_R - P_R$). Напротив, каждое нечётное натуральное число $n_0 \in \mathbb{N}_{\mathrm{odd}}$ имеет конечный $2$-адический показатель $r = \nu_2(n_0 + 1) \in \mathbb{N}_{\ge 1}$ ($n_0 + 1 = P_r q_0$) и захватывается $(r,\beta)$-м винтом $\mathcal{W}_{r,\beta}$ **счётного** разбиения $\mathbb{N}_{\mathrm{odd}} = \bigsqcup_{r=1}^\infty\bigsqcup_{\beta=1}^\infty \mathcal{W}_{r,\beta}$ ($\sum_{r,\beta\ge 1} 2^{-(r+\beta)} = 1$), удовлетворяя тождеству $(P_r p_\beta)(n_0 - n_1) \equiv P_r\bigl((P_r p_\beta - Q_r)q_0 - (p_\beta - 1)\bigr)$ и критерию сжатия $(P_r p_\beta - Q_r)q_0 > p_\beta - 1 \iff n_1 < n_0$;

    3.  **Закон качелей нечётного ядра, замкнутое решение $M$-шаговой рекурсии ядер и сохранение двойного ядрового сноса $\mathcal{D}_{\mathrm{core}}^{(M)} + \mathcal{E}_{\mathrm{core}}^{(M)} \equiv (U_M - 3^{B_M})q_0$:** в рекурсии нечётных ядер $(p_{\beta_m} P_{R_{m+1}}) q_{m+1} = Q_{R_m} q_m + (p_{\beta_m} - 1)$ ($p_{\beta_m} = 2^{\beta_m}\ge 2,\ P_{R_{m+1}} = 2^{R_{m+1}}\ge 2,\ Q_{R_m} = 3^{R_m},\ q_m\ge 1$) при $p_{\beta_m} P_{R_{m+1}} \ge Q_{R_m}$ всегда $q_{m+1} < q_m + 2$ ($q_{m+1} \le q_m$ для нечётных ядер), тогда как $q_{m+1} \ge q_m + 2 \implies p_{\beta_m} P_{R_{m+1}} < Q_{R_m}$. Вычитание из множителя верхней огибающей $u_m := Q_{R_m} + p_{\beta_m} - 1$ даёт неотрицательное двойственное тождество шага $u_m q_m - (p_{\beta_m} P_{R_{m+1}}) q_{m+1} \equiv (p_{\beta_m} - 1)(q_m - 1) \ge 0$ с балансом множителей $P_{R_m} p_{\beta_m} - u_m \equiv (P_{R_m} - 1)p_{\beta_m} - (Q_{R_m} - 1)$. Замкнутое решение обеих рекурсий на горизонте $M$ макро-ступеней ($2^{\widetilde{A}_M} q_M - 3^{B_M} q_0 = \mathcal{D}_{\mathrm{core}}^{(M)}$ и $U_M q_0 - 2^{\widetilde{A}_M} q_M = \mathcal{E}_{\mathrm{core}}^{(M)} \ge 0$, где $U_M := \prod_{m=0}^{M-1}(3^{R_m} + 2^{\beta_m} - 1)$ и $\widetilde{A}_M = A_M - R_0 + R_M$) исключает $2^{\widetilde{A}_M} q_M$ и сокращает $2^{R_0}$ из уравнения спуска Ферма: $$
        \mathcal{D}_{\mathrm{core}}^{(M)} + \mathcal{E}_{\mathrm{core}}^{(M)} \;\equiv\; \bigl(U_M - 3^{B_M}\bigr) q_0, \qquad
            2^{A_M - R_0}(n_0 - n_M) \;\equiv\; \bigl(2^{A_M} - 3^{B_M}\bigr) q_0 - \mathcal{D}_{\mathrm{core}}^{(M)} \;\equiv\; \bigl(2^{A_M} - U_M\bigr) q_0 + \mathcal{E}_{\mathrm{core}}^{(M)},
        $$ откуда чисто мультипликативное условие $2^{A_M} > U_M$ безусловно влечёт $(2^{A_M} - 3^{B_M}) n_0 > D_{\mathrm{tot}}$ и $n_M < n_0$ при всех $q_0 \ge 1$. В частности, на любом замкнутом цикле $n_M = n_0$ ($q_M = q_0 \ge 1,\ R_M = R_0$) равенства $(2^{A_M} - 3^{B_M}) q_0 = \mathcal{D}_{\mathrm{core}}^{(M)} > 0$ и $(U_M - 2^{A_M}) q_0 = \mathcal{E}_{\mathrm{core}}^{(M)} \ge 0$ исключают $q_0$ через пропорцию $(U_M - 2^{A_M})\mathcal{D}_{\mathrm{core}}^{(M)} \equiv (2^{A_M} - 3^{B_M})\mathcal{E}_{\mathrm{core}}^{(M)}$ и запирают показатели цикла в мультипликативную щель $3^{B_M} < 2^{A_M} \le U_M$, причём $2^{A_M} = U_M \iff \mathcal{E}_{\mathrm{core}}^{(M)} = 0$ ($q_0 = \dots = q_{M-1} = 1$, стационарный корень $n_0 = 1$);

    4.  **Конструктивная глобальная сходимость при покрытии счётным семейством сжимающих многовинтовых каскадов (`0 Classical.choice`):** если счётное семейство многовинтовых каскадов $\mathcal{F}_{\mathrm{desc}} \subset (\mathbb{N}_{\ge 1}^2)^{<\infty}$ покрывает $\mathbb{N}_{>1}$, сопоставляя каждому $n > 1$ конечное сжимающее слово $\mathbf{w}(n)$ длины $k = M(n) \ge 1$ ($C_{\mathrm{tot}}(\mathbf{w}(n))n > D_{\mathrm{tot}}(\mathbf{w}(n))$ при $1 \le \mathrm{iter}\,k\,n < n$), то конструктивная индукция Ферма гарантирует $\forall n \ge 1,\ \exists K,\ \mathrm{iter}\,K\,n = 1$.

<a id="thm:binary-gear-word-extremal-envelope"></a>
!!! note "Теорема 14"

    (Экстремальная двусторонняя вилка остатка винта $3^B - 2^B \le R_w \le 2^{A-B}(3^B - 2^B)$ на моноиде бинарных слов шестерён $w \in \mathrm{List}\ \mathrm{Bool}$ и сжатие циклов без зависимости от перестановки шестерён, `thm31_collatz_binary_gear_word_extremal_drift_envelope_and_cycle_squeeze`). Пусть $\mathcal{L}(w) := \texttt{collatzWordScrews}\ w$ сопоставляет каждому бинарному слову шестерён $w \in \mathrm{List}\ \mathrm{Bool}$ многовинтовой каскад, порождённый двумя элементарными шестернями $\texttt{true} \mapsto \mathcal{G}_{\mathrm{odd}}=(2,3,1)$ и $\texttt{false} \mapsto \mathcal{G}_{\mathrm{even}}=(2,1,0)$, с полным двоичным знаменателем $P_w = P_{\mathrm{tot}}(\mathcal{L}(w)) = 2^A$, троичным числителем $Q_w = Q_{\mathrm{tot}}(\mathcal{L}(w)) = 3^B$, остатком винта $R_w = D_{\mathrm{tot}}(\mathcal{L}(w))$, двоичным весом нечётных шестерён $P_{\mathrm{odd}}(w) = 2^B$ (`collatzWordPOdd`) и двоичным весом чётных шестерён $P_{\mathrm{even}}(w) = 2^{A-B}$ (`collatzWordPEven`). Тогда для любого слова $w \in \mathrm{List}\ \mathrm{Bool}$ и любого $n_0 \in \mathbb{Z}$:

    1.  **Моноидальная факторизация и монотонность:** $\mathcal{L}(w_1\mathbin{++}w_2) = \mathcal{L}(w_1)\mathbin{++}\mathcal{L}(w_2)$, $P_{\mathrm{odd}}(w_1\mathbin{++}w_2) = P_{\mathrm{odd}}(w_1)P_{\mathrm{odd}}(w_2)$, $P_{\mathrm{even}}(w_1\mathbin{++}w_2) = P_{\mathrm{even}}(w_1)P_{\mathrm{even}}(w_2)$, $1 \le P_{\mathrm{odd}}(w) \le Q_w$, $1 \le P_{\mathrm{even}}(w)$, $P_{\mathrm{odd}}(w) P_{\mathrm{even}}(w) = P_w$ и $0 \le R_w$;

    2.  **Экстремальная двусторонняя вилка остатка $R_w$ независимо от внутренней перестановки шестерён:** независимо от порядка следования нечётных и чётных шестерён внутри слова $w$, <a id="eq:binary-gear-word-extremal-bracket"></a>$$
        Q_w - P_{\mathrm{odd}}(w) \;\le\; R_w \;\le\; P_{\mathrm{even}}(w)\,\bigl(Q_w - P_{\mathrm{odd}}(w)\bigr) \;=\; P_{\mathrm{even}}(w)\,Q_w - P_w; \tag{10}
        $$

    3.  **Сжатие любого замкнутого цикла без зависимости от перестановки шестерён:** на любом замкнутом цикле $(P_w - Q_w) n_0 = R_w$: <a id="eq:binary-gear-word-cycle-squeeze"></a>$$
        Q_w\,(n_0 + 1) \;\le\; P_w\,n_0 + P_{\mathrm{odd}}(w), \qquad
            P_w\,(n_0 + 1) \;\le\; Q_w\,\bigl(n_0 + P_{\mathrm{even}}(w)\bigr), \tag{11}
        $$ а в центрированной координате $u(n_0) = 2 n_0 + 1$: $$
        P_w + Q_w - 2 P_{\mathrm{odd}}(w) \;\le\; (P_w - Q_w)\,(2 n_0 + 1) \;\le\; \bigl(2 P_{\mathrm{even}}(w) - 1\bigr)\,Q_w - P_w.
        $$ Если слово $w$ содержит хотя бы одну нечётную шестерню ($P_{\mathrm{odd}}(w) < Q_w$) и $n_0 \ge 1$, то $R_w \ge 1$ и $Q_w < P_w$ ($3^B < 2^A$); при $(P_w, Q_w, P_{\mathrm{odd}}(w), P_{\mathrm{even}}(w)) = (4, 3, 2, 2)$ ($A=2, B=1$) единственным нечётным началом цикла ($n_0 \bmod 2 = 1$) является $n_0 = 1$.

<a id="thm:countable-core-stage-monoid"></a>
!!! note "Теорема 15"

    (Счётный моноид макро-ступеней нечётных ядер, закон сохранения двойного ядрового сноса $D_{\mathrm{core}}(L) + E_{\mathrm{core}}(L) = (U_{\mathrm{core}}(L) - Q_{\mathrm{core}}(L))q_0$ и мультипликативная щель циклов на произвольном списке ступеней $L \in \mathrm{List}(\mathbb{Z}\times\mathbb{Z}\times\mathbb{Z})$, `thm32_collatz_countable_core_stage_monoid_dual_drift_and_cycle_gap`). Для любых списков макро-ступеней нечётных ядер $L,L_1,L_2 \in \mathrm{List}(\mathbb{Z}\times\mathbb{Z}\times\mathbb{Z})$ с двоичным шагом $P_L = P_{\mathrm{tot}}(L)$, троичным шагом $Q_L = Q_{\mathrm{tot}}(L)$, верхней огибающей $U_L = \texttt{coreStageU}\ L = \prod_{(P,Q,p)\in L}(Q+p-1)$, прямым сносом ядер $D_L = \texttt{coreStageD}\ L$ и траекторией $P_L q_f - Q_L q_0 = D_L$ с двойственным дефектом верхней огибающей $E_L = U_L q_0 - P_L q_f$:

    1.  **Моноидный гомоморфизм:** $U_{L_1\mathbin{++}L_2} = U_{L_1}U_{L_2}$ и $D_{L_1\mathbin{++}L_2} = Q_{L_2}D_{L_1} + P_{L_1}D_{L_2}$;

    2.  **Сохранение двойного ядрового сноса и критерий спуска Ферма на произвольном горизонте $L$:** $D_L + E_L = (U_L - Q_L)q_0$ и $P_L(q_0 - q_f) = (P_L - Q_L)q_0 - D_L = (P_L - U_L)q_0 + E_L$, откуда при $P_L \ge 1,\ q_0 \ge 1,\ E_L \ge 0,\ U_L < P_L$ выполнены $D_L < (P_L - Q_L)q_0$ и $q_f < q_0$;

    3.  **Мультипликативная щель показателей на любом замкнутом цикле ядер ($q_f = q_0$):** на любом замкнутом цикле $q_f = q_0$ выполнены $(P_L - Q_L)q_0 = D_L$, $(U_L - P_L)q_0 = E_L$ и $(U_L - P_L)D_L = (P_L - Q_L)E_L$; при $q_0 \ge 1,\ D_L \ge 1,\ E_L \ge 0$ множители цикла зажаты в щели $Q_L < P_L \le U_L$, причём $P_L = U_L \iff E_L = 0$;

    4.  **Зеркальное отражение граничных неподвижных точек $n_\infty^{(-)}=-1 \leftrightarrow n_\infty^{(+)}=0 \leftrightarrow n^*=+1$, отношение максимума к минимуму в цикле $n_{\max} \le 2^{A-B}n_{\min}$, порог спуска при больших $n_0$ и $q_{\min}$-схлопывание огибающей (`thm33`):** левый край вилки $R_{\min}=3^B-2^B$ ($P_w=2^B < 3^B=Q_w$) имеет единственную неподвижную точку $n_\infty^{(-)}=-1$, чисто чётный край ($Q_w=1 < P_w,\ R_w=0$) имеет единственную неподвижную точку $n_\infty^{(+)}=0$, а отражение $n_\infty^{(-)}=-1$ относительно $n_\infty^{(+)}=0$ даёт $n^* = 2\cdot 0 - (-1) = +1$; для любых двух вершин цикла $n_{\min},n_{\max}$ с общими $(P_w,Q_w,P_{\mathrm{odd}},P_{\mathrm{even}})$ выполнены $(P_w-Q_w)(n_{\max}-n_{\min}) \le (P_{\mathrm{even}}-1)(Q_w-P_{\mathrm{odd}})$ и $n_{\max} \le P_{\mathrm{even}} n_{\min} = 2^{A-B}n_{\min}$; для любой траектории при $(P_w-Q_w)n_0 > P_{\mathrm{even}}(Q_w-P_{\mathrm{odd}})$ выполнено $n_f < n_0$; на любом шаге ядра $P q' = Q q + (p-1)$ при $q \ge q_{\min}$ ($p > 1$) выполнено $(q_{\min}Q+p-1)q - q_{\min}P q' = (p-1)(q-q_{\min}) \ge 0$ (с равенством нулю $\iff q = q_{\min}$);

    5.  **Орбитальная производная циклического сдвига, автоматическое согласование чётности, двусторонний сэндвич экстремумов $(q_{\min},q_{\max})$ и исключение резонансной щели $(2^A-3^B)$ (`thm37`):** для любого слова $\mathrm{rest}\in\mathrm{List}\ \mathrm{Bool}$ выполнены $R(\texttt{false}::\mathrm{rest}) = 2 R(\mathrm{rest}\mathbin{++}[\texttt{false}])$ (чётно) и $2 R(\mathrm{rest}\mathbin{++}[\texttt{true}]) - 3 R(\texttt{true}::\mathrm{rest}) = 2^A - 3^B$ ($R(\texttt{true}::\mathrm{rest})$ нечётно), так что делимость $(2^A-3^B)\mid R_w$ распространяется вдоль всех циклических сдвигов с автоматическим совпадением чётности; на каждом шаге ядра при $q_{\min}\le q\le q_{\max}$ одновременно выполняются $(q_{\min}Q+p-1)q - q_{\min}P q' = (p-1)(q-q_{\min}) \ge 0$ и $q_{\max}P q' - (q_{\max}Q+p-1)q = (p-1)(q_{\max}-q) \ge 0$ (в сумме $(p-1)(q_{\max}-q_{\min})$); а в минимуме цикла $n_{\min}$ нижняя граница $3^B-2^B \le (2^A-3^B)n_{\min}$ исключает $(2^A-3^B)$ вместе с любой верхней мультипликативной границей $((2^A-3^B)n_{\min})n_{\min}^{B-1} \le \mathcal{M}_{\mathrm{bound}}$, давая $(3^B-2^B)n_{\min}^{B-1} \le \mathcal{M}_{\mathrm{bound}}$.

## Формальная верификация в Lean 4

Теоремы [Теорема 1](#thm:two-arc-wronskian)--[Теорема 15](#thm:countable-core-stage-monoid) (`thm18`--`thm29`, `thm31_collatz_binary_gear_word_extremal_drift_envelope_and_cycle_squeeze`, `thm32_collatz_countable_core_stage_monoid_dual_drift_and_cycle_gap`, `thm33_collatz_boundary_fixed_point_reflection_cycle_ratio_and_qmin_collapse`, `thm37_collatz_resonant_gap_elimination_orbital_shift_and_qmin_qmax_sandwich` и `collatz_global_convergence_from_local_descent`) формально верифицированы в автономном модуле `CollatzPlanetarySplice.lean` в репозитории <https://github.com/AI-Guiders/scientific-papers> (`0 sorryAx`, `0 Classical.choice`).

::: thebibliography
9 А. И. Мальцев, *Алгебраические системы*, М.: Наука, 1970 (англ. пер.: Springer-Verlag, 1973). Д. А. Каратаев, «Ротаторное исчисление на кубооктаэдре: дискретная экспонента Эйлера на $\mathbb{Z}_{512}$, универсальный константный вронскиан и замкнутые квадратуры на кубооктаэдре $O_2(3)$ в Lean 4», <https://github.com/AI-Guiders/scientific-papers>, 2026. J. C. Lagarias (ed.), *The Ultimate Challenge: The $3x+1$ Problem*, American Mathematical Society, Providence, RI, 2010. L. de Moura and S. Ullrich, "The Lean 4 theorem prover and programming language," in *CADE 28*, LNCS vol. 12699, Springer, 2021, pp. 625--635.
:::

[^1]: AI-Guiders Research (<https://github.com/AI-Guiders>). Формальная верификация в Lean 4 и аналитическая разработка выполнены при участии ИИ-партнёра *Луч* (*Luch*, AI-Guiders).
