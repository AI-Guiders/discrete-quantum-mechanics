---
type: Claim
title: "Конечность суммы по путям Фейнмана на решётке без УФ-расходимостей"
description: "За N тактов на O_2(3) x Z/512Z сумма по путям Фейнмана конечна, а на параболе действия 480 вычетов аннигилируют с шагом 256, оставляя 32 стационарные траектории с суммой Френеля 2048."
status: stable
tags: [claim, theorem, quantum-dynamics, feynman-path-integral, uv-finiteness, fresnel, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/26e-discrete-fresnel-gauss-sums-and-parseval.md
  - claims/11b-a6-pauli-ceiling-mixing.md
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-21T06:00:00Z"
---

Сумма амплитуд переходов по причинным светоподобным путям за $N$ тактов на решётке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ строго конечна без ультрафиолетовых расходимостей: на квадратичной параболе действия из $512$ вычетов кольца ровно $480$ осциллирующих вычетов попарно аннигилируют за счёт полупериодного сдвига $\Phi_{\mathrm{Pauli}} = 256$, а $32$ стационарные траектории на биссектрисе $K_P = 64$ дают конечную целочисленную сумму Френеля:

$$
\sum_{\varphi \in \mathbb{Z}/512\mathbb{Z}} \chi_{\mathrm{quad}}(\varphi) = 32 \cdot 64 = 2048.
$$
