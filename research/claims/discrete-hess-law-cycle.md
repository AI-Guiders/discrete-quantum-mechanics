---
type: Claim
title: "Дискретный закон Гесса на замкнутом цикле Z/512Z"
description: "Суммарная энтальпия вдоль любого замкнутого каталитического цикла на фазовом кольце Z/512Z тождественно равна нулю."
status: stable
tags: [claim, theorem, chemistry, hess-law, catalytic-cycle, dqm]
domain: chemistry
sort: M
osn_kind: Theorem
depends_on:
  - claims/chemical-bond-l1-and-saddle-128.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:35:00Z"
---

Суммарная энтальпия одношаговых приращений энергии связи вдоль полного замкнутого цикла на $\mathbb{Z}/512\mathbb{Z}$ тождественно равна нулю (дискретный закон Гесса):

$$
\sum_{\varphi = 0}^{511} \bigl(\mathcal{E}_{\mathrm{bond}}(\varphi + 1) - \mathcal{E}_{\mathrm{bond}}(\varphi)\bigr) \equiv 0.
$$
