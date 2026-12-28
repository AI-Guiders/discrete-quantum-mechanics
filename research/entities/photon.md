---
type: Entity
title: "Фотон"
description: "Квант надпорогового фазового возбуждения: в сорте M — плакетный поток Phi = 512 n при энергии лестницей n_E = floor(|Phi|/41) с квантом E_0; в сорте T — безмассовый переносчик электромагнитного взаимодействия, уравнения которого суть точные тождества комплекса де Рама."
status: stable
tags: [entity, photon, gauge-boson, particle, flux-quantization, dqm]
domain: electrodynamics
osn_kind: Entity
kind: Particle
wikidata: "Q35456"
sort_m: "claims/12a-a10-flux-quantization.md"
sort_t: "claims/16a-floor0-energy-ladder-ne.md"
depends_on:
  - definitions/two-sorted-maltsev-model.md
  - claims/12e-discrete-faraday-law.md
language: ru-RU
generated:
  by: opencode/ofox-qwen3.8-max
  at: "2026-12-29T10:30:00Z"
---

# Фотон

**Фотон** — квант надпорогового фазового возбуждения: в сорте $\mathcal{M}$ плакетный поток квантуется тождеством $\Phi = 512\,n$ (A10, машинно: `plaquette_flux_eq_512_mul_winding` в `HolonomyMaxwell.lean`), а энергия возбуждения задаётся лестницей $E = n_E E_0$, $n_E = \lfloor |\Phi| / 41 \rfloor$ с квантом $E_0 = E_P/\sqrt{2}$; корпускулярный перенос — ветвь $q \in \{-1, 0, +1\}$ сдвига фазы, волновая часть — остаток $r \in (-256, 256]$ (корпускулярно-волновой дуализм как частное-остаток деления на 512). В сорте $\mathcal{T}$ — безмассовый переносчик электромагнитного взаимодействия; уравнения Максвелла при этом не постулируются, а получаются как точные тождества коцепного комплекса де Рама ($d_1 d_0 = 0$, $d_2 d_1 = 0$) со сдвинутым делением на 512: вторая пара распадается на гладкую волновую часть и целочисленные скачки ветви $k_e$, $n_f$ — источники поля суть целая часть фазовой арифметики регистра.
