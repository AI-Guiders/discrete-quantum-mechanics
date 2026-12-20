---
type: Definition
title: "Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты"
description: "Кусочно-линейный вектор состояния ротатора u_Q(phi) = (C_Q(phi), S_Q(phi))^T на окружности S_{L^1}(Q) в норме L^1 (L^1-ромбе) и симплектический поворот J на четверть периода."
status: stable
tags: [definition, rotator, z4q, l1-diamond, dqm]
domain: foundations
sort: M
osn_kind: Definition
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T18:00:00Z"
---

Для произвольного положительного целого четверть-периода $Q \in \mathbb{N}_+$ на циклическом фазовом кольце $\mathbb{Z}_{4Q}$ **окружностью радиуса $Q$ в норме $L^1$** ($L^1$-ромбом, топологически — квадратом) называется множество целочисленных точек

$$
S_{L^1}(Q) := \bigl\{(x, y) \in \mathbb{Z}^2 : |x| + |y| = Q\bigr\}.
$$

Вектор состояния дискретного ротатора $\mathbf{u}_Q(\varphi)$ определяется кусочно-линейным обходом четырёх квадрантов $S_{L^1}(Q)$:

$$
\mathbf{u}_Q(\varphi) = \begin{pmatrix} \mathcal{C}_Q(\varphi) \\ \mathcal{S}_Q(\varphi) \end{pmatrix} \in [-Q, +Q]^2, \qquad
\|\mathbf{u}_Q(\varphi)\|_1 = |\mathcal{C}_Q(\varphi)| + |\mathcal{S}_Q(\varphi)| \equiv Q.
$$

В первом квадранте ($0 \le \varphi \le Q$) компоненты линейны: $\mathcal{C}_Q(\varphi) = Q - \varphi$, $\mathcal{S}_Q(\varphi) = \varphi$, а продолжение на все квадранты задаётся действием симплектической матрицы поворота $J \in \mathrm{SL}_2(\mathbb{Z})$ на четверть периода $Q$:

$$
\mathbf{u}_Q(\varphi + Q) = J\,\mathbf{u}_Q(\varphi) = \begin{pmatrix} -\mathcal{S}_Q(\varphi) \\ +\mathcal{C}_Q(\varphi) \end{pmatrix}, \qquad
J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}, \qquad J^2 = -I_2.
$$

Целочисленный полярный радиус $M$ и фазовый угол $\varphi$ для декартова вектора $\mathbf{x} = (X, Y)^{\mathsf{T}} = M\,\mathbf{u}_Q(\varphi)$ определяются через $L^1$-норму $\|\mathbf{x}\|_1 = |X| + |Y|$.
