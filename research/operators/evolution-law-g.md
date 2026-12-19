---
type: Operator
title: "Оператор шага эволюции g : C -> C"
description: "Локальный обратимый оператор шага на пространстве конфигураций C решётки Lambda_FCC с конечным алфавитом Z_512[i]^2 и областью зависимости B_1(3)."
status: stable
tags: [operator, evolution, bijection, cellular-automaton, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Operator
signature: "C -> C"
wikidata: "Q189156"
depends_on:
  - claims/02c-reversible-two-step-evolution.md
  - claims/04a-z512-phase-ring.md
  - definitions/cuboctahedron-o2-3.md
  - claims/10-symplectic-verlet-a13.md
lean_ref: "lean/MtCarrier/WorldTrajectory.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T18:10:00Z"
---

# Оператор шага эволюции $g : \mathcal{C} \to \mathcal{C}$

**Оператор эволюции $g$** — детерминированное локальное отображение на пространстве конфигураций $\mathcal{C} = \bigl(\mathbb{Z}_{512}[i]^2\bigr)^{\Lambda_{\mathrm{FCC}}}$:

$$
g : \mathcal{C} \to \mathcal{C}, \qquad \Psi^{t+1} = g(\Psi^t) = g^{t+1}(\Psi^0).
$$

## Область зависимости и правило действия

1. **Пространственная локальность:** значение $g(\Psi)$ в узле $x \in \Lambda_{\mathrm{FCC}}$ зависит только от $13$-узловой окрестности $B_1(x) = \{x\} \cup (x + O_2(3))$ ([определение $O_2(3)$](../definitions/cuboctahedron-o2-3.md)).
2. **Временной порядок и обратимость:** в силу [02c](../claims/02c-reversible-two-step-evolution.md) и симплектического закона Верле [10](../claims/10-symplectic-verlet-a13.md) оператор $g$ действует по двухтактовой схеме $(\Psi^{t-1}, \Psi^t) \mapsto (\Psi^t, \Psi^{t+1})$ и обладает точным обратным оператором $g^{-1} : \mathcal{C} \to \mathcal{C}$.
3. **Космологический старт:** для начального состояния Вселенной $\Psi^0 = \mathrm{IV}(3) = 263$ ([08c](../claims/08c-a15-iv263-seed.md)) траектория задаётся итерациями $\Psi^t = g^t(\mathrm{IV}(3))$.
