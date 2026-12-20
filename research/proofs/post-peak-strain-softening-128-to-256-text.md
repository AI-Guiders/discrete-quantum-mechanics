---
type: Proof
title: "Вывод пост-пикового разупрочнения на участке 128 < dphi < 256"
description: "Прямая подстановка кусочно-линейного ротатора на втором квадранте кольца Z/512Z."
status: stable
tags: [proof, text-proof, condensed-matter, elasticity, strain-softening, dqm]
domain: condensed-matter
sort: M
osn_kind: Proof
kind: Text
proves: "claims/post-peak-strain-softening-128-to-256.md"
file: "lean/MtCarrier/MechanicsElasticity.lean"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T23:23:00Z"
---

На втором квадранте кольца $\mathbb{Z}/512\mathbb{Z}$ ($128 < d\varphi < 256$) кусочно-линейный ротатор с четвертью $Q_\square = 128$ задаёт $C(d\varphi) = 128 - d\varphi < 0$ и $S(d\varphi) = 256 - d\varphi$, что даёт убывание восстанавливающей силы с единичным отрицательным наклоном от $127$ (при $d\varphi = 129$) до $1$ (при $d\varphi = 255$).
