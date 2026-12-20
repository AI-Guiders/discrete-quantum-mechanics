---
type: Proof
title: "Текстовое доказательство планковской сшивки с системой СИ"
description: "Связь c = kappa c_0 из леммы 07b, сведение вычисления dt, E_0, m_arg к задаче планковской сшивки и безразмерность alpha_fs."
status: stable
tags: [proof, text-proof, si-bridge, planck-units, kappa, dqm]
domain: electrodynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/18b-planck-si-bridge.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T13:20:00Z"
---

На ГЦК-решётке $O_2(3)$ изотропный сферический фронт вписан в однотактовый кубооктаэдр с отношением радиусов $\kappa = 1/\sqrt{2}$ ([07b](../claims/07b-cuboctahedron-spheres-and-surface.md)), поэтому макроскопическая скорость света $c$ связана с тактовой скоростью переноса по ребру $c_0 = \ell_P / dt$ соотношением $c = \kappa\,c_0$.

При отождествлении $dh = \ell_P$ расчёт в задаче [размерной лестницы и планковской сшивки](../problems/planck-si-units-ladder.md) даёт точные переходные коэффициенты к единицам СИ:

$$
dt = \kappa\,t_P, \qquad E_0 = \kappa\,E_P, \qquad m_{\arg} = \kappa\,m_P.
$$

Постоянная тонкой структуры $\alpha_{\mathrm{fs}}$ при этом остаётся безразмерной ($[\alpha_{\mathrm{fs}}] = 1$), а элементарный заряд $e_0$ ([определение](../definitions/fine-structure-constant-t.md)) служит переводным множителем от целого числа намотки $n \in \mathbb{Z}$ к кулонам.
