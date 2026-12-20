---
type: Claim
title: Сокращение массы в длительности кадра восприятия наблюдателя и межвидовой закон слияния мельканий
description: "В произведении информационной ёмкости Бекенштейна I_max ~ M * R_eff на системный такт dt_sys ~ 1/M масса когерентного узла M тождественно сокращается (tau_frame = B_V * kappa * R_eff / c), откуда критическая частота слияния мельканий обратно пропорциональна причинному радиусу нервного узла: f_CFF^(1) / f_CFF^(2) = R_eff^(2) / R_eff^(1)."
tags:
  - claim
  - hypothesis
  - biology
  - observer
  - perception-frame
  - flicker-fusion
  - bekenstein
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:13:00Z"
status: draft
domain: biology
sort: "M->T"
osn_kind: Hypothesis
wikidata: Q186129
formula_id: g06-021
depends_on:
  - claims/18b-planck-si-bridge.md
  - claims/18c-two-speeds-c0-and-c.md
  - next-steps/morphogenesis-topologies-and-cortical-column-41.md
language: ru-RU
---

Для когерентного макроскопического узла массы $M$ и причинного радиуса $R_{\mathrm{eff}}$ системный шаг $\Delta x_{\mathrm{sys}} = \frac{\hbar}{Mc}$ и системный такт $\Delta t_{\mathrm{sys}} = \frac{\Delta x_{\mathrm{sys}}}{c_0}$ ([две скорости](../claims/18c-two-speeds-c0-and-c.md)) обратно пропорциональны $M$, тогда как информационная ёмкость $I_{\max} = B_V \frac{R_{\mathrm{eff}}}{\Delta x_{\mathrm{sys}}}$ прямо пропорциональна $M$. В их произведении масса $M$ тождественно сокращается:

$$
\tau_{\mathrm{frame}} := I_{\max}\,\Delta t_{\mathrm{sys}} = B_V\,\frac{R_{\mathrm{eff}}}{\Delta x_{\mathrm{sys}}}\,\frac{\Delta x_{\mathrm{sys}}}{c_0} = B_V\,\kappa\,\frac{R_{\mathrm{eff}}}{c}, \qquad
\frac{f_{\mathrm{CFF}}^{(1)}}{f_{\mathrm{CFF}}^{(2)}} = \frac{\tau_{\mathrm{frame}}^{(2)}}{\tau_{\mathrm{frame}}^{(1)}} \approx \frac{R_{\mathrm{eff}}^{(2)}}{R_{\mathrm{eff}}^{(1)}}.
$$

## Открытый шаг (причина статуса `draft`)

Тождественное сокращение массы $M$ в $\tau_{\mathrm{frame}} = B_V \kappa R_{\mathrm{eff}} / c$ даёт световое время пробега масштаба пикосекунд, тогда как физиологическая длительность кадра ($4\text{–}15\text{ мс}$) определяется скоростью ионно-синаптической волны синхронизации $v_{\mathrm{syn}} \ll c$ в нервной ткани: требуется вывести коэффициент замедления $c / v_{\mathrm{syn}}$ из импеданса мембранно-синаптической сети и проверить инвариантность $v_{\mathrm{syn}}$ между таксонами.
