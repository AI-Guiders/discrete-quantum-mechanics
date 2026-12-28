---
type: Entity
title: "Пион π⁰"
description: "Нейтральный мезон: двухфотонный распад pi^0 -> 2 gamma задаётся числом открытых каналов N_open(pi^0) = d_in(square) * (512 - 2|triangle|) = 4 * 496 = 1984 — целочисленным знаменателем фазового объёма без фактора pi^3."
status: stable
tags: [entity, pion, meson, particle, weak-decay, dqm]
domain: quantum-dynamics
osn_kind: Entity
kind: Particle
sort_m: "claims/17e-weak-decay-channels-without-pi3.md"
sort_t: "claims/17e-weak-decay-channels-without-pi3.md"
depends_on:
  - definitions/two-sorted-maltsev-model.md
language: ru-RU
generated:
  by: opencode/ofox-qwen3.8-max
  at: "2026-12-29T10:30:00Z"
---

# Пион π⁰

**Пион $\pi^0$** — нейтральный мезон: в сорте $\mathcal{M}$ его двухфотонный распад $\pi^0 \to 2\gamma$ задаётся целочисленным знаменателем фазового объёма — числом открытых каналов по $d_{\mathrm{in}}(\square) = 4$ каналам квадратной грани из $N_{\mathrm{ring}} = 512$ позиций за вычетом $2|\triangle| = 16$ бит спинорного заголовка:

$$
N_{\mathrm{open}}(\pi^0) = d_{\mathrm{in}}(\square)\,(N_{\mathrm{ring}} - 2|\triangle|) = 4 \times 496 = 1984
$$

— без континуального фактора $\pi^3$ (17e; машинная проверка `ParticleSpectrum.lean`). В сорте $\mathcal{T}$ — короткоживущий мезон, распадающийся преимущественно на два фотона.
