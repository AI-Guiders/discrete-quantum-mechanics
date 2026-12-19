---
type: Proof
title: "Текстовое обоснование и статус анзаца alpha_fs в Q(sqrt(2))"
description: "Вынужденность аргументов (M_hat, kappa, d_soft) и честный статус дробно-рациональной формы разложения."
status: stable
tags: [proof, text-proof, alpha, q-sqrt2, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/15b-fine-structure-alpha-q-sqrt2.md"
file: "book/sources/chapters/07-alpha.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T04:00:00Z"
---

1. **Вынужденные аргументы:** $\hat M = 97$ доказано в [15a](../claims/15a-coulomb-force-channels-m97.md); $\kappa^2 = 1/2$ следует из геометрии $O_2(3)$; отсюда $d_{\mathrm{soft}} = (1 - \kappa^6)/\kappa^6 = 7$ (доля мягкой грани $U = d_{\mathrm{soft}}/(d_{\mathrm{soft}} + 1) = 7/8$) является точным равенством в $\mathbb{Q}$.
2. **Эпистемическая граница (статус анзаца):** как явно отмечено в `book/sources/chapters/07-alpha.tex`, конкретный вид дробно-рациональной функции от $(\hat M, \kappa, d_{\mathrm{soft}})$ является мотивированным анзацем разложения, а не единственно возможным выводом из локальной динамики; проверяется он численным согласием с CODATA-2022 ($+0{,}00007\ \mathrm{ppm}$) при отсутствии подгоночных параметров.
