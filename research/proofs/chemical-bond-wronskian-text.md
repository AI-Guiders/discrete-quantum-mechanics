---
type: Proof
title: "Вывод постоянного разностного вронскиана химической связи"
description: "Следствие из теоремы о постоянном разностном вронскиане на Z_4Q при Q = Q_□ = 128."
status: stable
tags: [proof, text-proof, chemistry, wronskian, chemical-bond, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/chemical-bond-wronskian.md"
file: "lean/MtCarrier/ChemicalBonding.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:05:00Z"
---

Для единичной связи ($b = \mu_x = \mu_y = 1$) имеем $\mathcal{E}_{\mathrm{bond}}(\varphi) = C(\varphi)$ и $\mathcal{J}_{\mathrm{rxn}}(\varphi) = S(\varphi)$, которые образуют дискретный ротатор на $\mathbb{Z}/512\mathbb{Z}$ с параметром $Q = Q_\square = 128$. По [теореме о постоянном вронскиане](../claims/26a-constant-wronskian-and-newton-leibniz.md) разностный вронскиан $C(\varphi)S(\varphi+1) - S(\varphi)C(\varphi+1) \equiv 128$ во всех точках $\mathbb{Z}/512\mathbb{Z}$.
