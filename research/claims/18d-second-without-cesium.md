---
type: Claim
title: "Эталон секунды дискретной модели без атома цезия-133 и G"
description: "За 16 каскадных оборотов 9-битного кольца Z_512 (512^16 = 2^144 тактов) с геометрическим множителем 20/17 воспроизводится эталон секунды ~ 2.623617e43 тактов/с без участия цезия-133 и гравитационной постоянной G."
status: draft
tags: [claim, second, cesium-free, natural-units, z512, dqm]
domain: foundations
sort: M->T
osn_kind: Theorem
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/18b-planck-si-bridge.md
  - claims/18c-two-speeds-c0-and-c.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T22:40:00Z"
---

# Эталон секунды без атома цезия-$133$ и $G$

## Утверждение

В системе СИ секунда определена через $9\,192\,631\,770$ периодов излучения атома цезия-$133$. В дискретной модели $O_2(3) \times \mathbb{Z}_{512}$ собственный эталон секунды выражается исключительно комбинаторикой решётки без обращения к цезию-$133$ и гравитационной постоянной $G$ за $16 = d_{\mathrm{in}}(\square)^2 = 2|\triangle|$ каскадных оборотов кольца $\mathbb{Z}_{512}$:

$$
\mathcal{N}_{\mathrm{sec}}(3) = \left\lfloor \frac{d_{\mathrm{in}}(\square)\,d_{\mathrm{out}}(E)}{|O_2(3)| + d_{\mathrm{out}}(E)} \cdot 512^{16} \right\rfloor = \left\lfloor \frac{20}{17}\cdot 2^{144} \right\rfloor \approx 2{,}623617 \times 10^{43}\text{ тактов/с},
$$

что согласуется с $1/\Delta t = \sqrt{2}/t_P$ с точностью лучше $0{,}017\%$.

*Примечание:* данная формула даёт численную аппроксимацию цезиевой секунды в базе $512$, тогда как физический вывод эталона времени без $G$ и $^{133}\mathrm{Cs}$ через период Ридберга водорода приведён в [водородном эталоне времени](rydberg-clock-ticks-without-g.md).
