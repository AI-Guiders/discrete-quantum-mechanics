# Вывод четырёх режимов нелинейной упругости на Z/512Z

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `condensed-matter` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Четыре режима нелинейной упругости на фазовом кольце Z/512Z](../claims/nonlinear-elasticity-four-regimes.md)
    - **Proof kind:** `Text`
    - **File:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

На фазовом кольце $\mathbb{Z}/512\mathbb{Z}$ с порогом $\Delta\varphi_{\mathrm{disc}} = 41$, четвертью $Q_\square = 128$ и полупериодом $\Phi_{\mathrm{Pauli}} = 256$:


1.  при $0 \le d\varphi \le 40$ сдвиг ниже порога $41$, поэтому внутреннее трение и скачок ветви равны нулю, а сила линейна по $d\varphi$;
2.  при $41 \le d\varphi \le 128$ активируется внутреннее трение и $S(d\varphi)$ возрастает до максимума $S(128) = 128$ ($C(128) = 0$);
3.  при $128 < d\varphi < 256$ имеем $C(d\varphi) < 0$ и $S(d\varphi) = 256 - d\varphi$ убывает с наклоном $-1$;
4.  при $d\varphi = 256$ сила $S(256) = 0$, а при $d\varphi = 257$ сдвинутое деление на $512$ даёт скачок ветви $q_e = +1$.
