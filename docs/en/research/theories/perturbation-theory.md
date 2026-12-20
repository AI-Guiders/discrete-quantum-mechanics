# Теория возмущений (квантовая механика)

!!! info "OKF / OSN Passport"
    - **Type:** `Theory` (`Theory`) · **Domain:** `quantum-dynamics` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Wikidata / References:** [Стационарная теория возмущений в квантовой механике (`Q911364`)](https://www.wikidata.org/wiki/Q911364) · [MathWorld](https://mathworld.wolfram.com/PerturbationTheory.html)
    - **Precondition `{P}`:** Малые возмущения выше порога 41, однородный режим без смены топологической ветви (q_e = 0)
    - **Postcondition `{Q}`:** Разложение по степеням малого параметра; на дискретном носителе M ряд обрывается на 2-м порядке (N_pert^3 = 0) при n_max <= 6

## Prerequisites

- [Continuous Quantum Mechanics (CQM): эффективная предельная теория](cqm.md)
- [Ограниченный спектр оператора энергии в 6 квадратах](../claims/energy-operator-spectrum-0-to-6-squares.md)
- [Матричный комплекс когомологий де Рама и обращение нильпотентных матриц](../claims/26g-de-rham-cohomology-and-nilpotent-inversion.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](../claims/11c-a8-heisenberg-deadband-41.md)

В континуальной [CQM](cqm.md "") теория возмущений строит бесконечные (часто асимптотические и расходящиеся) ряды. В [DQM](dqm.md "") соответствующие разложения строго конечны:


-  подпороговые возмущения ($|\Phi| < 41$) дают нуль квантов ($11c$);
-  энергетический порядок на ячейке ограничен сверху $n_{\max} = \lfloor 256/41 \rfloor = 6 = |\square(3)|$;
-  для иерархического оператора наводки по $d = 3$ слоям ($N_{\mathrm{pert}}^3 = 0$) ряд Неймана обрывается точно на втором порядке: $(I + N_{\mathrm{pert}})^{-1} = I - N_{\mathrm{pert}} + N_{\mathrm{pert}}^2$ ($26g$).

*[CQM]: Continuous Quantum Mechanics
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
