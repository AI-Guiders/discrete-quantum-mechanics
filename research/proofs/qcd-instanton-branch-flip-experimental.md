---
type: Proof
title: "Стендовая проверка изотропии топологического сброса pm_nn на 3+1 ГЦК-лаборатории mt_ca.app.lab"
description: "Прогон штатных сценариев mt_ca.app.lab и двухчастичного стенда floor1_two_body на соизмеримой решётке 26^3 (2 N_phi, habitat_boil): при топологической аннигиляции pm_nn (+1,-1 -> 0,0) макроизотропия возвращается к t_isotropy = 1.072 и 3D-сферичность ATLAS достигает D_DD = 0.9990..0.9998 против анизотропных контролей pp_nn (t_isotropy = 2.369 -> 1.487) и birth_plane_wave (D_DD = 0.9146)."
status: stable
tags: [proof, computational, instanton, branch-flip, sphericity-dd, lab, o2-3, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Computational
proves: "next-steps/qcd-instanton-branch-flip.md"
file: "python-physics/mt_ca/floor1_two_body.py"
seed: "VACUUM_BOIL (habitat_boil, VOLUME_3P1, N = 26 = 2 * N_phi)"
run_parameters: "mt_ca.app.lab.open_lab + mt_ca.floor1_two_body (birth_impulse, birth_plane_wave, pm_nn vs pp_nn, t = 0..72, cuda)"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T16:32:00Z"
---

На штатном лабораторном стенде `mt_ca.app.lab` (`open_lab` / `open_lab_from_spec` и `mt_ca.floor1_two_body.make_two_planckon_field`, `run_two_body_harness`) на соизмеримой 3+1 ГЦК-решётке $N = 26 = 2 N_\varphi$ (`LatticeDimension.VOLUME_3P1`, `habitat_boil`, CUDA) сопоставлены четыре режима по показаниям макроприбора `t_isotropy` (`mt_ca/instruments/t_panel.py`), собственным плакетам ГЦК ($6\square$ и треугольным $3$-кликам $8\triangle = K_3$) и 3D-сферичности ATLAS $D_{\mathrm{DD}} = 27\,\lambda_1\lambda_2\lambda_3$ тензора рёберной активности $O_2(3)$ над фоном `habitat_boil`:

1. **Точечный удар без фазовой скрутки (`birth_impulse`, `amp = 0.15..0.70`, $t = 12$):**
   число рёберных перебросов ветви над фоном равно $0$, собственные плакеты ГЦК `sq = (0, 0, 0)`, `k3 = 0` — чисто амплитудный всплеск не меняет топологический сектор.
2. **Направленный волновой пакет (`birth_plane_wave`, `amp = 0.35`, $t = 12$ — струйный контроль):**
   выраженная анизотропия собственных квадратных плакетов ГЦК `sq = (11, 44, 44)` ($1:4:4$), макроприбор `t_isotropy = 1.687`, 3D-сферичность рёберных перебросов $D_{\mathrm{DD}}^{(\mathrm{jump})} = 0{,}9146$ с расщеплённым спектром $(\lambda_1, \lambda_2, \lambda_3) = (0{,}2696,\; 0{,}2773,\; 0{,}4531)$.
3. **Двухчастичный контроль без смены сектора (`pp_nn`, $Q = (+1, +1)$, `pair_annihilated_final = False`):**
   одноимённая пара сохраняется и расталкивается в вытянутую двухструйную конфигурацию — макроприбор `t_isotropy` вырастает с $1{,}132$ ($t = 0$) до $2{,}369$ ($t = 36$) и остаётся анизотропным $1{,}487$ ($t = 72$).
4. **Локализованный топологический переход (`pm_nn`, $Q = (+1, -1) \to (0, 0)$, `pm_event_tick = 60`, `pair_annihilated_final = True`):**
   при аннигиляции пары через переброс ветви на общем ребре ГЦК высвобожденная фазовая волна разряжается равномерно по всем $12$ каналам $O_2(3)$:
   - макроприбор возвращается к изотропному значению `t_isotropy = 1.072` ($t = 72$);
   - собственные квадратные плакеты ГЦК выравниваются до `sq = (416, 430, 436)` ($32{,}4\% : 33{,}5\% : 34{,}0\%$) при связном возбуждении треугольных барионных граней `k3 = 2476`;
   - 3D-сферичность ATLAS выходит на потолок $O_2(3)$: $D_{\mathrm{DD}}^{(\mathrm{jump})} = 0{,}9990$ ($[0{,}3246,\; 0{,}3300,\; 0{,}3454]$) и $D_{\mathrm{DD}}^{(\mathrm{flux})} = 0{,}9998$ ($[0{,}3289,\; 0{,}3341,\; 0{,}3370]$).
