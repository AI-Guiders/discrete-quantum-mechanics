---
type: Claim
title: "08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)"
description: "Скорость распространения сигнала на решётке O_2(3) x Z_512 ограничена одним ребром оболочки O_2(3) за такт (A1)."
status: stable
tags: [claim, theorem, a1, causality, dqm]
domain: quantum-dynamics
osn_kind: Theorem
depends_on:
  - claims/05-nearest-edge-step.md
  - claims/06-cuboctahedron-o2-3.md
lean_ref: "lean/MtCarrier/Spec.lean"
book_ref: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T15:30:00Z"
---

# 08a. Теорема $A_1$: каузальность одношаговой эволюции на $O_2(3)$

## Утверждение

В дискретной модели $O_2(3) \times \mathbb{Z}_{512}$ сигнал за один такт эволюции распространяется не дальше одного ребра координационной оболочки $O_2(3)$ ($A_1$).

## Доказательство (`TextProof`)

1. По [05](05-nearest-edge-step.md) и [06](06-cuboctahedron-o2-3.md) допустимый переход за один такт соединяет ячейку только с её $12$ ближайшими двухосевыми соседями $\mathbf{e} \in O_2(3)$.
2. Мгновенного дальнодействия нет: любая ячейка на расстоянии графа $> 1$ даёт нулевой вклад в состояние центра на следующем такте, что задаёт конечный дискретный световой конус.
