# Вывод второго и третьего начал термодинамики из B_N, A_6 и порога 41

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Второе и третье начала термодинамики при обратимой микродинамике](../claims/21e-second-and-third-laws-of-thermodynamics.md)
    - **Proof kind:** `Text`
    - **File:** [`book/sources/chapters/02-axioms/sec-thermo-micro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/02-axioms/sec-thermo-micro.tex)

1.  По [13](../claims/13-bijection-and-poincare-recurrence.md "") закон эволюции $g$ в сорте $\mathcal{M}$ является биекцией на конечном пространстве конфигураций, поэтому микроскопическая энтропия (логарифм числа различимых микросостояний) в $\mathcal{M}$ не убывает и не растёт при точном знании микросостояния. Однако при фазовом перемешивании $A_6$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md "")) упорядоченные начальные фазы распределяются по $512$ состояниям кольца $\mathbb{Z}_{512}$, а оператор макроизмерения $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md "")) не инъективен и усредняет мелкомасштабные моды в конечной окрестности. Число микросостояний в $\mathcal{M}$, совместимых с наблюдаемым макросостоянием в $\mathcal{T}$, увеличивается, откуда в $\mathcal{T}$ выполняется второе начало:
   
       $$
       \Delta S_{\mathcal{T}} \ge 0.
       $$
2.  При стремлении температуры к нулю ($T \to 0$) тепловые возбуждения с амплитудой выше затвора дискретности $|\Phi_0| \ge 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) релаксируют и исчезают, оставляя все узлы в подпороговой области $|\Phi_0| < 41$ с единственным невырожденным вакуумным полом $\mu_{\mathrm{vac}} = 1$ ([04b](../claims/04b-vacuum-quantum-mu-vac.md ""), [09a](../claims/09a-a5-vacuum-floor.md "")). Поскольку число доступных макросостояний перестаёт зависеть от внешних параметров, макроэнтропия $S_{\mathcal{T}}$ стремится к конечному пределу (третье начало Нернста–Планка).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
