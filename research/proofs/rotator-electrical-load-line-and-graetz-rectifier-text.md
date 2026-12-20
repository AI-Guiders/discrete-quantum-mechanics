---
type: Proof
title: "Вывод нагрузочной параболы 64^2 - (64 - k)^2, сумм выпрямителей и компенсации 12 катушек"
description: "Алгебраическое выделение полного квадрата на [0, 128], нечётность C_3 * S_3 на Z_512 и баланс углов соседей на O_2(3)."
status: stable
tags: [proof, text-proof, electrodynamics, electrical-engineering, graetz-bridge, dqm]
domain: electrodynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/rotator-electrical-load-line-and-graetz-rectifier.md"
file: "docs/ru/books/book3-engineering/ch02.md"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T17:34:00Z"
---

1. При $0 \le k \le 128$ имеем $\mathcal{C}_3(k) = 128 - k$ и $\mathcal{S}_3(k) = k$, откуда $(128 - k)k = 128k - k^2 = 64^2 - (64 - k)^2 \le 4096$ с равенством при $k = 64$.
2. При замене $\varphi \mapsto -\varphi \pmod{512}$ функция $\mathcal{C}_3$ чётна, а $\mathcal{S}_3$ нечётна, поэтому $\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\mathcal{S}_3(\varphi) = 0$; сдвиг на полупериод $256 = 384 - 128$ меняет знак $\mathcal{C}_3(\psi + 256) = -\mathcal{C}_3(\psi)$.
3. На положительном полупериоде $\varphi \in [0, 256]$ треугольная волна $\mathcal{S}_3(\varphi) = 128 - |\varphi - 128|$ имеет сумму $128 + 2\sum_{m=1}^{127} m = 128 + 127 \cdot 128 = 128^2 = 16\,384$ ($16\,384 / 512 = 32$); учёт обоих полупериодов удваивает сумму до $32\,768$ ($32\,768 / 512 = 64$).
4. Относительно выбранной пары антиподов $\pm v_0 \in O_2(3)$ остальные $10$ вершин разбиваются на $4$ ближайших соседа ($\cos\theta = +1/2$), $2$ экваториальных ($\cos\theta = 0$) и $4$ антисоседа ($\cos\theta = -1/2$), что зануляет перекрёстную индуктивность (`book3-engineering/ch02.md` и `HardwarePhotovoltaics.lean`).
