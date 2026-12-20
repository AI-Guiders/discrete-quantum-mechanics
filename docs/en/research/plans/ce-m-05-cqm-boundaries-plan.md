# План CE-M-05: проверка расхождений DQM и CQM на границах регистра

!!! info "OKF / OSN Passport"
    - **Type:** `ExperimentPlan` (`ExperimentPlan`) · **Domain:** `model-theory` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Verifies:** [Границы применимости непрерывной квантовой механики (CQM)](../claims/25a-cqm-applicability-hoare-triple.md)
    - **File:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Falsification:** Сохранение линейного правила Борна |Psi|^2 без порога A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение закона ВКБ sqrt(2u) при u >> 1.
    - **Study design (DoE):** `computational_factorial_sweep`
    - **Run parameters:** `seed=VACUUM_BOIL, |Phi| in [0..256], rho_q <= 4096, u in [0.01..100]`

Протокол предусматривает три независимых вычислительных теста на масштабно-инвариантном автомате $O_2(3) \times \mathbb{Z}_{512}$:


1.  **Подпороговый транспорт:** подача импульсов $|\Phi| \in [0, 40]$ и фиксация числа срабатываний детектора $n_E$.
2.  **Кривая отклика детектора (`VACUUM_BOIL`):** варьирование амплитуды $A$ от порога $A_0$ до потолка $\rho_q = 4096$ с проверкой квадратичного участка $(A - A_0)^2$ и верхнего насыщения.
3.  **Барьерное затухание:** измерение коэффициента прохождения $\tau^N$ при $u \gg 1$ для различения $\ln(2u)$ и $\sqrt{2u}$.

## Proof (`Computational`): [CE-M-05: проверяемые расхождения DQM и CQM на границах регистра](../proofs/25a-cqm-applicability-hoare-triple-experimental.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Falsification:* Сохранение линейного правила Борна |Psi|^2 без порога отсечки A_0 и без верхнего насыщения при rho_q -> 4096, либо сохранение корневого закона ВКБ sqrt(2u) при u >> 1.

*Experiment Plan:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](ce-m-05-cqm-boundaries-plan.md)

*Parameters:* seed `VACUUM_BOIL` · parameters `|Phi| in [0..256], rho_q <= 4096, u in [0.01..100]`

1.  **Мёртвая зона ($|\Phi| \le 40$):** импульсы ниже порога $41$ проходят без срабатывания детектора ($n_E = 0$).
2.  **Пороговое правило Борна (`VACUUM_BOIL`):** вероятность срабатывания суперъячейки имеет нижний порог $A_0$ и верхнее насыщение при $\rho_q \to 4096$, выходя на параболу $(A - A_0)^2$ ($R^2 \approx 0{,}98$) на рабочем участке.
3.  **Высокий барьер ($u \gg 1$):** декремент на шаге следует $\operatorname{arccosh}(1 + u) \simeq \ln(2u)$ вместо $\sqrt{2u}$.

## Proof (`Computational`): [CE-M-05: проверка лестницы Белла–Цирельсона на сиде VACUUM_BOIL](../proofs/25b-tsirelson-bound-2sqrt2-from-kappa-experimental.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Experiment Plan:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](ce-m-05-cqm-boundaries-plan.md)

*Parameters:* seed `VACUUM_BOIL` · parameters `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) на осях граней $\square_6$ и вершин $V_{12}$ кубооктаэдра $O_2(3)$ подтверждена трёхступенчатая лестница: $S_{\mathrm{prod}} = \sqrt{2} \to S_{\mathrm{LHV}} = 2 \to S_{\mathrm{QM}} = 4\kappa = 2\sqrt{2}$ (`PASS`).

## Proof (`Computational`): [CE-M-05: проверка эффекта Ааронова–Бома для 1e и 2e на сиде VACUUM_BOIL](../proofs/aharonov-bohm-cooper-pair-experimental.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Experiment Plan:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](ce-m-05-cqm-boundaries-plan.md)

*Parameters:* seed `VACUUM_BOIL` · parameters `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждены кривые Ааронова–Бома:


-  одиночный заряд $1e$: $I(0) = I(512) = 52$, $I(256) = 0$;
-  куперовская пара $2e$: $I(128) = 0$, $I(256) = 52$ (`PASS`).

## Proof (`Computational`): [CE-M-05: воспроизведение двухщелевой интерференции на сиде VACUUM_BOIL](../proofs/double-slit-interference-threshold-experimental.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Experiment Plan:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](ce-m-05-cqm-boundaries-plan.md)

*Parameters:* seed `VACUUM_BOIL` · parameters `python verify_principles.py --suite qm`

На каноническом $3\mathrm{D}$-сиде `VACUUM_BOIL` (`python verify_principles.py --suite qm`, табл. `exp-ce-m-05`):


-  **Пороговый режим:** $I_1^{\mathrm{th}} = I_2^{\mathrm{th}} = 0$, $I_{12}^{\mathrm{th}} = 2116$ (`PASS`);
-  **Дифракционный режим:** $I_1^{\mathrm{diff}} = 1849$, $I_{12}^{(0)} = 4096$, $I_{12}^{(\pi)} = 0$ (`PASS`);
-  **Пробник пути:** подпороговый пробник ($< 41$ тик) сохраняет полосы, надпороговый детектор пути гасит пик (`PASS`).

## Proof (`Computational`): [CE-M-05: побитовая инвариантность траекторий на 5 этажах масштаба K](../proofs/scale-invariance-vacuum-boil-experimental.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Experiment Plan:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](ce-m-05-cqm-boundaries-plan.md)

*Parameters:* seed `VACUUM_BOIL` · parameters `python verify_principles.py --suite qm; K in [1, 8.97e26]`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждено побитовое совпадение траекторий автомата $\mathbb{Z}_{512}[i]^2$ и равенство $s_{\mathrm{floor}}(K) = s_0$ на всех пяти этажах масштаба (`planck`, `star_2`, `compton`, `bohr`, `lyman`) при $K \in [1,\, 8{,}97 \times 10^{26}]$ (`PASS`).

## Proof (`Computational`): [CE-M-05: проверка опыта Штерна–Герлаха и двойного накрытия SU(2)](../proofs/stern-gerlach-su2-experimental.md)

*Source:* [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)

*Experiment Plan:* [План CE-M-05: проверка расхождений DQM и CQM на границах регистра](ce-m-05-cqm-boundaries-plan.md)

*Parameters:* seed `VACUUM_BOIL` · parameters `python verify_principles.py --suite qm`

В сьюте `qm` (`python verify_principles.py --suite qm`) подтверждены двухканальное расщепление $\pm p_{\mathrm{floor}}(K)$ ($p_{\mathrm{floor}}(K)\,h_L(K) = s_0$) и спинорное двойное накрытие: $|\psi(2\pi) + \psi| < 10^{-7}$, $|\psi(4\pi) - \psi| < 2 \times 10^{-7}$ (`PASS`).

*[CQM]: Continuous Quantum Mechanics
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
