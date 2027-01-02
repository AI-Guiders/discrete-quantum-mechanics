---
type: Claim
title: "Предсказания фундаментальных констант (alpha_fs в Q(sqrt(2)), kappa = 1/sqrt(2), c_0/c = sqrt(2)) и лестницы СИ без метра на M"
description: "По инвариантам единственного решения Каталана d = 3 (M_hat = 97, d_soft = 7, kappa = 1/sqrt(2)) модель без подгоночных констант предсказывает alpha_fs^-1 = 137.03599918685... (отклонение -0.068 ppb / 0.45 sigma внутри коридора CODATA-2022), разрядность ячейки m = 9 бит под потолком Бекенштейна 9.0647 бита, bare g_e = 2, отношение скоростей c_0/c = sqrt(2) и число решёточных шагов боровского радиуса N_a0 = N_c / alpha_fs."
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
| Решёточная длина боровского радиуса $N_{a_0}$ | $N_c / \alpha_{\mathrm{fs}}$ (метр СИ отключён от $\mathcal{M}$) | $3{,}2594\times 10^{24}$ шагов $l_P$ | $3{,}2741\times 10^{24}$ (оптический $a_0$) | $0{,}448\%$ (через лестницу $m_e$) | `Alpha_meter_na0_bridge` |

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

## Фальсифицируемость

Алгебраическое значение $\alpha_{\mathrm{fs}} = 0{,}0072973525638068415\ldots \in \mathbb{Q}(\sqrt{2})$ не содержит экспериментальных входных величин (`no_u_alpha = True`): уточнение экспериментального значения $\alpha_{\mathrm{fs}}^{-1}$ (атомная интерферометрия отдачи $\mathrm{Cs}/\mathrm{Rb}$ и $a_e$) за пределы $\pm 0{,}05\text{ ppb}$ напрямую проверяет точное алгебраическое предсказание $137{,}03599918685\ldots$ против дрейфа.
