---
type: Proof
title: "Вывод закона сохранения импульса из трансляционной инвариантности FCC"
description: "Трансляционная симметрия решётки Lambda_FCC, разложение по модам Бриллюэна (квазиимпульс mod G_FCC) и макроскопический баланс d_t pi_i + d_j sigma_ij = 0."
status: stable
tags: [proof, conservation-law, momentum, fcc, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/21b-conservation-of-momentum.md"
file: "book/sources/chapters/05-matter.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T11:05:00Z"
---

По [08b](../claims/08b-a2-locality.md) оператор шага эволюции $g$ полностью локален на $13$-узловом ядре $B_1(3) = \{0\} \cup O_2(3)$ и одинаков во всех узлах ГЦК-решётки $\Lambda_{\mathrm{FCC}}$ (коммутирует с любым решёточным сдвигом $T_{\mathbf{a}} \Psi(x) := \Psi(x - \mathbf{a})$ при $\mathbf{a} \in \Lambda_{\mathrm{FCC}}$).

Поскольку $g$ и $T_{\mathbf{a}}$ перестановочны, собственные пространства оператора сдвига $T_{\mathbf{a}}$ инвариантны относительно эволюции $g$. В разложении по плоским волнам $e^{i\mathbf{k}\cdot\mathbf{x}}$ сдвиг $T_{\mathbf{a}}$ действует умножением на $e^{-i\mathbf{k}\cdot\mathbf{a}}$, где волновой вектор $\mathbf{k}$ определён однозначно лишь с точностью до векторов обратной решётки $\mathbf{G}_{\mathrm{FCC}}$ (условие $e^{i\mathbf{G}\cdot\mathbf{a}} = 1$). Отсюда на микроуровне $\mathcal{M}$ сохраняется полный квазиимпульс в первой зоне Бриллюэна:

$$
\mathbf{p} = n\,\mathbf{p}_0 + \hbar\mathbf{k}, \qquad \Delta_t \mathbf{p} \equiv \mathbf{0} \pmod{\mathbf{G}_{\mathrm{FCC}}}.
$$

При переходе в сорт $\mathcal{T}$ с помощью оператора $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md)) на масштабах $\chi \ll 1$ мелкомасштабные моды переброса ($n \ne 0$) подавляются, а центральная симметрия $-O_2(3) = O_2(3)$ обнуляет нечётные моменты, оставляя дивергентную форму локального баланса импульса:

$$
\partial_t \pi_i + \partial_j \sigma_{ij} = 0.
$$
