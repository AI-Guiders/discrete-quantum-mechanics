---
type: Claim
title: Голономное гало вакуума и отношение Omega_halo / Omega_b = 16/3
description: "Отношение канальной ёмкости 16-модового ореола голономии к 3D-ядру при A_coh = 139 равно 2|triangle|/d = 16/3."
tags:
  - claim
  - hypothesis
  - cosmology
  - halo
  - vacuum-holonomy
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:50:00Z"
status: draft
domain: cosmology
sort: "M->T"
osn_kind: Hypothesis
depends_on:
  - claims/no-sterile-dark-matter-particles.md
  - claims/20a-gravity-elastic-regge-einstein.md
  - claims/22e-coherent-barrier-collapse-139.md
language: ru-RU
---

При $A_{\mathrm{coh}} = 139$ ([схлопывание барьера](../claims/22e-coherent-barrier-collapse-139.md)) чистая вакуумная ячейка испытывает ускорение за счёт снижения импеданса, а отношение канальной ёмкости кубооктаэдрального ореола голономии $W_{\mathrm{halo}} = 2|\triangle|\,Q_\square = 2048$ к ёмкости $3\mathrm{D}$-ядра $W_{\mathrm{core}} = d\,Q_\square = 384$ равно:

$$
\frac{\Omega_{\mathrm{halo}}}{\Omega_b} = \frac{W_{\mathrm{halo}}}{W_{\mathrm{core}}} = \frac{2|\triangle|}{d} = \frac{16}{3} \approx 5{,}333.
$$

## Открытый шаг и результаты стендовой 3D-проверки (причина статуса `draft`)

1. **Геометрическая ревизия объёмов (`ConvexHull` / `Voronoi`):** евклидов объём $1$-тактового кубооктаэдра ребра $a$ равен $V_{\mathrm{cuboct}}(a) = \frac{5\sqrt{2}}{3}a^3$, а объём ромбододекаэдрической ячейки Вороного ГЦК-решётки при том же шаге $a$ равен $V_{\mathrm{Voronoi}}(a) = \frac{a^3}{\sqrt{2}}$, поэтому их истинное отношение объёмов составляет $\frac{V_{\mathrm{cuboct}}}{V_{\mathrm{Voronoi}}} = \frac{10}{3} \approx 3{,}333$, а **не** $16/3$ (отношение $\frac{16}{3}$ имеет объём октаэдра второй сферы $|x|+|y|+|z| \le \sqrt{2}a$ и алгебраическое отношение канальных констант $2048/384$ в `CosmologyHalo.lean`).
2. **Прямой 3D-эксперимент в `mt_ca.app.lab` (`VOLUME_3P1`):**
   - вычитание фона `floor0_planckon - habitat_boil` ($26^3$, $t = 0\dots 52$) подтверждает существование бесчастичного голономного гало Бома на чистом вакуумном полу $\mu = 1$ ($\Delta(\delta K_{\mathrm{vac}}) = +7{,}99 \times 10^5 > 0$ при $b = 0$), а в `universe_iv_carrier_3d` ($36^3$, $t = 64\dots 512$) полный дефицит Бома выходит на вириальное равнораспределение с амплитудным избытком ядра $\delta K_{\mathrm{tot}} / \Delta D_{\mathrm{baryon}} = 0{,}988\dots 0{,}998 \to 1$;
   - однако в планковском объёме $26^3\text{–}36^3$ отношение внешнего вакуумного дефицита ($\mu = 1$) к ядру ($\mu > 1$) мало ($\delta K_{\mathrm{vac}} / \Delta D_{\mathrm{baryon}} \approx 0{,}0028\text{–}0{,}088 \ll 16/3$). Для вывода космологического отношения $\Omega_{\mathrm{halo}}/\Omega_b$ требуется проинтегрировать дальнодействующий $1/r$-хвост фазового градиента в вакууме ($\mu = 1$) до макроскопического радиуса обрезания мёртвой зоны Гейзенберга $|\Phi(R_{\mathrm{halo}})| = 41$.
