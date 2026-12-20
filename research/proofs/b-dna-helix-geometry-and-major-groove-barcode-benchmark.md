---
type: Proof
title: Сверка геометрических параметров B-ДНК с рентгеноструктурными данными
description: "Численная проверка h_stack = 3.368 A, n_turn = 10, R(C1'-C1') = 10.851 A и D_DNA = 20.21 A против кристаллографических эталонов B-ДНК."
tags:
  - proof
  - benchmark
  - genetics
  - b-dna
  - crystallography
  - dqm
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:03:00Z"
status: draft
domain: genetics
sort: "M->T"
osn_kind: Proof
kind: Benchmark
proves: next-steps/b-dna-helix-geometry-and-major-groove-barcode.md
dataset: "Fiber & single-crystal X-ray diffraction of B-DNA (Wing et al. / Dickerson dodecamer / Olson et al.)"
uncertainty: "0.01% (C1'-C1'), 0.4%-0.9% (h_stack), 1.0% (D_DNA)"
file: docs/ru/books/book1-monograph/ch07.md
language: ru-RU
---

Сверка безпараметрических размеров B-ДНК ($r_{\mathrm{cov}}(\mathrm{H}) = 0{,}37418\text{ \AA}$) с кристаллографическими эталонами:

- расстояние $\mathrm{C1'\text{--}C1'}$: $29\,r_{\mathrm{cov}}(\mathrm{H}) = 10{,}851\text{ \AA}$ против экспериментального $10{,}85\text{ \AA}$ ($+0{,}01\%$);
- осевой шаг стекинга $h_{\mathrm{stack}}$: $9\,r_{\mathrm{cov}}(\mathrm{H}) = 3{,}368\text{ \AA}$ против $3{,}38\text{–}3{,}40\text{ \AA}$ ($-0{,}36\%\ldots-0{,}95\%$);
- внешний диаметр спирали $D_{\mathrm{DNA}}$: $54\,r_{\mathrm{cov}}(\mathrm{H}) = 20{,}21\text{ \AA}$ против $20{,}0\text{ \AA}$ ($+1{,}0\%$);
- число пар оснований на виток в растворе и волокне B-ДНК: $10$ ($10{,}0\text{–}10{,}5\text{ п.н./виток}$).
