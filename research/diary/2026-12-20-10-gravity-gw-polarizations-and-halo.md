---
type: Note
title: "2026-12-20: Гравитация Редже, две поляризации (+, x) и гало 16/3 без тёмной материи"
description: "Упругая деформация океана вместо пятого поля, линейно-алгебраический отбор двух гравитационных волновых мод, обнуление вакуумной катастрофы и космологическое гало 16/3."
tags:
  - diary
  - research-diary
  - gravity
  - gravitational-waves
  - cosmology
  - dark-matter
  - dqm
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T19:00:00Z"
status: stable
osn_kind: Observation
depends_on:
  - claims/20a-gravity-elastic-regge-einstein.md
  - claims/20b-gravity-ppn-gamma-1-light-deflection.md
  - claims/20c-gravitational-waves-two-polarizations.md
  - claims/vacuum-curvature-cancellation-lambda-m.md
  - claims/causal-bubble-horizon-lambda.md
  - claims/no-sterile-dark-matter-particles.md
  - next-steps/holonomic-halo-ratio-16-3.md
file:
  - book/sources/chapters/06-si-sm.tex
  - lean/MtCarrier/CosmologyHalo.lean
language: ru-RU
---

# Гравитация Редже, две поляризации $(+, \times)$ и гало $16/3$ без тёмной материи

В гравитационном секторе удалось избежать введения пятого квантового поля: гравитация оказалась упругой деформацией $\varepsilon_e = (\rho_e - \rho_{\mathrm{vac}})/\rho_{\mathrm{vac}}$ плотности океана с угловым шаблоном Редже на треугольниках $K_3$ ([20a](../claims/20a-gravity-elastic-regge-einstein.md)), из тензорного тождества кубооктаэдра сразу получилось $\gamma_{\mathrm{PPN}} = 1$ и эйнштейновский угол отклонения света $4GM/(c^2 b)$ ([20b](../claims/20b-gravity-ppn-gamma-1-light-deflection.md)), а из $6$ компонент симметричного тензора $h_{ij}$ ([20f](../claims/20f-symmetric-strain-tensor-dof-lemma.md)) сохранение импульса ([20e](../claims/20e-transverse-wave-momentum-lemma.md)) и несжимаемость океана ([20](../claims/20-incompressible-traceless-wave-lemma.md)) вырезали ровно две поперечные моды $(+, \times)$ ([20c](../claims/20c-gravitational-waves-two-polarizations.md)).

Поскольку кривизна зависит только от *относительного* отклонения $\varepsilon_e$, однородный кипящий океан не даёт космологической вакуумной катастрофы ($\Lambda_{\mathcal{M}} \equiv 0$, [обнуление вакуумной кривизны](../claims/vacuum-curvature-cancellation-lambda-m.md), [кривизна пузыря](../claims/causal-bubble-horizon-lambda.md)). При этом сид $\mathrm{IV}(3) = 263$ породил на втором такте $86$ вихревых плакетов ([23a](../claims/23a-iv263-t2-86-vortex-plaquettes.md)), а голономное напряжение вакуума воспроизвело отношение $\Omega_{\mathrm{halo}}/\Omega_b = 16/3$ без частиц тёмной материи ([запрет тёмной материи](../claims/no-sterile-dark-matter-particles.md), [гало 16/3](../next-steps/holonomic-halo-ratio-16-3.md)), вместе с $\eta_B = \frac{45}{208}\alpha_{\mathrm{fs}}^4$ и $Y_p = 51/208$ ([23c](../next-steps/23c-baryon-asymmetry-eta-b.md), [23d](../next-steps/23d-bbn-helium-and-recombination.md)).
