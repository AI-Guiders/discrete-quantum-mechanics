---
type: Proof
title: "Текстовое доказательство стационарности запрета Паули A16"
description: "Инвариантность предиката Паули при сдвиге на Z_512 и точная антисимметрия проекций грани C(phi + 256) = -C(phi), S(phi + 256) = -S(phi)."
status: stable
tags: [proof, text-proof, a16, pauli-exclusion, fermion, dqm]
domain: quantum-dynamics
sort: M
osn_kind: Proof
kind: Text
proves: "claims/11e-a16-pauli-exclusion.md"
file: "book/sources/chapters/08-invariant.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T10:20:00Z"
---

1. **Стационарность предиката Паули:** на $9$-битном фазовом кольце $\mathbb{Z}_{512}$ действие одного такта эволюции в полярном регистре сохраняет обе амплитуды $\mu_0' = \mu_0$, $\mu_1' = \mu_1$ ([09b](../claims/09b-a3-unitarity.md)) и сдвигает обе спинорные фазы на одинаковую величину, сохраняя разность $\varphi_1' - \varphi_0' \equiv \varphi_1 - \varphi_0 \pmod{512}$ ([09c](../claims/09c-a4-spinor-coherence.md)). Следовательно, оба условия предиката Паули — порог плотности компонент $\mu_0^2 > 2048,\ \mu_1^2 > 2048$ и когерентность фаз $|\mathrm{wrap}_{512}(\varphi_1 - \varphi_0)| < 41$ — инвариантны во времени.
2. **Антисимметрия при полупериоде $\Phi_{\mathrm{Pauli}} = 256$:** добавление половины периода кольца $\Phi_{\mathrm{Pauli}} = 256$ тиков к фазе $\varphi$ меняет знак обеих проекций квадратной грани ([04c](../claims/04c-square-face-l1-identity.md)). В самом деле, для $a = \mathrm{wrap}_{512}(\varphi) \in (-256, 256]$:
    - при $a > 0$ имеем $\mathrm{wrap}_{512}(a + 256) = a - 256 \in (-256, 0]$, откуда $C(a + 256) = 128 - (256 - a) = -(128 - a) = -C(a)$;
    - при $a \le 0$ имеем $\mathrm{wrap}_{512}(a + 256) = a + 256 \in (0, 256]$, откуда $C(a + 256) = 128 - (a + 256) = -(128 + a) = -C(a)$.
    Поскольку $S(\varphi) = C(\varphi - 128)$, аналогично выполняется $S(\varphi + 256) = -S(\varphi)$, что воспроизводит фермионную смену знака $e^{i\pi} = -1$, а повторный сдвиг возвращает исходное состояние ($256 + 256 \equiv 0 \pmod{512}$).
