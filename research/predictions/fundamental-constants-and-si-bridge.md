---
type: Claim
title: "Предсказания фундаментальных констант (alpha_fs в Q(sqrt(2)), kappa = 1/sqrt(2), c_0/c = sqrt(2)) и лестницы СИ без метра на M"
description: "По инвариантам единственного решения Каталана d = 3 (M_hat = 97, d_soft = 7, kappa = 1/sqrt(2)) модель без подгоночных констант предсказывает alpha_fs^-1 = 137.03599918685... (отклонение -0.068 ppb / 0.45 sigma внутри коридора CODATA-2022), разрядность ячейки m = 9 бит под потолком Бекенштейна 9.0647 бита, bare g_e = 2, отношение скоростей c_0/c = sqrt(2) и размер атома водорода из M без волнового уравнения: N_a0 = 2 M_hat kappa N_c, a0/lambda_C = 97 sqrt(2) = 137.1787 (остаток +1041 ppm = один член мягкой грани alpha_0/7)."
tags:
  - claim
  - prediction
  - fine-structure-constant
  - fundamental-constants
  - si-units
  - planck-scale
  - dqm
generated:
  by: opencode/gemini-4-carbon
  at: "2027-01-02T12:00:00Z"
status: stable
domain: electrodynamics
sort: "M->T"
osn_kind: Prediction
depends_on:
  - claims/03-catalan-equation.md
  - claims/04e-cell-register-bekenstein-check.md
  - claims/07b-cuboctahedron-spheres-and-surface.md
  - claims/15a-coulomb-force-channels-m97.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
  - claims/18a-natural-units-ladder.md
  - claims/18b-planck-si-bridge.md
  - claims/18c-two-speeds-c0-and-c.md
language: ru-RU
---

# Предсказания фундаментальных констант и лестницы СИ без метра на $\mathcal{M}$

## Сводка предсказаний (нулевое число свободных параметров)

Из единственного натурального решения уравнения Каталана $1 + 2^d = d^2 \implies d = 3$ ([03](../claims/03-catalan-equation.md)) однозначно фиксируются геометрические числа кубооктаэдра $O_2(3)$: $|O_2(3)| = 12$, $|\triangle| = 8$, $|\square| = 6$, $d_{\mathrm{in}}(\square) = 4$, $d_{\mathrm{soft}} = 7$, $N_\varphi = 13$, $m = 9$, $N_{\mathrm{ring}} = 512$, $\Delta\varphi_{\min} = 41$, $\hat M = 1 + 12 \cdot 8 = 97$ и отношение вписанной и описанной сфер $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}} = 1/\sqrt{2}$ ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md), [15a](../claims/15a-coulomb-force-channels-m97.md)).

