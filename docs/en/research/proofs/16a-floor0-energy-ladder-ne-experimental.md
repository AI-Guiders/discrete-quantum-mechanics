# CE-M-04: полное квантование возбуждений по порогу 41 на сорте M

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Два внутренних регистра занятой ячейки (b = 1) и лестница энергии n_E = floor(|Phi| / 41)](../claims/16a-floor0-energy-ladder-ne.md)
    - **Proof kind:** `Computational`
    - **File:** [`docs/ru/making-of/vol1-construction/ch14.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol1-construction/ch14.md)
    - **Falsification:** Обнаружение на затворе дискретности устойчивого возбуждения с дробным квантом энергии 0 < n_E < 1 или ненулевого диссипативного сдвига при |Phi| <= 40 тиках.
    - **Run parameters:** `suite: Excitations_full_quantization; |Phi| in [0..256]`

В серии прогонов `Excitations_full_quantization` (suite `carrier`) подтверждены точная отсечка подпороговых флуктуаций при $|\Phi| \le 40$ ($n_E = 0$) и дискретная лестница $n_E = \lfloor |\Phi| / 41 \rfloor \in \mathbb{Z}_{\ge 0}$ при надпороговых сдвигах.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
