# Вывод неупругого трения и пика прочности 128

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `condensed-matter` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Неупругое внутреннее трение и предел прочности Q_□ = 128](../claims/inelastic-friction-and-uts-peak-128.md)
    - **Proof kind:** `Text`
    - **File:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

1.  При $d\varphi = 41 = \Delta\varphi_{\mathrm{disc}}$ открывается пороговый канал диссипации ($\eta_{\mathrm{int}}(41) = 41$).
2.  Из $\ell_1$-тождества $|C(d\varphi)| + |S(d\varphi)| = 128$ ([04c](../claims/04c-square-face-l1-identity.md "")) следует $F_{\mathrm{el}}(1, d\varphi) = S(d\varphi) \le 128$ для всех точек кольца $\mathbb{Z}/512\mathbb{Z}$, причём максимум $S(128) = 128$ достигается ровно при $C(128) = 0$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
