---
type: Proof
title: "CE-O-01: межвидовая сверка частоты слияния мельканий человека и Drosophila melanogaster"
description: "Численная проверка масштабирования f_CFF ~ 1 / R_eff: домен зрительной коры человека (R_eff ≈ 2.3 мм -> 13..15 мс, 60..75 Гц) против оптической доли Drosophila (R_eff ≈ 0.63 мм -> 4.0 мс, 250 Гц)."
tags:
  - proof
  - benchmark
  - critical-experiment
  - ce-o-01
  - observer
  - flicker-fusion
  - drosophila
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:13:00Z"
status: draft
domain: biology
sort: "M->T"
osn_kind: Proof
kind: Benchmark
proves: next-steps/observer-perception-frame-mass-cancellation.md
dataset: "Comparative visual psychophysics & electroretinography CFF benchmarks (Homo sapiens V1 domain vs Drosophila melanogaster optic lobe, Healy et al. / Autrum)"
uncertainty: R_eff ratio 2.3 / 0.63 = 3.65 vs CFF ratio 250 / (65..70) = 3.57..3.85
file: docs/ru/making-of/vol4-observer/ch02.md
language: ru-RU
---

Сверка отношения причинных радиусов нервных доменов с электроретинографическими и психофизическими порогами слияния мельканий (`vol4-observer/ch02.md`, табл. `observer-system-quanta`):

- домен синхронизации зрительной коры человека ($R_{\mathrm{eff}} \approx 2{,}3\text{ мм}$): кадр $\tau_{\mathrm{frame}} \approx 13\text{–}15\text{ мс}$, $f_{\mathrm{CFF}} \approx 60\text{–}75\text{ Гц}$;
- оптическая доля плодовой мушки *Drosophila melanogaster* ($R_{\mathrm{eff}} \approx 0{,}63\text{ мм}$): кадр $\tau_{\mathrm{frame}} \approx 4{,}0\text{ мс}$, $f_{\mathrm{CFF}} \approx 250\text{ Гц}$;
- безразмерное отношение радиусов $2{,}3 / 0{,}63 \approx 3{,}65$ согласуется с обратным отношением частот $250 / 68 \approx 3{,}68$ при различии масс тел на $8$ порядков ($70\text{ кг}$ против $1\text{ мг}$).
