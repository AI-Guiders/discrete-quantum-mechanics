---
type: Claim
title: "Двухдуговой хордовый вронскиан Пиллаи, встречная склейка Безу и сохранение двойственного дрейфа нечётного ядра"
description: "На любой двухдуговой планетарной траектории накопленный дрейф складывается по закону D_tot = Q_2 D_1 + P_1 D_2 с замкнутым хордовым вронскианом (P_1 P_2 - Q_1 Q_2)(n_mid - n_start) = (P_2 - Q_2) D_1 - (P_1 - Q_1) D_2, точка встречи встречных шестерён восстанавливается линейной формой Безу, а прямой и верхний дефекты нечётного ядра связаны законом сохранения D_L + E_L = (F_tot - Q_tot) n_0."
status: stable
tags: [claim, theorem, foundations, pillai-wronskian, planetary-splice, bezout, dual-drift, book5, dqm]
domain: foundations
sort: M
osn_kind: Theorem
wikidata: "Q1138504"
formula_id: "g11-056"
depends_on:
  - claims/26a-constant-wronskian-and-newton-leibniz.md
  - claims/29a-multiscrew-monoid-and-extremal-drift-envelope.md
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T18:40:00Z"
---

Для произвольных целочисленных передаточных пар $(P_1, Q_1)$ и $(P_2, Q_2)$ с дуговыми дрейфами $D_1 = P_1 n_{\mathrm{mid}} - Q_1 n_{\mathrm{start}}$, $D_2 = P_2 n_{\mathrm{final}} - Q_2 n_{\mathrm{mid}}$ и модулями зазора $C_i = P_i - Q_i$, $C_{\mathrm{tot}} = P_1 P_2 - Q_1 Q_2$ выполняются три безусловных тождества:

1. **Композиция двухдугового вронскиана и хордовый закон цикла:** сквозной баланс равен $(P_1 P_2) n_{\mathrm{final}} - (Q_1 Q_2) n_{\mathrm{start}} \equiv Q_2 D_1 + P_1 D_2$, а при замыкании траектории ($n_{\mathrm{final}} = n_{\mathrm{start}}$) хордовый сдвиг промежуточного узла выражается через вронскиан двух дуг:

$$
C_{\mathrm{tot}}\,(n_{\mathrm{mid}} - n_{\mathrm{start}}) \equiv C_2 D_1 - C_1 D_2.
$$

2. **Встречная склейка шестерён в $\mathbb{Z}_{P_1} \times \mathbb{Z}_{Q_2}$ и реконструкция точки встречи Безу:** для встречного баланса $D_1 = P_1 n_{\mathrm{mid}} - Q_1 n_{\mathrm{start}}$, $\widetilde{D}_2 = P_2 - Q_2 n_{\mathrm{mid}}$ и определителя Безу $d_{\mathrm{Bez}} = P_1 v - Q_2 u$ выполняются тождества $(Q_1 Q_2) n_{\mathrm{start}} + (Q_2 D_1 + P_1 \widetilde{D}_2) \equiv P_1 P_2$ и $d_{\mathrm{Bez}}\,n_{\mathrm{mid}} \equiv v(Q_1 n_{\mathrm{start}} + D_1) - u(P_2 - \widetilde{D}_2)$.
3. **Закон сохранения двойственного дрейфа нечётного ядра и дуальность ротора Уиллиса:** для нечётных координат $n_0 = 2m_0 + 1$, $n_b = 2m_b + 1$ прямой дрейф $D_{a,b} = P_{\mathrm{tot}} n_b - Q_{\mathrm{tot}} n_0$ и двойственный потолочный дефект $E_{a,b} = F_{\mathrm{tot}} n_0 - P_{\mathrm{tot}} n_b$ удовлетворяют закону сохранения, а центрированные сдвиги $S_+ = P_{\mathrm{tot}}(m_b + 1) - Q_{\mathrm{tot}}(m_0 + 1)$ и $S_d = Q_{\mathrm{tot}} m_0 - P_{\mathrm{tot}} m_b$ образуют сопряжённую пару:

$$
D_{a,b} + E_{a,b} \equiv (F_{\mathrm{tot}} - Q_{\mathrm{tot}})\,n_0, \qquad
S_+ + S_d \equiv P_{\mathrm{tot}} - Q_{\mathrm{tot}}, \qquad
S_+ - S_d \equiv D_{a,b}.
$$
