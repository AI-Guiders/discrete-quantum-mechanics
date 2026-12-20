---
type: Claim
title: "Синглетная корреляция Белла–Вернама на кольце Z/512Z"
description: "Разность фаз с общим ключом phi_key + 256 сокращает ключ до 256 + (theta_A - theta_B), а сдвиг на 256 инвертирует продольную проекцию C(256 + delta) = -C(delta) во всех 512 точках."
status: stable
tags: [claim, theorem, quantum-dynamics, bell-correlation, singlet, z512, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/04c-square-face-l1-identity.md
  - claims/11b-a6-pauli-ceiling-mixing.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T22:55:00Z"
---

На фазовом кольце $\mathbb{Z}/512\mathbb{Z}$ с полупериодом Паули $\Phi_{\mathrm{Pauli}} = 256$:

1. для произвольного общего ключа $\varphi_{\mathrm{key}}$ и углов анализаторов $\theta_A, \theta_B$ разность фаз сокращает ключ:

$$
(\varphi_{\mathrm{key}} + 256 - \theta_B) - (\varphi_{\mathrm{key}} - \theta_A) = 256 + (\theta_A - \theta_B);
$$

2. сдвиг на полуоборот Паули меняет знак продольной проекции во всех точках кольца:

$$
\forall \delta \in \mathbb{Z}/512\mathbb{Z}: \quad C(256 + \delta) = -C(\delta).
$$
