---
type: Proof
title: "Подсчёт 86 вихревых плакетов из IV(3) = 263 на такте t = 2"
description: "Поплоскостной подсчёт 26 (xy) + 26 (yz) + 34 (xz) = 86 и тождество 6*13 + 8 = 86 при нулевой монопольной дивергенции."
status: stable
tags: [proof, text-proof, cosmology, iv263, vortex, dqm]
domain: cosmology
sort: M
osn_kind: Proof
kind: Text
proves: "claims/23a-iv263-t2-86-vortex-plaquettes.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T17:05:00Z"
---

При старте от единственного начального слова $\mathrm{IV}(3) = 263$ ([08c](../claims/08c-a15-iv263-seed.md)) на тактах $t = 0, 1, 2$ детерминированного 3D-шага по [12a](../claims/12a-a10-flux-quantization.md) на каждом плакете вычисляется целое число намотки $n_f = -(d_1 k)_f \in \mathbb{Z}$.

Прямой подсчёт ненулевых плакетов ($n_f \ne 0$) на такте $t = 2$ по трём координатным плоскостям даёт $26 = 2 N_\varphi$ в $xy$, $26 = 2 N_\varphi$ в $yz$ и $34 = 2 N_\varphi + |\triangle|$ в $xz$:

$$
26 + 26 + 34 = 86 = 6 \cdot 13 + 8 = |\square|\,N_\varphi + |\triangle|.
$$

В силу точной нильпотентности $d_2 d_1 = 0$ ([12a](../claims/12a-a10-flux-quantization.md)) дивергенция $n_f$ на каждом элементарном кубе равна нулю.
