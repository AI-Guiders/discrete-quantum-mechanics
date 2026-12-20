---
type: ExperimentPlan
title: "План NIST-QC-01: сверка безпараметрических формул квантовой химии со справочником NIST / CRC"
description: "Пре-регистрированный протокол сверки первых потенциалов ионизации IE_1 (Z=1..10), ковалентных радиусов 1–3 периодов, валентных углов гидридов и фазовых точек воды без подгоночных параметров."
status: stable
tags: [experiment-plan, doe, nist, chemistry, dft-benchmark, dqm]
domain: chemistry
sort: M->T
osn_kind: ExperimentPlan
verifies: "claims/node-screening-zeff-and-ionization.md"
study_design: "reference_table_benchmark"
run_parameters: "Z in [1..10] for IE_1; Z in [1,4..9,14..16] for r_cov; m_LP in {0,1,2} for hydrides; H2O phase points"
falsification: "Относительное расхождение свыше 2% по IE_1(1..10) или r_cov(1..3), либо отклонение углов гидридов более 1° при нулевых подгоночных параметрах."
file: "docs/ru/making-of/vol5-chemistry/ch02.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T21:50:00Z"
---

Протокол предусматривает прямую сверку замкнутых рациональных и $\mathbb{Q}(\sqrt{2},\sqrt{3})$-формул со справочными данными NIST / CRC без подгоночных параметров:

1. **Потенциалы ионизации $\mathrm{IE}_1(Z)$ ($Z = 1\dots 10$):** сравнение $\mathrm{IE}_1(\mathrm{He}) = \frac{71}{39}\mathrm{BE}_{\mathrm{H}}$ и $(Z_{\mathrm{eff}}(Z)/2)^2 \mathrm{BE}_{\mathrm{H}}$ со справочником NIST Atomic Spectra Database.
2. **Ковалентные радиусы и кратные связи:** сравнение $r_{\mathrm{cov}}^{(b)}(Z)$ ($Z \in \{1, 4\dots 9, 14\dots 16\}$, $b \in \{1, 3/2, 2, 3\}$) и углов гидридов $\mathrm{CH}_4, \mathrm{NH}_3, \mathrm{H}_2\mathrm{O}$ с рентгеноструктурными и спектроскопическими данными.
3. **Фазовые точки воды:** сравнение $T_{\mathrm{melt}}, T_{\mathrm{boil}}, T_{\mathrm{crit}}$ и $\Delta H_{\mathrm{vap}}, \Delta H_{\mathrm{fus}}$ со стандартными термодинамическими данными.
