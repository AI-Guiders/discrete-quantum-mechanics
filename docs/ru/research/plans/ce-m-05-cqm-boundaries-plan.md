# План CE-M-05: проверка расхождений DQM и CQM на границах регистра

!!! info "Паспорт OKF / OSN"
    - **Тип:** `ExperimentPlan` (`ExperimentPlan`) · **Домен:** `model-theory` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Проверяет:** [Границы применимости непрерывной квантовой механики (CQM)](../claims/25a-cqm-applicability-hoare-triple.md)
    - **Файл:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Критерий фальсификации:** Сохранение линейного правила Борна |Psi|^2 без порога A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение закона ВКБ sqrt(2u) при u >> 1.
    - **Дизайн (DoE):** `computational_factorial_sweep`
    - **Параметры прогона:** `seed=VACUUM_BOIL, |Phi| in [0..256], rho_q <= 4096, u in [0.01..100]`

Протокол предусматривает три независимых вычислительных теста на масштабно-инвариантном автомате $O_2(3) \times \mathbb{Z}_{512}$:


1.  **Подпороговый транспорт:** подача импульсов $|\Phi| \in [0, 40]$ и фиксация числа срабатываний детектора $n_E$.
2.  **Кривая отклика детектора (`VACUUM_BOIL`):** варьирование амплитуды $A$ от порога $A_0$ до потолка $\rho_q = 4096$ с проверкой квадратичного участка $(A - A_0)^2$ и верхнего насыщения.
3.  **Барьерное затухание:** измерение коэффициента прохождения $\tau^N$ при $u \gg 1$ для различения $\ln(2u)$ и $\sqrt{2u}$.

## Доказательство (`Computational`): [CE-M-05: проверяемые расхождения DQM и CQM на границах регистра](../proofs/25a-cqm-applicability-hoare-triple-experimental.md)

*Источник:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Критерий фальсификации:* Сохранение линейного правила Борна |Psi|^2 без порога отсечки A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение корневого закона ВКБ sqrt(2u) при u >> 1.

*План эксперимента:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](ce-m-05-cqm-boundaries-plan.md)

*Параметры:* сид `VACUUM_BOIL` · параметры `|Phi| in [0..256], rho_q <= 4096, u in [0.01..100]`

1.  **Мёртвая зона ($|\Phi| \le 40$):** импульсы ниже порога $41$ проходят без срабатывания детектора ($n_E = 0$).
2.  **Пороговое правило Борна (`VACUUM_BOIL`):** вероятность срабатывания суперъячейки имеет нижний порог $A_0$ и верхнее насыщение при $\rho_q \to 4096$, выходя на параболу $(A - A_0)^2$ ($R^2 \approx 0{,}98$) на рабочем участке.
3.  **Высокий барьер ($u \gg 1$):** декремент на шаге следует $\operatorname{arccosh}(1 + u) \simeq \ln(2u)$ вместо $\sqrt{2u}$.

*[CQM]: Continuous Quantum Mechanics (непрерывная квантовая механика)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ВКБ]: Приближение Вентцеля–Крамерса–Бриллюэна