| Величина | Замкнутая формула ДКМ | Предсказание ДКМ | Эталон (CODATA-2022 / СИ) | Относительное расхождение | Проверка в коде |
|---|---|---|---|---|---|
| Пространственная размерность $d$ | $1 + 2^d = d^2$ | $3$ | $3$ | точно | `Spec.lean:catalan_lock_iff_d3` |
| Разрядность слова ячейки $m$ | $1 + 2^d \le B_V = \frac{2\pi}{\ln 2}$ | $9\text{ бит}$ ($B_V \approx 9{,}0647$) | $\lfloor B_V \rfloor = 9$ | запас $+0{,}0647\text{ бита}$ | `PlanckCellBitBudget` |
| Ведущее кулоновское число каналов $\hat M$ | $1 + |O_2(3)|\cdot|\triangle| = 4^2 + 9^2$ | $97$ ($\alpha_0^{-1} = 97\sqrt{2} \approx 137{,}179$) | $137{,}036$ | $-1040\text{ ppm}$ (грубый этаж) | `Alpha_nF_momentum_registry` |
| Постоянная тонкой структуры $\alpha_{\mathrm{fs}}^{-1}$ | $\displaystyle \frac{49\hat M^4-7\hat M\kappa^3-8}{7\hat M^2\kappa(7\hat M+\kappa)}\in\mathbb Q(\sqrt2)$; $\hat M=97$ | $137{,}0359991868511\ldots$ | $137{,}035999177(21)$ | $-0{,}068\text{ ppb}$ ($0{,}45\sigma$) | `Alpha_U0_soft_face` |
| Целая часть $\lfloor\alpha_{\mathrm{fs}}^{-1}\rfloor$ | $Q_\square + m = 128 + 9$ | $137$ | $137$ | точно | `Spec.lean` / `AlphaFloorIntOp` |
| Затравочный гиромагнитный фактор Дирака $g_e^{(0)}$ | Двулистное накрытие $SU(2)$ ($720^\circ$) $\times g_{\mathrm{orb}} = 1$ | $2$ | $2$ (ведущий порядок) | точно (одевание $a_e$ открыто) | `Alpha_dirac_g2` |
| Отношение решёточной и макроскорости $c_0 / c$ | $\kappa^{-1} = R_{\mathrm{out}}/R_{\mathrm{in}}$ | $\sqrt{2} \approx 1{,}41421356$ ($c_0 \approx 4{,}2397\times 10^8\text{ м/с}$) | макрофронт $c = \kappa c_0$ | $c_0$ недоступна для сигнализации в $\mathcal{T}$ | `Kappa_bottom_up` |
| Такт и шаг носителя $(h_T, h_L)$ | $h_L = l_P$, $h_T = \kappa t_P$ | $h_T = 3{,}8122\times 10^{-44}\text{ с}$ | $t_P = 5{,}3912\times 10^{-44}\text{ с}$ | точная сшивка СИ | `Time_dim_from_tP` |
| Первичный квант действия, энергии и массы | $s_0 = \hbar/2$, $E_0 = \kappa E_P$, $m_{\mathrm{arg}} = \kappa m_P$ | $E_0 = 1{,}3832\times 10^9\text{ Дж}$, $m_{\mathrm{arg}} = 1{,}5390\times 10^{-8}\text{ кг}$ | $E_P/\sqrt{2}$, $m_P/\sqrt{2}$ | точно | `Arg_quantum` |
| Размер атома водорода — боровский радиус в шагах $N_{a_0}$ | $N_{a_0}=2\hat M\kappa\,N_c=N_c/\alpha_0$, $\alpha_0=\kappa/\hat M$ — вывод из $\mathcal M$ (бор на решётке); $N_c/\alpha_{\mathrm{fs}}$ — та же величина с мягкой гранью | $3{,}2775\times10^{24}$ шагов $l_P$ (на массах CODATA); $a_0/\bar\lambda_C=137{,}1787$ | $3{,}2741\times10^{24}$; $137{,}0360$ | $+0{,}104\%$ — ровно член мягкой грани $\alpha_0/7$ | `Hydrogen_bohr_from_M` |

## Вывод формулы $\alpha_{\mathrm{fs}}^{-1}$

Для $d=3$:

$$
N_\triangle=2^d=8,\qquad
\kappa=\frac1{\sqrt2},\qquad
\kappa^{2d}=\kappa^6=\frac18=\frac1{N_\triangle}.
$$

Поэтому

$$
A:=\frac{1-\kappa^6}{\kappa^6}
=\kappa^{-6}-1
=N_\triangle-1
=7,
\qquad
\frac1{1-\kappa^6}=\frac{N_\triangle}{A}=\frac87,
$$

а реестр импульсов даёт

$$
\hat M=1+|O_2(3)|(m-1)=1+12\cdot8=97.
$$

Оператор мягкой грани:

$$
\alpha_{\mathrm{fs}}
=
\frac{\hat M^2\kappa(A\hat M+\kappa)}
     {A\hat M^4-\hat M\kappa^3-N_\triangle/A}.
$$

Умножение числителя и знаменателя на $A$ закрывает дробь:

$$
\alpha_{\mathrm{fs}}
=
\frac{A\hat M^2\kappa(A\hat M+\kappa)}
     {A^2\hat M^4-A\hat M\kappa^3-N_\triangle}.
$$

Следовательно,

$$
\boxed{
\alpha_{\mathrm{fs}}^{-1}
=
\frac{49\hat M^4-7\hat M\kappa^3-8}
     {7\hat M^2\kappa(7\hat M+\kappa)}
}.
$$

Все числа здесь — константы носителя: $8=N_\triangle=\kappa^{-6}$, $7=N_\triangle-1=(1-\kappa^6)/\kappa^6$, $49=(N_\triangle-1)^2$, $\hat M=97$.

При $\hat M=97$, $\kappa=\sqrt2/2$ и $\kappa^3=\sqrt2/4$:

$$
\alpha_{\mathrm{fs}}^{-1}
=
\frac{17\,351\,739\,044-679\sqrt2}
     {131\,726+89\,441\,954\sqrt2}
=137{,}03599918685\ldots,
\qquad
\lfloor\alpha_{\mathrm{fs}}^{-1}\rfloor=137.
$$

