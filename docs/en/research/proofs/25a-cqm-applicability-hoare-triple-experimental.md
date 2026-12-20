# CE-M-05: проверяемые расхождения DQM и CQM на границах регистра

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `model-theory` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Границы применимости непрерывной квантовой механики (CQM)](../claims/25a-cqm-applicability-hoare-triple.md)
    - **Experiment Plan:** [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)
    - **Proof kind:** `Computational`
    - **File:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Falsification:** Сохранение линейного правила Борна |Psi|^2 без порога отсечки A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение корневого закона ВКБ sqrt(2u) при u >> 1.
    - **Seed / start:** `VACUUM_BOIL`
    - **Run parameters:** `|Phi| in [0..256], rho_q <= 4096, u in [0.01..100]`

1.  **Мёртвая зона ($|\Phi| \le 40$):** импульсы ниже порога $41$ проходят без срабатывания детектора ($n_E = 0$).
2.  **Пороговое правило Борна (`VACUUM_BOIL`):** вероятность срабатывания суперъячейки имеет нижний порог $A_0$ и верхнее насыщение при $\rho_q \to 4096$, выходя на параболу $(A - A_0)^2$ ($R^2 \approx 0{,}98$) на рабочем участке.
3.  **Высокий барьер ($u \gg 1$):** декремент на шаге следует $\operatorname{arccosh}(1 + u) \simeq \ln(2u)$ вместо $\sqrt{2u}$.

*[CQM]: Continuous Quantum Mechanics (непрерывная квантовая механика)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ВКБ]: Приближение Вентцеля–Крамерса–Бриллюэна
