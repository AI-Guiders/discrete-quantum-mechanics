---
type: Proof
title: "Вывод дискретного закона Гесса на замкнутом цикле Z/512Z"
description: "Телескопическое сокращение суммы энтальпий по полному периоду 512 тиков."
status: stable
tags: [proof, text-proof, chemistry, hess-law, catalytic-cycle, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/discrete-hess-law-cycle.md"
file: "lean/MtCarrier/ChemicalBonding.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:40:00Z"
---

В силу $512$-периодичности $\mathcal{E}_{\mathrm{bond}}(512) = \mathcal{E}_{\mathrm{bond}}(0)$ на $\mathbb{Z}/512\mathbb{Z}$ сумма одношаговых приращений по полному замкнутому циклу телескопически равна нулю: $\sum_{\varphi = 0}^{511} (\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)) = \mathcal{E}_{\mathrm{bond}}(512) - \mathcal{E}_{\mathrm{bond}}(0) = 0$.
