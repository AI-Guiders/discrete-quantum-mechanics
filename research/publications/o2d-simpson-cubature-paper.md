---
type: Publication
title: "Матрица инцидентности и многомерная кубатура Симпсона на координационной оболочке O_2(d)"
description: "Изотропия граммиана направляющих лучей оболочки O_2(d) и точное воспроизведение параболических весов кубатуры Симпсона 2(d-1)(1, 4, 1)."
status: stable
tags: [publication, paper, simpson, cubature, o2d, book5]
domain: foundations
sort: M
osn_kind: Publication
authors:
  - "Д. А. Каратаев"
venue: "OSN Preprint"
date: "2026"
language: ru-RU
acknowledgments: "Формальная верификация в Lean 4 выполнена без неконструктивных аксиом (0 sorryAx, 0 Classical.choice)."
sections:
  - heading: "1. Координационная оболочка O_2(d)"
    intro: "Зафиксируем геометрию координационных сфер и площади поверхности оболочки O_2(d)."
    include_proofs: false
    nodes:
      - claims/07b-cuboctahedron-spheres-and-surface.md
  - heading: "2. Кубатура Симпсона на O_2(d)"
    intro: "Докажем изотропию граммиана направляющих лучей и совпадение весов поясов оболочки с весами кубатуры Симпсона."
    include_proofs: true
    nodes:
      - claims/26f-simpson-cubature-on-o2d.md
---

В этой работе из графа утверждений собирается вывод многомерной кубатуры Симпсона из матрицы инцидентности координационной оболочки $O_2^d$.
