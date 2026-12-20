# Эмпирическая сверка потенциалов ионизации IE_1 (Z = 1..10) с NIST

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `chemistry` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов](../claims/node-screening-zeff-and-ionization.md)
    - **Experiment Plan:** [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](../plans/nist-quantum-chemistry-benchmark-plan.md)
    - **Proof kind:** `Empirical`
    - **Uncertainty / agreement:** max |rel_err| = 0.80% (N), median <= 0.41%
    - **Dataset:** `NIST Atomic Spectra Database (IE_1, Z=1..10)`

| $Z$ | Элемент | $Z_{\mathrm{eff}}$ (формула) | $\mathrm{IE}_1$ (модель), эВ | $\mathrm{IE}_1$ (NIST), эВ | Ошибка |  |  |
| ---: | :--- | :--- | ---: | ---: | ---: | --- | --- |
| 1 | **H** | $1$ | $13.6057$ | $13.5984$ | $+0.05\%$ |  |  |
| 2 | **He** | $\sqrt{71/39}$ ($k=1$) | $24.7693$ | $24.5874$ | $+0.74\%$ |  |  |
| 3 | **Li** | $5/4 + 1/156$ | $5.3694$ | $5.3917$ | $-0.41\%$ |  |  |
| 4 | **Be** | $5/3 - 1/156$ | $9.3759$ | $9.3227$ | $+0.57\%$ |  |  |
| 5 | **B** | $25/16$ | $8.3043$ | $8.2980$ | $+0.08\%$ |  |  |
| 6 | **C** | $25/16 + 10/39$ | $11.2534$ | $11.2603$ | $-0.06\%$ |  |  |
| 7 | **N** | $25/16 + 20/39$ | $14.6498$ | $14.5341$ | $+0.80\%$ |  |  |
| 8 | **O** | $8 - | \square | = 2$ | $13.6057$ | $13.6181$ | $-0.09\%$ |  |  |
| 9 | **F** | $2 + 10/39$ | $17.3180$ | $17.4228$ | $-0.60\%$ |  |  |
| 10 | **Ne** | $2 + 20/39$ | $21.4775$ | $21.5645$ | $-0.40\%$ |  |  |

*[NIST]: National Institute of Standards and Technology
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
