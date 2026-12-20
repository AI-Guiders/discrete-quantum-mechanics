---
type: Proof
title: "Вывод когерентного схлопывания барьера при A_coh = 139"
description: "Расчёт C(139) = -11 из леммы 04c, неравенство 12 * (-11) = -132 <= -128 и срабатывание защитного пола D >= eps = 8192."
status: stable
tags: [proof, text-proof, chemistry, barrier-collapse, coherent-139, dqm]
domain: chemistry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/22e-coherent-barrier-collapse-139.md"
file: "book/sources/chapters/course/05-stage5-chemistry.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T16:10:00Z"
---

В силу [04c](../claims/04c-square-face-l1-identity.md) для сдвига $A_{\mathrm{coh}} = Q_\square + (|O_2(3)| - 1) = 128 + 11 = 139 \in (128, 256]$ проекция квадратной грани равна:

$$
C(139) = 128 - 139 = -11.
$$

Для минимального целого $A > 128$ сумма по $12$ лучам звезды $O_2(3)$ удовлетворяет $12\,(128 - A) \le -128 \iff A - 128 \ge \lceil 128/12 \rceil = 11$, откуда $A_{\mathrm{coh}} = 139$ — наименьший такой угол, дающий:

$$
12 \cdot C(139) = 12 \cdot (-11) = -132 \le -128 = -Q_\square.
$$

При когерентном выравнивании всех $12$ лучей на $A_{\mathrm{coh}} = 139$ отрицательный вклад $12\,C(139) = -132$ перевешивает положительный барьер $Q_\square = 128$ в числителе голономного импеданса (а при больших $\mu \le K_P = 64$, [11a](../claims/11a-a7-density-ceiling.md)), сбрасывая знаменатель до защитного квантового пола $\varepsilon = K_P Q_\square = 64 \cdot 128 = 8192$.
