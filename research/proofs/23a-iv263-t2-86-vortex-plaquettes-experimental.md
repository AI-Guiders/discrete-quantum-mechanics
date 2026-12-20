---
type: Proof
title: "CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 против IV = 7 и горлышко 256"
description: "Побитово-точный 3D-прогон ГЦК-автомата от IV(3) = 263: рождение 86 вихрей на t = 2, обращение знака при инверсии старшего бита 263 -> 7 и горлышко tau_neck = 256."
status: stable
tags: [proof, experimental, critical-experiment, ce-c-01, ce-c-04, iv263, cosmology, dqm]
domain: cosmology
sort: M
osn_kind: ComputationalProof
kind: Computational
proves: "claims/23a-iv263-t2-86-vortex-plaquettes.md"
plan: "plans/ce-c-01-iv263-3d-plan.md"
file: "docs/ru/making-of/vol3-cosmology/ch06.md"
seed: "IV(3) = 263 (control IV = 7)"
run_parameters: "grid in {36^3, 48^3, 54^3, 60^3}, center_class=11, t in [0..512]"
falsification: "Рождение ненулевого топологического заряда b = 1 из однородного сдвига без стыка K_3, необращение знака sum n при инверсии хиральности 263 -> 7, либо разрушение горлышка tau_neck = 256 на кубах 36^3..60^3."
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T20:00:00Z"
---

1. **CE-C-01 (контроль хиральности $\mathrm{IV} = 263$ vs $\mathrm{IV} = 7$):** инверсия старшего бита $b_{\mathrm{chir}}: 1 \mapsto 0$ обращает знак суммарного топологического заряда $\sum n$, а на $t = 2$ рождается ровно $86$ вихревых плакетов.
2. **CE-C-04 (инвариантность объёма $36^3, 48^3, 54^3, 60^3$):** при фиксированном фазовом классе центра `11` траектория до $\tau = 512$ побитово идентична и проходит через полупериодное горлышко $\tau_{\mathrm{neck}} = 256$.
