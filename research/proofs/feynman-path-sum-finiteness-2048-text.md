---
type: Proof
title: "Вывод конечности суммы по путям Фейнмана на Z/512Z"
description: "Попарная аннигиляция 480 вычетов полупериодом Паули 256 и выделение 32 стационарных вычетов биссектрисы 64."
status: stable
tags: [proof, text-proof, quantum-dynamics, feynman-path-integral, fresnel, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/feynman-path-sum-finiteness-2048.md"
file: "docs/ru/books/book1-monograph/ch08.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:02:00Z"
---

По теореме о квадратичных суммах Гаусса–Френеля на $\mathbb{Z}/4Q\mathbb{Z}$ ([26e](../claims/26e-discrete-fresnel-gauss-sums-and-parseval.md)) при $Q = Q_\square = 128$ ($4Q = 512$) $512$ вычетов квадратичной параболы действия разбиваются на $240$ антиподальных пар со сдвигом $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md)), которые попарно сокращаются, и $32$ стационарных вычета на биссектрисе $K_P = 64$, что даёт конечную целочисленную сумму $32 \cdot 64 = 2048$.
