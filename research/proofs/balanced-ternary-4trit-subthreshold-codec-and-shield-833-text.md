---
type: Proof
title: "Вывод биекции [-40, +40] <-> {-1, 0, +1}^4, бабочки Грея и порога экранирования 6 823 936"
description: "Троичное разложение u = dphi + 40 в [0, 80], линейность S_3 на [-128, 128] и оценка знаменателя D_max(64)."
status: stable
tags: [proof, text-proof, model-theory, balanced-ternary, subthreshold-codec, dqm]
domain: model-theory
sort: M
osn_kind: Proof
kind: Text
proves: "claims/balanced-ternary-4trit-subthreshold-codec-and-shield-833.md"
file: "docs/ru/books/book1-monograph/ch10.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:38:00Z"
---

1. Сдвиг $u = \Delta\varphi + 40$ переводит $[-40, +40]$ в $[0, 80] = [0, 3^4 - 1]$; однозначная запись $u$ в системе счисления по основанию $3$ с цифрами $d_k \in \{0, 1, 2\}$ и сдвигом $t_k = d_k - 1 \in \{-1, 0, +1\}$ даёт искомую биекцию. Поскольку $|\Delta\varphi| \le 40 < 41 \le 128$, имеем $\hat{n}_E(\Delta\varphi) = \lfloor |\Delta\varphi|/41 \rfloor = 0$ и $\mathcal{S}_3(\Delta\varphi) = 128 - |128 - \Delta\varphi| = \Delta\varphi$.
2. Разбиение $9$-битного фазового индекса на два старших квадрантных бита $(q_1, q_0)$ и $7$-битную мантиссу $m_7 \in [0, 127]$ с дополнением $128 - m_7$ воспроизводит знаки и величины $(\mathcal{C}_3, \mathcal{S}_3)$ на всём $\mathbb{Z}_{512}$.
3. При $\mu = 64$ и $\Delta\varphi = 0$ имеем $D_{\mathrm{shield,\max}} = 833 \cdot 8192 = 6\,823\,936$ и $\mathcal{J}_{\max} = 64^2 \cdot 128 = 524\,288$ (`book1-monograph/ch10.md`, `ReversibleComputing.lean` и `HardwarePhotovoltaics.lean`).
