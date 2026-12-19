---
type: Proof
title: "Текстовое доказательство слоевого разбиения C_13 (1 + 1 + 4 + 7 = 13)"
description: "Разбиение 12 вершин O_2(3) по скалярному произведению <u, v_0> на 1 + 4 + 7."
status: stable
tags: [proof, text-proof, c13, electron-rotor, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/17b-electron-rotor-1-1-4-7.md"
file: "book/sources/chapters/12-floor2.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T04:15:00Z"
---

1. Вершины $O_2(3)$ образованы $12$ векторами с двумя координатами $\pm 1$ и одним нулём, поэтому $\|u\|_2^2 = 2$ для всех $u \in O_2(3)$. В силу транзитивности группы симметрии $O_h$ выберем без ограничения общности опорную вершину $v_0 = (0, 1, 1)$. Тогда квадрат расстояния равен $\|u - v_0\|_2^2 = \|u\|_2^2 + \|v_0\|_2^2 - 2\langle u, v_0 \rangle = 4 - 2\langle u, v_0 \rangle$, что разбивает $12$ вершин оболочки ровно на три слоя:
    - $d_{\mathrm{in}}(V) = 1$ ($\langle u, v_0 \rangle = 2$, $\|u - v_0\|_2^2 = 0$): сама вершина $v_0 = (0, 1, 1)$;
    - $d_{\mathrm{same}}(V) = 4$ ($\langle u, v_0 \rangle = 1$, $\|u - v_0\|_2^2 = 2$): четыре соседа $(1, 1, 0), (-1, 1, 0), (1, 0, 1), (-1, 0, 1)$;
    - $d_{\mathrm{out}}(V) = 7$ ($\langle u, v_0 \rangle \le 0$, $\|u - v_0\|_2^2 \ge 4$): оставшиеся $12 - 1 - 4 = 7$ несмежных внешних вершин.
2. С добавлением центрального узла $1_{\mathrm{core}}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md)) полная мощность кластера равна $N_\varphi = 1 + 1 + 4 + 7 = 13$.
