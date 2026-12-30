---
type: Proof
title: "Вывод пост-пикового разупрочнения на участке 128 < dphi < 256"
description: "Пошаговый вывод отрицательного наклона восстанавливающей силы S(dphi) = 256 - dphi и роста упругого потенциала на втором квадранте кольца Z/512Z."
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
  by: opencode/gemini-helium
  at: "2026-12-30T19:15:00Z"
---

1. **Определение ротатора на втором квадранте:** для $d\varphi = Q_\square + u$ при $Q_\square = 128$ и $0 < u < 128$ симплектический поворот $J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$ переводит первый квадрант $\bigl(128 - u,\; u\bigr)$ во второй:
   $$\begin{pmatrix} C(128 + u) \\ S(128 + u) \end{pmatrix} = \begin{pmatrix} -u \\ 128 - u \end{pmatrix} = \begin{pmatrix} 128 - d\varphi \\ 256 - d\varphi \end{pmatrix}.$$
2. **Отрицательный наклон силы (разупрочнение):** первая конечная разность поперечной силы равна
   $$S(d\varphi + 1) - S(d\varphi) = \bigl(256 - (d\varphi + 1)\bigr) - (256 - d\varphi) = -1 < 0.$$
   При росте деформации от $d\varphi = 129$ до $d\varphi = 255$ восстанавливающая сила строго убывает от $S(129) = 127$ до $S(255) = 1$ (и достигает $S(256) = 0$ на пределе Паули).
3. **Сохранение $L^1$-нормы:** на всём участке выполняется $|C(d\varphi)| + |S(d\varphi)| = (d\varphi - 128) + (256 - d\varphi) = 128 = Q_\square$, а продольная проекция $C(d\varphi) = 128 - d\varphi < 0$ меняет знак относительно пика $d\varphi = 128$. Машинная проверка: `lean/MtCarrier/MechanicsElasticity.lean`.
