---
type: Proof
title: "Вывод рациональных вилок для числа pi на ротаторе"
description: "Вычисление вписанных и описанных полупериметров для 8-, 16- и 32-угольников и формулы Гюйгенса–Снеллиуса."
status: stable
tags: [proof, text-proof, math, pi, rational-brackets, book5]
domain: math
sort: M
osn_kind: Proof
kind: Text
proves: "claims/rational-pi-brackets.md"
file: "lean/Constructive/RotatorQuadrature.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T01:32:00Z"
---

Для единичной окружности при удвоении числа сторон $n = 8, 16, 32$ рациональные приближения синуса и тангенса половинного угла дают $\pi_{\mathrm{in}}(8) = 2$, $\pi_{\mathrm{out}}(8) = 4$, $\pi_{\mathrm{in}}(16) = \frac{14}{5}$, $\pi_{\mathrm{out}}(16) = \frac{10}{3}$, а комбинация $\frac{1}{3}\bigl(4\,\pi_{\mathrm{in}}(16) - \pi_{\mathrm{in}}(8)\bigr) + \dots$ по схеме Гюйгенса–Снеллиуса — $\frac{142}{45}$ со строгим сохранением монотонности $\pi_{\mathrm{in}}(8) < \pi_{\mathrm{in}}(16) < \pi_{\mathrm{in}}(32) < \pi_{\mathrm{out}}(32) < \pi_{\mathrm{out}}(16) < \pi_{\mathrm{out}}(8)$.
