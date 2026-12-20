---
type: Proof
title: "Вывод четырёх режимов нелинейной упругости на Z/512Z"
description: "Поинтервальный анализ силы S(dphi), внутреннего трения и частного ветви (dphi + 256) / 512."
status: stable
tags: [proof, text-proof, condensed-matter, elasticity, dqm]
domain: condensed-matter
sort: M
osn_kind: Proof
kind: Text
proves: "claims/nonlinear-elasticity-four-regimes.md"
file: "lean/MtCarrier/MechanicsElasticity.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:09:00Z"
---

На фазовом кольце $\mathbb{Z}/512\mathbb{Z}$ с порогом $\Delta\varphi_{\mathrm{disc}} = 41$, четвертью $Q_\square = 128$ и полупериодом $\Phi_{\mathrm{Pauli}} = 256$:
1. при $0 \le d\varphi \le 40$ сдвиг ниже порога $41$, поэтому внутреннее трение и скачок ветви равны нулю, а сила линейна по $d\varphi$;
2. при $41 \le d\varphi \le 128$ активируется внутреннее трение и $S(d\varphi)$ возрастает до максимума $S(128) = 128$ ($C(128) = 0$);
3. при $128 < d\varphi < 256$ имеем $C(d\varphi) < 0$ и $S(d\varphi) = 256 - d\varphi$ убывает с наклоном $-1$;
4. при $d\varphi = 256$ сила $S(256) = 0$, а при $d\varphi = 257$ сдвинутое деление на $512$ даёт скачок ветви $q_e = +1$.
