---
type: Claim
title: "Синдромная телепортация на синглете Паули, бескоординатная ФАПЧ и компенсация джиттера каскада"
description: "На синглетной паре Паули b = (a + 256) mod 512 синдром sigma_A = (psi - a - 256) mod 512 точно восстанавливает состояние (b + sigma_A) mod 512 = psi с сохранением двухкамерной нормы mu_A^2 + mu_B^2 и контрастом стазис/запись 833 : 1, а предкомпенсация суммы джиттеров каскада точно обнуляет фазовую ошибку доставки."
status: stable
tags: [claim, theorem, quantum-dynamics, teleportation, pauli-singlet, vernam, pll, jitter-cancellation, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
wikidata: "Q1135332"
formula_id: "g09-013"
depends_on:
  - claims/04a-z512-phase-ring.md
  - claims/bell-vernam-singlet-correlation.md
  - claims/chiral-floor-phase-ratchet-and-plaquette-accumulator.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:42:00Z"
---

1. **Протокол синдромной телепортации и многошаговой слепой ретрансляции на $\mathbb{Z}/512\mathbb{Z}$:** для разделённой антиподальной синглетной пары Паули $b \equiv a + 256 \pmod{512}$ ([синглет Белла–Вернама](bell-vernam-singlet-correlation.md)) испускание синдрома $\sigma_A \equiv \psi_{\mathrm{src}} - a - 256 \pmod{512}$ в камере $A$ (со сбросом $\mu_A: \mu_{\mathrm{src}} \mapsto \mu_{\mathrm{vac}} = 1$) и реконструкция в камере $B$ ($\mu_B: \mu_{\mathrm{vac}} \mapsto \mu_{\mathrm{src}}$) восстанавливают фазу побитово без клонирования:

$$
(b + \sigma_A) \bmod 512 \equiv (a + 256) + (\psi_{\mathrm{src}} - a - 256) \equiv \psi_{\mathrm{src}} \pmod{512}, \qquad
\mu_{\mathrm{src}}^2 + \mu_{\mathrm{vac}}^2 = \mu_{\mathrm{vac}}^2 + \mu_{\mathrm{src}}^2,
$$

причём отношение импеданса камеры синфазного стазиса к $12$-лучевому фокусу записи равно $833 : 1$ ([контраст импеданса](chiral-floor-phase-ratchet-and-plaquette-accumulator.md)).

2. **Бескоординатная ФАПЧ и предкомпенсация джиттера каскада:** при автосинхронизации от локальной атомной фазы $\varphi_{\mathrm{drive}} = \varphi_{\mathrm{atom}} + \Delta\varphi_{\mathrm{mode}}$ относительная фаза на мишени не зависит от начала отсчёта $\varphi_{\mathrm{atom}}$, а вычитание суммы задержек произвольного списка каскадов $\varphi_{\mathrm{pre}} = \varphi_{\mathrm{target}} - \sum_k j_k$ тождественно доставляет $\varphi_{\mathrm{target}}$.
