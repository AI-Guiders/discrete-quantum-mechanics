# CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 против IV = 7 и горлышко 256

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `cosmology` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2](../claims/23a-iv263-t2-86-vortex-plaquettes.md)
    - **Experiment Plan:** [План CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 и контроль хиральности](../plans/ce-c-01-iv263-3d-plan.md)
    - **Proof kind:** `Computational`
    - **File:** [`docs/ru/making-of/vol3-cosmology/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol3-cosmology/ch06.md)
    - **Falsification:** Рождение ненулевого топологического заряда b = 1 из однородного сдвига без стыка K_3, необращение знака sum n при инверсии хиральности 263 -> 7, либо разрушение горлышка tau_neck = 256 на кубах 36^3..60^3.
    - **Seed / start:** `IV(3) = 263 (control IV = 7)`
    - **Run parameters:** `grid in {36^3, 48^3, 54^3, 60^3}, center_class=11, t in [0..512]`

1.  **CE-C-01 (контроль хиральности $\mathrm{IV} = 263$ vs $\mathrm{IV} = 7$):** инверсия старшего бита $b_{\mathrm{chir}}: 1 \mapsto 0$ обращает знак суммарного топологического заряда $\sum n$, а на $t = 2$ рождается ровно $86$ вихревых плакетов.
2.  **CE-C-04 (инвариантность объёма $36^3, 48^3, 54^3, 60^3$):** при фиксированном фазовом классе центра `11` траектория до $\tau = 512$ побитово идентична и проходит через полупериодное горлышко $\tau_{\mathrm{neck}} = 256$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
