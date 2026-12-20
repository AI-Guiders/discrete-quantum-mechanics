# План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC

!!! info "OKF / OSN Passport"
    - **Type:** `ExperimentPlan` (`ExperimentPlan`) · **Domain:** `chemistry` · **Sort:** `M->T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Verifies:** [Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов](../claims/node-screening-zeff-and-ionization.md)
    - **File:** [`docs/ru/making-of/vol5-chemistry/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol5-chemistry/ch02.md)
    - **Falsification:** Относительное расхождение свыше 2% по IE_1(1..10) или r_cov(1..3), либо отклонение углов гидридов более 1° при нулевых подгоночных параметрах.
    - **Study design (DoE):** `reference_table_benchmark`
    - **Run parameters:** `Z in [1..10] for IE_1; Z in [1,4..9,14..16] for r_cov; m_LP in {0,1,2} for hydrides; H2O phase points`

Протокол предусматривает прямую сверку замкнутых рациональных и $\mathbb{Q}(\sqrt{2},\sqrt{3})$-формул со справочными данными NIST / CRC без подгоночных параметров:

1.  **Потенциалы ионизации $\mathrm{IE}_1(Z)$ ($Z = 1\dots 10$):** сравнение $\mathrm{IE}_1(\mathrm{He}) = \frac{71}{39}\mathrm{BE}_{\mathrm{H}}$ и $(Z_{\mathrm{eff}}(Z)/2)^2 \mathrm{BE}_{\mathrm{H}}$ со справочником NIST Atomic Spectra Database.
2.  **Ковалентные радиусы и кратные связи:** сравнение $r_{\mathrm{cov}}^{(b)}(Z)$ ($Z \in \{1, 4\dots 9, 14\dots 16\}$, $b \in \{1, 3/2, 2, 3\}$) и углов гидридов $\mathrm{CH}_4, \mathrm{NH}_3, \mathrm{H}_2\mathrm{O}$ с рентгеноструктурными и спектроскопическими данными.
3.  **Фазовые точки воды:** сравнение $T_{\mathrm{melt}}, T_{\mathrm{boil}}, T_{\mathrm{crit}}$ и $\Delta H_{\mathrm{vap}}, \Delta H_{\mathrm{fus}}$ со стандартными термодинамическими данными.

## Proof (`Empirical`): [Эмпирическая сверка параметров молекулы H_2 с NIST](../proofs/hydrogen-molecule-dissociation-h2-empirical.md)

*Experiment Plan:* [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](nist-quantum-chemistry-benchmark-plan.md)

*Uncertainty / agreement:* R_e +0.94%, D_0 +1.28%

| Величина | Формула | Модель | Эксперимент (NIST) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $R_e(\mathrm{H}_2)$ | $\sqrt{2}\,a_0$ | $0{,}7484\text{ \AA}$ | $0{,}7414\text{ \AA}$ | $+0{,}94\%$ |
| $D_0(\mathrm{H}_2)$ | $\mathrm{BE}_{\mathrm{H}} / 3$ | $4{,}535\text{ эВ}$ | $4{,}478\text{ эВ}$ | $+1{,}28\%$ |

## Proof (`Empirical`): [Эмпирическая сверка потенциалов ионизации IE_1 (Z = 1..10) с NIST](../proofs/nist-ionization-benchmark-empirical.md)

*Experiment Plan:* [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](nist-quantum-chemistry-benchmark-plan.md)

*Uncertainty / agreement:* max |rel_err| = 0.80% (N), median <= 0.41%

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

## Proof (`Empirical`): [Эмпирическая сверка ковалентных радиусов и углов гидридов с NIST / CRC](../proofs/nist-radii-angles-water-empirical.md)

*Experiment Plan:* [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](nist-quantum-chemistry-benchmark-plan.md)

*Uncertainty / agreement:* r_cov <= 1.7%; angles <= 0.32 deg (H2O: +0.03 deg)

| Величина | Расчёт модели | Эксперимент (NIST / CRC) | Ошибка |
| :--- | :---: | :---: | :---: |
| $r_{\mathrm{cov}}(\mathrm{Be\dots F})$ ($Z=4\dots 9$) | $0.892,\ 0.835,\ 0.777,\ 0.720,\ 0.662,\ 0.604\text{ \AA}$ | $0.90,\ 0.84,\ 0.77,\ 0.715,\ 0.66,\ 0.60\text{ \AA}$ | $< 0.93\%$ |
| $r_{\mathrm{cov}}(\mathrm{Si, P, S})$ ($Z=14\dots 16$) | $1.123,\ 1.065,\ 1.007\text{ \AA}$ | $1.110,\ 1.070,\ 1.025\text{ \AA}$ | $0.47\text{--}1.7\%$ |
| Кратные связи $\mathrm{C=C},\ \mathrm{C=O},\ \mathrm{N\equiv N}$ | $1.346,\ 1.246,\ 1.079\text{ \AA}$ | $1.339,\ 1.235,\ 1.098\text{ \AA}$ | $0.53\text{--}1.67\%$ |
| Углы $\mathrm{CH}_4,\ \mathrm{NH}_3,\ \mathrm{H}_2\mathrm{O}$ | $109.47^\circ,\ 106.96^\circ,\ 104.48^\circ$ | $109.47^\circ,\ 107.28^\circ,\ 104.45^\circ$ | $0.00^\circ,\ -0.32^\circ,\ +0.03^\circ$ |

## Proof (`Empirical`): [Эмпирическая сверка фазовых точек воды с NIST / IAPWS](../proofs/nist-water-phase-diagram-empirical.md)

*Experiment Plan:* [План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC](nist-quantum-chemistry-benchmark-plan.md)

*Uncertainty / agreement:* T_melt +1.96%, T_boil -0.50%, T_crit -0.06%

| Величина | Формула | Модель | Эксперимент (NIST) | Ошибка |
| :--- | :--- | :---: | :---: | :---: |
| $\Delta H_{\mathrm{vap}}(\mathrm{H}_2\mathrm{O})$ | $2 N_A E_{\mathrm{HB}}$ | $41.67\text{ кДж/моль}$ | $40.66\text{ кДж/моль}$ ($373\text{ К}$) | $+2.5\%$ |
| $\Delta H_{\mathrm{fus}}(\mathrm{H}_2\mathrm{O})$ | $\frac{2}{7} N_A E_{\mathrm{HB}}$ | $5.954\text{ кДж/моль}$ | $6.008\text{ кДж/моль}$ ($273\text{ К}$) | $-0.90\%$ |
| $T_{\mathrm{melt}}$ | $T_{\mathrm{HB}} / 9$ | $278.5\text{ К}$ | $273.15\text{ К}$ | $+1.96\%$ |
| $T_{\mathrm{boil}}$ | $\frac{4}{27}\,T_{\mathrm{HB}}$ | $371.3\text{ К}$ | $373.15\text{ К}$ | $-0.50\%$ |
| $T_{\mathrm{crit}}$ | $\frac{8}{31}\,T_{\mathrm{HB}}$ | $646.7\text{ К}$ | $647.1\text{ К}$ | $-0.06\%$ |

*[NIST]: National Institute of Standards and Technology
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
