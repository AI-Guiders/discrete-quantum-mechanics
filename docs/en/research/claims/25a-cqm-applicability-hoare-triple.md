# Границы применимости непрерывной квантовой механики (CQM)

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `model-theory` · **Sort:** `M->T` · **Status:** `stable` · **DAG order:** `129/136` · **Language:** `ru-RU`

## Prerequisites

- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Лемма: подавление квантового давления Бома O(eta * chi) при длинных волнах](19-bohm-pressure-lemma.md)
- [Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](19b-ginzburg-landau-and-nlse.md)
- [Регулярное решёточное туннелирование cosh(kappa_tun * h_L) - 1 = u](lattice-tunneling-arccosh.md)
- [Пороговое происхождение правила Борна на 13 фазовых классах вакуума](threshold-born-rule.md)

## Утверждение

Непрерывная квантовая механика (НКМ / CQM) является асимптотически точной эффективной теорией в наблюдаемом сорте $\mathcal{T}$ ровно внутри области применимости (тройки Хоара $\{P\}\,\mathrm{CQM}\,\{Q\}$):


$$
P_{\mathrm{CQM}} \;\equiv\; \Bigl(\chi = \bigl(\tfrac{\Delta x}{\lambda}\bigr)^2 \ll 1\Bigr) \;\land\; \bigl(|\Phi| \ge 41\bigr) \;\land\; \bigl(\rho_q \ll K_P^2 = 4096\bigr) \;\land\; \bigl(N \gg 1\text{ в }\mathcal{B}_N\bigr).
$$


Нарушение любого из этих условий выводит динамику за границы CQM по четырём проверяемым каналам:


1.  при $|\Phi| \le 40$ ($n_E = 0$, [11c](11c-a8-heisenberg-deadband-41.md "")) включается бездиссипативная мёртвая зона без срабатывания детектора;
2.  при $\rho_q \to 4096$ ([11a](11a-a7-density-ceiling.md "")) наступает верхнее насыщение Бекенштейна–Паули и отклонение от линейного правила Борна;
3.  при высоких барьерах ($u \gg 1$, [решёточное туннелирование](lattice-tunneling-arccosh.md "")) корневой закон ВКБ $\sqrt{2u}$ сменяется логарифмическим $\ln(2u)$ на одном шаге;
4.  при $\chi \to 1$ ([19](19-bohm-pressure-lemma.md "")) гладкое приближение Шрёдингера–Навье–Стокса теряет силу и вступают в действие решёточные барьеры сорта $\mathcal{M}$.

## Experiment Plan (`ExperimentPlan`): [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Falsification:* Сохранение линейного правила Борна |Psi|^2 без порога A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение закона ВКБ sqrt(2u) при u >> 1.

*Study design (DoE):* `computational_factorial_sweep`

*Parameters:* parameters `seed=VACUUM_BOIL, |Phi| in [0..256], rho_q <= 4096, u in [0.01..100]`

Протокол предусматривает три независимых вычислительных теста на масштабно-инвариантном автомате $O_2(3) \times \mathbb{Z}_{512}$:


1.  **Подпороговый транспорт:** подача импульсов $|\Phi| \in [0, 40]$ и фиксация числа срабатываний детектора $n_E$.
2.  **Кривая отклика детектора (`VACUUM_BOIL`):** варьирование амплитуды $A$ от порога $A_0$ до потолка $\rho_q = 4096$ с проверкой квадратичного участка $(A - A_0)^2$ и верхнего насыщения.
3.  **Барьерное затухание:** измерение коэффициента прохождения $\tau^N$ при $u \gg 1$ для различения $\ln(2u)$ и $\sqrt{2u}$.

## Proof (`Computational`): [CE-M-05: проверяемые расхождения DQM и CQM на границах регистра](../proofs/25a-cqm-applicability-hoare-triple-experimental.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Falsification:* Сохранение линейного правила Борна |Psi|^2 без порога отсечки A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение корневого закона ВКБ sqrt(2u) при u >> 1.

*Experiment Plan:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)

*Parameters:* seed `VACUUM_BOIL` · parameters `|Phi| in [0..256], rho_q <= 4096, u in [0.01..100]`

1.  **Мёртвая зона ($|\Phi| \le 40$):** импульсы ниже порога $41$ проходят без срабатывания детектора ($n_E = 0$).
2.  **Пороговое правило Борна (`VACUUM_BOIL`):** вероятность срабатывания суперъячейки имеет нижний порог $A_0$ и верхнее насыщение при $\rho_q \to 4096$, выходя на параболу $(A - A_0)^2$ ($R^2 \approx 0{,}98$) на рабочем участке.
3.  **Высокий барьер ($u \gg 1$):** декремент на шаге следует $\operatorname{arccosh}(1 + u) \simeq \ln(2u)$ вместо $\sqrt{2u}$.

## Proof (`Text`): [Вывод границ применимости CQM из порогов регистра и длинноволнового предела](../proofs/25a-cqm-applicability-hoare-triple-text.md)

*Source:* [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

Внутри области $P_{\mathrm{CQM}}$ выполняются одновременно четыре условия сходимости дискретной динамики к линейной непрерывной квантовой механике:


1.  условие $\chi = (\Delta x / \lambda)^2 \ll 1$ подавляет квантовое давление Бома ([19](../claims/19-bohm-pressure-lemma.md "")) и старшие разностные производные, оставляя в ведущем порядке гладкое уравнение Шрёдингера–Гинзбурга–Ландау ([19b](../claims/19b-ginzburg-landau-and-nlse.md "")) и стандартный интеграл ВКБ при $u \ll 1$ ([решёточное туннелирование](../claims/lattice-tunneling-arccosh.md ""));
2.  условие $|\Phi| \ge 41$ ($n_E \ge 1$, [11c](../claims/11c-a8-heisenberg-deadband-41.md "")) выводит систему за пределы подпороговой бездиссипативной мёртвой зоны, где детектор не срабатывает ($n_E = 0$);
3.  условие $\rho_q \ll K_P^2 = 4096$ ([11a](../claims/11a-a7-density-ceiling.md "")) обеспечивает линейность фазового вращателя и квадратичную аппроксимацию правила Борна $(A - A_0)^2$ до наступления насыщения Бекенштейна–Паули;
4.  крупномасштабное осреднение прибором $\mathcal{B}_N$ ($N \gg 1$) скрывает тактовую скорость $c_0 = \sqrt{2}\,c$ за изотропным конусом $c$ ([18c](../claims/18c-two-speeds-c0-and-c.md "")).


При выходе за любой из этих четырёх пределов линейный континуальный формализм CQM нарушается, уступая место дискретной механике сорта $\mathcal{M}$.

## Dependents

- [2026-12-20: Макропредел, законы сохранения и границы применимости CQM](../diary/2026-12-20-09-macro-limit-bohm-and-cqm-boundaries.md)
- [Continuous Quantum Mechanics (CQM): эффективная предельная теория](../theories/cqm.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Continuous Quantum Mechanics (непрерывная квантовая механика)
*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ВКБ]: Приближение Вентцеля–Крамерса–Бриллюэна
*[НКМ]: Непрерывная квантовая механика