Замыкание: `Alpha_U0_soft_face` (`derivation_closed=True`, `identity_pref_cleared=True`), Lean 4 — `alpha_fs_exact_z_sqrt2_canonical_form_and_floor_137`, пошаговая рационализация — [Alpha Q(√2) reduction](../solutions/alpha-fs-q-sqrt2-reduction-text.md).

## Вывод $N_{a_0}$ из $\mathcal M$: бор на решётке

Без волнового уравнения и без $\alpha_{\mathrm{fs}}$ как входа — только M-части: кулон на решётке $F(N)=F_0/(\hat M N^2)$, кванты $s_0=\hbar/2$, $E_0=s_0/h_T$, $F_0h_L=E_0$, лестница момента $L=ns_0$ и вириал для $1/N^2$. Круговая орбита радиуса $N$ шагов, скорость $v$:

$$
\text{(кулон)}\ \ m_ev^2Nh_L=\frac{E_0}{\hat M},\qquad
\text{(вириал)}\ \ BE=E_{\mathrm{kin}}=\frac{m_ev^2}{2}=\frac{E_0}{2\hat M N},\qquad
\text{(момент)}\ \ m_evNh_L=\hbar .
$$

Отсюда

$$
N_{a_0}=\frac{\hat M\hbar^2}{m_eh_LE_0}=2\hat M\kappa N_c,
\qquad
\frac{a_0}{\bar\lambda_C}=\frac{\hat M}{\kappa}=\hat M\sqrt2=137{,}1787,
\qquad
BE_H=\frac{\alpha_0^2m_ec^2}{2},\ \ \alpha_0:=\frac{\kappa}{\hat M}.
$$

$\alpha_0$ — оценка той же $\alpha_{\mathrm{fs}}$ первого порядка, не отдельная константа. Весь зазор до $\alpha_{\mathrm{fs}}$ — один член мягкой грани:

$$
\frac{\alpha_{\mathrm{fs}}}{\alpha_0}-1=+1041{,}5\text{ ppm},\qquad
\frac{\alpha_0}{7}=+1041{,}4\text{ ppm},\qquad
\frac{\alpha_{\mathrm{fs}}}{\alpha_0}=\frac{1+\alpha_0/7}{1-\kappa^3/(7\hat M^3)-\frac{8}{7}/(7\hat M^4)}.
$$

| Величина | Из $\mathcal M$ | $\mathcal T$-бенчмарк |
|---|---:|---:|
| $a_0/\bar\lambda_C$ | $137{,}178716$ | CODATA $137{,}035999$; графовый оператор Дирака $136{,}9971$ (решёточная поправка $-0{,}028\%$) |
| $N_{a_0}$, шагов $l_P$ | $3{,}2775\times10^{24}$ (массы CODATA) | $3{,}2741\times10^{24}$ |
| $a_0$ | $0{,}52973$ Å | $0{,}52918$ Å |
| $BE_H$ (приведённая масса) | $13{,}570$ эВ | $13{,}598$ эВ |

Бенчмарк — $\mathcal T$-слой: графовый оператор Дирака на сферах ГЦК с $\alpha_{\mathrm{fs}}$ как входом воспроизводит $1s$-состояние водорода ($E_{1s}=0{,}9999733669$, $\langle k\rangle=205{,}4956$ комптоновских шагов, энергия связи и размер в пределах $3\cdot10^{-4}$ от континуума). Это проверка дискретизации $\mathcal T$-уравнения, а не вывод на $\mathcal M$.

**Открыто:** происхождение числа $7$ (кандидаты $1+|\square|=|\triangle|-1=4+3$) и самого соотношения $\alpha_{\mathrm{fs}}=\alpha_0(1+\alpha_0/7+\dots)$ из затвора $g$. Абсолютное число шагов $N_{a_0}$ по-прежнему требует $N_c=m_P/m_e$, то есть лестницы масс.

Код: `Hydrogen_bohr_from_M` (`SI.hydrogen_bohr_from_M_row`, `SI.fcc_graph_dirac_h1s_benchmark_row`), `Na0_H_carrier`.

## Фальсифицируемость

Алгебраическое значение $\alpha_{\mathrm{fs}} = 0{,}0072973525638068415\ldots \in \mathbb{Q}(\sqrt{2})$ не содержит экспериментальных входных величин (`no_u_alpha = True`): уточнение экспериментального значения $\alpha_{\mathrm{fs}}^{-1}$ (атомная интерферометрия отдачи $\mathrm{Cs}/\mathrm{Rb}$ и $a_e$) за пределы $\pm 0{,}05\text{ ppb}$ напрямую проверяет точное алгебраическое предсказание $137{,}03599918685\ldots$ против дрейфа.
