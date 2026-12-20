---
type: Proof
title: "CE-M-04: полное квантование возбуждений по порогу 41 на сорте M"
description: "Верификация реестра Excitations_full_quantization: ступенчатый спектр n_E = floor(|Phi| / 41) и отсутствие устойчивых подпороговых переходов."
status: stable
tags: [proof, experimental, critical-experiment, ce-m-04, quantization, deadband-41, dqm]
domain: quantum-dynamics
sort: M
osn_kind: ComputationalProof
kind: Computational
proves: "claims/16a-floor0-energy-ladder-ne.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
run_parameters: "suite: Excitations_full_quantization; |Phi| in [0..256]"
falsification: "Обнаружение на затворе дискретности устойчивого возбуждения с дробным квантом энергии 0 < n_E < 1 или ненулевого диссипативного сдвига при |Phi| <= 40 тиках."
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T20:00:00Z"
---

В серии прогонов `Excitations_full_quantization` (suite `carrier`) подтверждены точная отсечка подпороговых флуктуаций при $|\Phi| \le 40$ ($n_E = 0$) и дискретная лестница $n_E = \lfloor |\Phi| / 41 \rfloor \in \mathbb{Z}_{\ge 0}$ при надпороговых сдвигах.
