# Доказательство порога дискретности 41 и мёртвой зоны Гейзенберга A8

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](../claims/11c-a8-heisenberg-deadband-41.md)
    - **Proof kind:** `Text`
    - **File:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Происхождение числа $533$ и порога $41$:** в $d = 3$ полный однотактовый бюджет складывается из мощности фазового кольца $N_{\mathrm{ring}} = 512$ ([04a](../claims/04a-z512-phase-ring.md "")), числа узлов локального ядра $N_\varphi(3) = 1 + 12 = 13$ ([определение $O_2(3)$](../definitions/cuboctahedron-o2-3.md "")) и числа октантов плотного заполнения $2^3 = 8$:
   
       $$
       512 + 13 + 8 = 533 = 13 \times 41.
       $$
   
       Равномерное распределение этого бюджета по $N_\varphi(3) = 13$ узлам ядра $B_1(3)$ даёт точный целочисленный квант порога $\Delta\varphi_{\mathrm{disc}}(3) = 533 / 13 = 41$ тик.
2.  **Действие затвора дискретности:** пусть $\Phi_0 \in (-256, 256]$ — свёрнутый фазовый импульс шага. Затвор дискретности определяет число пороговых квантов $\widehat{n}_E := \lfloor |\Phi_0| / 41 \rfloor$ и выходной сдвиг:
   
       $$
       \Phi = \mathbf{1}_{\widehat{n}_E \ge 1} \cdot \Phi_0.
       $$
   
   -  При $|\Phi_0| < 41$ имеем $\widehat{n}_E = 0$, откуда $\Phi = 0$: подпороговые флуктуации не вызывают сдвига фазы на кольце (бездиссипативная мёртвая зона).
   -  При $|\Phi_0| \ge 41$ имеем $\widehat{n}_E \ge 1$, откуда $\Phi = \Phi_0$, что переводит узел в линейный надпороговый режим эволюции.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
