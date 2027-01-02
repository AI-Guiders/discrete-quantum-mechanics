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

## Откуда берётся формула $\alpha_{\mathrm{fs}}^{-1}$

Голая дробь в таблице — не исходный постулат и не подгонка под CODATA. Она получается подстановкой геометрических инвариантов в оператор мягкой грани $U_0$, записанный в [`model/08-alpha.md`](../../python-physics/model/08-alpha.md) и `python-physics/mt_ca/si_alpha_soft_rows.py`.

1. Из $d=3$ уже зафиксированы

   $$
   |O_2(3)|=12,\qquad |\triangle|=8,\qquad |\square|=6,\qquad
   \hat M=1+12(9-1)=97,
   $$

   а отношение вписанной и описанной сфер кубооктаэдра равно

   $$
   \kappa=\frac{R_{\mathrm{in}}}{R_{\mathrm{out}}}=\frac1{\sqrt2}.
   $$

2. Отсюда вычисляются степень $\kappa^6$ и геометрический множитель мягкой грани:

   $$
   \kappa^2=\frac12,\qquad \kappa^6=\frac18,
   $$

   $$
   A:=\frac{1-\kappa^6}{\kappa^6}
      =\frac{1-\frac18}{\frac18}
      =7,
   \qquad
   U_0=\frac1{1-\kappa^6}=\frac87.
   $$

   Поэтому число $7$ в формуле появляется не как удачная константа: это ровно $(1-\kappa^6)/\kappa^6$. Его дополнительная интерпретация как $4$ причинных осей $+3$ генератора $SU(2)$ (`N4 + SU(2)`) — смысловой слой, а не обязательный шаг алгебры.

3. Общий оператор мягкой грани имеет вид

   $$
   \alpha_{\mathrm{fs}}
   =
   \frac{\hat M^2\kappa(A\hat M+\kappa)}
        {A\hat M^4-\hat M\kappa^3-(1-\kappa^6)^{-1}}.
   $$

4. Подставляем $A=7$ и $(1-\kappa^6)^{-1}=8/7$:

   $$
   \alpha_{\mathrm{fs}}
   =
   \frac{\hat M^2\kappa(7\hat M+\kappa)}
        {7\hat M^4-\hat M\kappa^3-\frac87}.
   $$

   Умножаем числитель и знаменатель на $7$, чтобы убрать дробь в знаменателе:

   $$
   \alpha_{\mathrm{fs}}
   =
   \frac{7\hat M^2\kappa(7\hat M+\kappa)}
        {49\hat M^4-7\hat M\kappa^3-8}.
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

   При $\hat M=97$ получается формула из таблицы. Число $8$ здесь также не вставлено вручную: после очистки знаменателя оно возникает из $8/7=1/(1-\kappa^6)$.

5. При $\kappa=\sqrt2/2$ и $\kappa^3=\sqrt2/4$ каждая часть дроби является числом поля $\mathbb Q(\sqrt2)$. После рационализации (подробный пошаговый расчёт — в [решении `alpha-fs-q-sqrt2-reduction-text`](../solutions/alpha-fs-q-sqrt2-reduction-text.md)):

   $$
   \alpha_{\mathrm{fs}}^{-1}
   =
   \frac{17\,351\,739\,044-679\sqrt2}
        {131\,726+89\,441\,954\sqrt2}
   =137{,}03599918685\ldots,
   $$

   и двусторонние рациональные оценки $\sqrt2$ дают $\lfloor\alpha_{\mathrm{fs}}^{-1}\rfloor=137$.

**Граница доказательства.** Эти шаги закрывают алгебру внутри уже зафиксированного оператора $U_0$ soft face. Более ранний смысловой переход от голого holonomy-затвора $g$ к этому $U_0$-оператору в tracking-записях остаётся открытым (`Alpha_hop_ladder`, `Alpha_bridges`: «one hop from $g$ without $\alpha$ still OPEN»). Поэтому правильно говорить: *число не подогнано под CODATA и алгебраически выведено из $\hat M,\kappa$, но онтологический вывод самого $U_0$-оператора из одного лишь $g$ ещё не закрыт*. CODATA здесь — внешняя $\mathcal T$-проверка, а не входной параметр.

## Фальсифицируемость

Внутри зафиксированного $U_0$-оператора алгебраическое значение $\alpha_{\mathrm{fs}} = 0{,}0072973525638068415\ldots \in \mathbb{Q}(\sqrt{2})$ не содержит экспериментальных входных величин (`no_u_alpha = True`): уточнение экспериментального значения $\alpha_{\mathrm{fs}}^{-1}$ (атомная интерферометрия отдачи $\mathrm{Cs}/\mathrm{Rb}$ и $a_e$) за пределы $\pm 0{,}05\text{ ppb}$ напрямую проверяет точное алгебраическое предсказание $137{,}03599918685\ldots$ против дрейфа.
