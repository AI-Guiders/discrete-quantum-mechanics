---
type: Proof
title: "Доказательство кубатуры Симпсона на оболочке O_2(d)"
description: "Разложение поясов оболочки O_2(d) по координатным осям и проверка изотропии граммиана E^T E."
status: stable
tags: [proof, text-proof, simpson, cubature, o2d, book5]
domain: foundations
sort: M
osn_kind: Proof
kind: Text
proves: "claims/26f-simpson-cubature-on-o2d.md"
file: "books/book5-mathematics/ru/ch02.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:30:00Z"
---

Векторы $O_2^d$ вида $\pm \mathbf{e}_i \pm \mathbf{e}_j$ ($1 \le i < j \le d$) имеют ненулевую проекцию $\pm 1$ ровно на $4(d-1)$ лучах вдоль каждой оси и взаимно ортогональны по разным осям, что даёт $E^{\mathsf{T}} E = 4(d-1)I_d$. Вдоль фиксированной оси $2(d-1)$ лучей имеют проекцию $+1$, $2(d-1)$ лучей — проекцию $-1$, а остальные $4(d-1)(d-2)/2$ лучей лежат в экваториальном поясе $Z_0(d)$, что с центральным весом $w_0(d)$ даёт отношение весов $1 : 4 : 1$.
