---
type: Proof
title: "Вывод подавления pi-связи при переходе от углерода к кремнию"
description: "Квадратичное падение бокового pi-перекрывания как (r_cov(C)/r_cov(Si))^2 = 81/169 < 1/2."
status: stable
tags: [proof, text-proof, chemistry, pi-bond, silicon, carbon, dqm]
domain: chemistry
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/silicon-pi-bond-suppression.md"
file: "docs/ru/making-of/vol5-chemistry/ch04.md"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:05:00Z"
---

Боковое $\pi$-перекрывание $p$-орбиталей относительно $\sigma$-перекрывания убывает обратно пропорционально квадрату длины связи. Из [теоремы о ковалентных радиусах](../claims/covalent-radii-periods-1-to-3.md) $r_{\mathrm{cov}}^{(1)}(\mathrm{C}) = \frac{27}{13}\kappa a_0$ и $r_{\mathrm{cov}}^{(1)}(\mathrm{Si}) = \frac{39}{13}\kappa a_0$, откуда:

$$
\frac{E_\pi(\mathrm{Si})/E_\sigma(\mathrm{Si})}{E_\pi(\mathrm{C})/E_\sigma(\mathrm{C})} = \left(\frac{r_{\mathrm{cov}}^{(1)}(\mathrm{C})}{r_{\mathrm{cov}}^{(1)}(\mathrm{Si})}\right)^{\!2} = \left(\frac{27}{39}\right)^{\!2} = \left(\frac{9}{13}\right)^{\!2} = \frac{81}{169} \approx 0{,}479 < \frac{1}{2}.
$$
