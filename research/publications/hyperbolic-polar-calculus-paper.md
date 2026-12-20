---
type: Publication
title: "Целочисленная полярная биекция на L^1-окружности и обращение гиперболических функций без логарифмов"
description: "Полярная биекция на окружности в норме L^1, проективная гиперболическая тройка на гиперболе Минковского и точное обращение без корней и логарифмов."
status: stable
tags: [publication, paper, polar-bijection, hyperbolic, minkowski, book5]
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
  - heading: "1. Дискретный ротатор на окружности в норме L^1"
    intro: "Зафиксируем дискретный ротатор на окружности S_{L^1}(Q) в норме L^1."
    include_proofs: false
    nodes:
      - definitions/polar-rotator-zq.md
  - heading: "2. Полярная биекция и обращение гиперболических функций"
    intro: "Перейдём к целочисленному восстановлению полярных координат и точному обращению гиперболических функций."
    include_proofs: true
    nodes:
      - claims/26d-integer-polar-bijection-and-hyperbolic-inversion.md
---

В этой работе из единого графа утверждений собирается целочисленная биекция полярных и декартовых координат на $S_{L^1}(Q)$ и обращение гиперболических функций без корней и логарифмов.
