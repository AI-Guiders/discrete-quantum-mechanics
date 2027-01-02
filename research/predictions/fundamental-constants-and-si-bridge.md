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
| Постоянная тонкой структуры $\alpha_{\mathrm{fs}}^{-1}$ | $\dfrac{49\cdot 97^4 - 7\cdot 97\,\kappa^3 - 8}{7\cdot 97^2\,\kappa\,(7\cdot 97 + \kappa)} \in \mathbb{Q}(\sqrt{2})$ | $137{,}0359991868511\ldots$ | $137{,}035999177(21)$ | $-0{,}068\text{ ppb}$ ($0{,}45\sigma$, внутри полосы) | `Alpha_U0_soft_face` |
| Целая часть $\lfloor\alpha_{\mathrm{fs}}^{-1}\rfloor$ | $Q_\square + m = 128 + 9$ | $137$ | $137$ | точно | `Spec.lean` / `AlphaFloorIntOp` |
| Затравочный гиромагнитный фактор Дирака $g_e^{(0)}$ | Двулистное накрытие $SU(2)$ ($720^\circ$) $\times g_{\mathrm{orb}} = 1$ | $2$ | $2$ (ведущий порядок) | точно (одевание $a_e$ открыто) | `Alpha_dirac_g2` |
| Отношение решёточной и макроскорости $c_0 / c$ | $\kappa^{-1} = R_{\mathrm{out}}/R_{\mathrm{in}}$ | $\sqrt{2} \approx 1{,}41421356$ ($c_0 \approx 4{,}2397\times 10^8\text{ м/с}$) | макрофронт $c = \kappa c_0$ | $c_0$ недоступна для сигнализации в $\mathcal{T}$ | `Kappa_bottom_up` |
| Такт и шаг носителя $(h_T, h_L)$ | $h_L = l_P$, $h_T = \kappa t_P$ | $h_T = 3{,}8122\times 10^{-44}\text{ с}$ | $t_P = 5{,}3912\times 10^{-44}\text{ с}$ | точная сшивка СИ | `Time_dim_from_tP` |
| Первичный квант действия, энергии и массы | $s_0 = \hbar/2$, $E_0 = \kappa E_P$, $m_{\mathrm{arg}} = \kappa m_P$ | $E_0 = 1{,}3832\times 10^9\text{ Дж}$, $m_{\mathrm{arg}} = 1{,}5390\times 10^{-8}\text{ кг}$ | $E_P/\sqrt{2}$, $m_P/\sqrt{2}$ | точно | `Arg_quantum` |
| Решёточная длина боровского радиуса $N_{a_0}$ | $N_c / \alpha_{\mathrm{fs}}$ (метр СИ отключён от $\mathcal{M}$) | $3{,}2594\times 10^{24}$ шагов $l_P$ | $3{,}2741\times 10^{24}$ (оптический $a_0$) | $0{,}448\%$ (через лестницу $m_e$) | `Alpha_meter_na0_bridge` |

## Фальсифицируемость

Алгебраическое значение $\alpha_{\mathrm{fs}} = 0{,}0072973525638068415\ldots \in \mathbb{Q}(\sqrt{2})$ не содержит ни одной непрерывной или экспериментальной входной величины (`no_u_alpha = True`): уточнение экспериментального значения $\alpha_{\mathrm{fs}}^{-1}$ (атомная интерферометрия отдачи $\mathrm{Cs}/\mathrm{Rb}$ и $a_e$) за пределы $\pm 0{,}05\text{ ppb}$ напрямую проверяет точное алгебраическое предсказание $137{,}03599918685\ldots$ против дрейфа.
