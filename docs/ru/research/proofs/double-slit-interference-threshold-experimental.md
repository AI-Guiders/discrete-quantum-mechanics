# CE-M-05: воспроизведение двухщелевой интерференции на сиде VACUUM_BOIL

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Двухщелевая интерференция в пороговом и дифракционном режимах](../claims/double-slit-interference-threshold.md)
    - **План эксперимента:** [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](../plans/ce-m-05-cqm-boundaries-plan.md)
    - **Вид доказательства:** `Computational`
    - **Файл:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Сид / старт:** `VACUUM_BOIL`
    - **Параметры прогона:** `python verify_principles.py --suite qm`

На каноническом $3\mathrm{D}$-сиде `VACUUM_BOIL` (`python verify_principles.py --suite qm`, табл. `exp-ce-m-05`):


-  **Пороговый режим:** $I_1^{\mathrm{th}} = I_2^{\mathrm{th}} = 0$, $I_{12}^{\mathrm{th}} = 2116$ (`PASS`);
-  **Дифракционный режим:** $I_1^{\mathrm{diff}} = 1849$, $I_{12}^{(0)} = 4096$, $I_{12}^{(\pi)} = 0$ (`PASS`);
-  **Пробник пути:** подпороговый пробник ($< 41$ тик) сохраняет полосы, надпороговый детектор пути гасит пик (`PASS`).

*[CQM]: Непрерывная квантовая механика (Continuous Quantum Mechanics)
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
