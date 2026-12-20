# Метод функционала плотности (DFT Кон–Шэма)

!!! info "OKF / OSN Passport"
    - **Type:** `Theory` (`Theory`) · **Domain:** `chemistry` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Wikidata / References:** [теория функционала плотности (`Q1048589`)](https://www.wikidata.org/wiki/Q1048589) · [nLab](<https://ncatlab.org/nlab/show/density functional theory>)
    - **Precondition `{P}`:** Непрерывное R^3, базисы орбиталей и параметризованный обменно-корреляционный функционал E_xc[rho] вдали от сильных корреляций и перебросов ветви
    - **Postcondition `{Q}`:** Вариационные энергии и геометрии молекул в пределах калибровки функционала; в DQM заменяется безызъянной операторной химией на O_2(3) x Z/512Z

## Prerequisites

- [Continuous Quantum Mechanics (CQM): эффективная предельная теория](cqm.md)
- [Поузловое экранирование Z_eff и первые потенциалы ионизации первых двух периодов](../claims/node-screening-zeff-and-ionization.md)
- [Ковалентные радиусы первых трёх периодов и кратных связей](../claims/covalent-radii-periods-1-to-3.md)
- [Билинейные операторы многочастичного окружения](../claims/multibody-holonomy-bilinear-operators.md)
- [Открытие каталитических ворот в инкапсулированном 3D-автомате](../claims/encapsulated-3d-catalytic-gate.md)

Метод функционала плотности Кон–Шэма (DFT) — стандартная континуальная аппроксимация многоэлектронной химии в сорте $\mathcal{T}$, прячущая многочастичную геометрию в эмпирический функционал $E_{\mathrm{xc}}[\rho]$.


В [DQM](dqm.md "") роль этого сектора полностью закрывается без $E_{\mathrm{xc}}[\rho]$ и без подгоночных параметров через аналитические инварианты сфер ГЦК ($Z_{\mathrm{eff}}$, $r_{\mathrm{cov}}$, углы гидридов), точные билинейные операторы окружения ($\zeta_{\mathrm{real}}, \zeta_{\mathrm{imag}}$) и 3D-автомат катализа (см. публикацию [Квантовая химия без DFT](../publications/quantum-chemistry-without-dft-paper.md "")).

*[CQM]: Continuous Quantum Mechanics
*[DFT]: Density Functional Theory
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
