---
type: Proof
title: "Вывод регулярного решёточного туннелирования"
description: "Сведение дисперсии внутри барьера к задаче на асимптотики tau^N при u << 1 (ВКБ) и u >> 1 (ln(2u))."
status: stable
tags: [proof, text-proof, quantum-dynamics, tunneling, wkb, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/lattice-tunneling-arccosh.md"
file: "docs/ru/making-of/vol1-construction/ch14.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:52:00Z"
---

Из решёточного уравнения дисперсии $\cosh(\kappa_{\mathrm{tun}} h_L) - 1 = u$ имеем $\kappa_{\mathrm{tun}} h_L = \operatorname{arccosh}(1 + u)$ (см. [решение задачи об асимптотиках туннелирования](../solutions/lattice-tunneling-asymptotics-text.md)): при $u \ll 1$ разложение даёт $\kappa_{\mathrm{tun}} h_L \simeq \sqrt{2u}$ (ВКБ), а при $u \gg 1$ — $\kappa_{\mathrm{tun}} h_L \simeq \ln(2u)$ и $\tau^N \simeq (2u)^{-2N}$.
