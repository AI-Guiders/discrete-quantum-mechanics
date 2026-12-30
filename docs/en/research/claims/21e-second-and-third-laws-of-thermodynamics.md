# Второе и третье начала термодинамики при обратимой микродинамике

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `stable` · **DAG order:** `63/199` · **Language:** `ru-RU`

## Prerequisites

- [Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](09a-a5-vacuum-floor.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Сохранение информации, периодичность и возврат Пуанкаре](13-bijection-and-poincare-recurrence.md)
- [Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)

## Утверждение

1.  **Второе начало термодинамики:** несмотря на строгую обратимость биективного шага $g$ в сорте $\mathcal{M}$ ([13](13-bijection-and-poincare-recurrence.md)) без потери микроинформации, фазовое перемешивание $A_6$ ([11b](11b-a6-pauli-ceiling-mixing.md)) и неинъективность оператора макроизмерения $\mathcal{B}_N$ ([14](14-measurement-commutativity-bn.md)) переводят мелкомасштабные фазовые корреляции в ненаблюдаемые в $\mathcal{T}$ степени свободы, так что макроскопическая энтропия изолированной системы не убывает:
    
    $$
    \Delta S_{\mathcal{T}} \ge 0.
    $$

2.  **Третье начало термодинамики (теорема Нернста–Планка):** при стремлении температуры к нулю ($T \to 0$) все надпороговые возбуждения вымерзают ниже затвора дискретности $|\Phi_0| < 41$ ([11c](11c-a8-heisenberg-deadband-41.md)), оставляя единственный осциллирующий вакуумный фон $\mu_{\mathrm{vac}} = 1$ ([04b](04b-vacuum-quantum-mu-vac.md), [09a](09a-a5-vacuum-floor.md)), так что равновесная макроэнтропия стремится к конечному пределу, не зависящему от внешних параметров (в нормировке Планка $S_{\mathcal{T}} \to 0$).

## Proof (`Text`): [Вывод второго и третьего начал термодинамики из B_N, A_6 и порога 41](../proofs/21e-second-and-third-laws-of-thermodynamics-text.md)

*Source:* [`book/sources/chapters/02-axioms/sec-thermo-micro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/02-axioms/sec-thermo-micro.tex)

1.  По [13](../claims/13-bijection-and-poincare-recurrence.md) закон эволюции $g$ в сорте $\mathcal{M}$ является биекцией на конечном пространстве конфигураций, поэтому микроскопическая энтропия (логарифм числа различимых микросостояний) в $\mathcal{M}$ не убывает и не растёт при точном знании микросостояния. Однако при фазовом перемешивании $A_6$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md)) упорядоченные начальные фазы распределяются по $512$ состояниям кольца $\mathbb{Z}_{512}$, а оператор макроизмерения $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md)) не инъективен и усредняет мелкомасштабные моды в конечной окрестности. Число микросостояний в $\mathcal{M}$, совместимых с наблюдаемым макросостоянием в $\mathcal{T}$, увеличивается, откуда в $\mathcal{T}$ выполняется второе начало:
    
    $$
    \Delta S_{\mathcal{T}} \ge 0.
    $$

2.  При стремлении температуры к нулю ($T \to 0$) тепловые возбуждения с амплитудой выше затвора дискретности $|\Phi_0| \ge 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md)) релаксируют и исчезают, оставляя все узлы в подпороговой области $|\Phi_0| < 41$ с единственным невырожденным вакуумным полом $\mu_{\mathrm{vac}} = 1$ ([04b](../claims/04b-vacuum-quantum-mu-vac.md), [09a](../claims/09a-a5-vacuum-floor.md)). Поскольку число доступных макросостояний перестаёт зависеть от внешних параметров, макроэнтропия $S_{\mathcal{T}}$ стремится к конечному пределу (третье начало Нернста–Планка).

## Dependents

- [Дискретные изопроцессы на M, полиномиальные идеалы и мост к Ходжу и Фробениусу](../next-steps/discrete-isoprocesses-ideals-and-hodge-bridge.md)
- [Классическая термодинамика и статистическая физика](../theories/classical-thermodynamics.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Directed Acyclic Graph
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
