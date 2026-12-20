---
type: Proof
title: "Вывод тождества храповика floor(+u/D) + floor(-u/D) = -1 и отношений импеданса 25, 587, 833"
description: "Евклидово деление u = q D + r при 0 < r < D и вычисление D_thermal, D_max при mu = 13 и mu = 64."
status: stable
tags: [proof, text-proof, condensed-matter, phase-ratchet, impedance-collapse, dqm]
domain: condensed-matter
sort: M
osn_kind: Proof
kind: Text
proves: "claims/chiral-floor-phase-ratchet-and-plaquette-accumulator.md"
file: "docs/ru/books/book3-engineering/ch06.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:35:00Z"
---

1. Пусть $u = q D + r$ при $0 < r < D$. Тогда $\lfloor u/D \rfloor = q$, а $-u = (-q - 1)D + (D - r)$ с остатком $0 < D - r < D$, откуда $\lfloor -u/D \rfloor = -q - 1$ и сумма за два полутакта тождественно равна $-1$.
2. При однородном сдвиге $41$ имеем $\mathcal{C}_3(41) = 128 - 41 = 87$, поэтому $D_{\mathrm{thermal}}(\mu) = 12 \cdot 87\,\mu^2 + 128\,\mu^2 + 8192 = 1172\,\mu^2 + 8192$: при $\mu = 13$ получаем $1172 \cdot 169 + 8192 = 206\,260$ ($\lfloor 206\,260 / 8192 \rfloor = 25$), при $\mu = 64$ — $1172 \cdot 4096 + 8192 = 4\,808\,704 = 587 \cdot 8192$.
3. В синфазном пределе $\Delta\varphi = 0$ имеем $\mathcal{C}_3(0) = 128$, откуда $D_{\max}(64) = (12 \cdot 128 + 128)\cdot 64^2 + 8192 = 13 \cdot 128 \cdot 4096 + 8192 = 832 \cdot 8192 + 8192 = 833 \cdot 8192 = 6\,823\,936$ (`book3-engineering/ch05.md`–`ch06.md` и `ReversibleComputing.lean`).
