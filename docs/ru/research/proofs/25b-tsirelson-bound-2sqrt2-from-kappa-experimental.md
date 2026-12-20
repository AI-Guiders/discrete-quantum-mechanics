# CE-M-05: проверка лестницы Белла–Цирельсона на сиде VACUUM_BOIL

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Геометрическая лестница Белла–Цирельсона (sqrt(2), 2, 2 sqrt(2)) из kappa](../claims/25b-tsirelson-bound-2sqrt2-from-kappa.md)
    - **План эксперимента:** [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)
    - **Вид доказательства:** `Computational`
    - **Файл:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Сид / старт:** `VACUUM_BOIL`
    - **Параметры прогона:** `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) на осях граней $\square_6$ и вершин $V_{12}$ кубооктаэдра $O_2(3)$ подтверждена трёхступенчатая лестница: $S_{\mathrm{prod}} = \sqrt{2} \to S_{\mathrm{LHV}} = 2 \to S_{\mathrm{QM}} = 4\kappa = 2\sqrt{2}$ (`PASS`).

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
