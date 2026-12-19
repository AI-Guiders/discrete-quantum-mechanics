---
type: Claim
title: "15b. Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137"
description: "По инвариантам M_hat = 97, kappa = 1/sqrt(2) и d_soft = 7 дробно-рациональный анзац даёт alpha_fs^-1 = 137.035999187... ∈ Q(sqrt(2)) с машинно доказанной в Lean 4 целой частью 137."
status: stable
tags: [claim, theorem, alpha, fine-structure-constant, q-sqrt2, dqm]
domain: electrodynamics
sort: M
osn_kind: Theorem
depends_on:
  - claims/15a-coulomb-force-channels-m97.md
  - definitions/fine-structure-constant-m.md
lean_ref: "lean/MtCarrier/ContinuumPhysics.lean"
book_ref: "book/sources/chapters/07-alpha.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T20:00:00Z"
---

# 15b. Алгебраическая формула $\alpha_{\mathrm{fs}} \in \mathbb{Q}(\sqrt{2})$ и целая часть $\lfloor\alpha_{\mathrm{fs}}^{-1}\rfloor = 137$

## Утверждение

По чисто геометрическим инвариантам однотактового кубооктаэдра $O_2(3)$ — отношению вписанной и описанной сфер $\kappa = R_{\mathrm{in}}/R_{\mathrm{out}}$, числу вершин $z = |O_2(3)|$, показателю мягкой грани $d_{\mathrm{soft}} = (1 - \kappa^6)/\kappa^6$ и числу каналов силы $\hat M = 1 + z/\kappa^6$ ([15a](15a-coulomb-force-channels-m97.md)) — постоянная тонкой структуры задаётся в поле $\mathbb{Q}(\kappa)$ без единой эмпирической константы или подгоночного числа:

$$
\alpha_{\mathrm{fs}}
= \frac{d_{\mathrm{soft}}\,\hat M^{2}\,\kappa\,\bigl(d_{\mathrm{soft}}\,\hat M + \kappa\bigr)}
       {d_{\mathrm{soft}}^{2}\,\hat M^{4} - d_{\mathrm{soft}}\,\hat M\,\kappa^{3} - (d_{\mathrm{soft}} + 1)}.
$$

В $d = 3$ ($\kappa = 1/\sqrt{2}$, $z = 12 \implies d_{\mathrm{soft}} = 7$, $\hat M = 97$) это алгебраическое число поля $\mathbb{Q}(\sqrt{2})$ даёт $\alpha_{\mathrm{fs}}^{-1} = 137{,}03599918685\ldots$ (отклонение $+7{,}2\times 10^{-11}$ от CODATA-2022) и точную целую часть $\lfloor\alpha_{\mathrm{fs}}^{-1}\rfloor = 137$.

## Доказательство и эпистемический статус (`TextProof`)

1. **Вынужденные аргументы:** $\hat M = 97$ доказано в [15a](15a-coulomb-force-channels-m97.md); $\kappa^2 = 1/2$ следует из геометрии $O_2(3)$; отсюда $d_{\mathrm{soft}} = (1 - \kappa^6)/\kappa^6 = 7$ (доля мягкой грани $U = d_{\mathrm{soft}}/(d_{\mathrm{soft}} + 1) = 7/8$) является точным равенством в $\mathbb{Q}$.
2. **Рационализация и целая часть (Lean 4):** представление $\alpha_{\mathrm{fs}}^{-1}$ в виде $(P_{\mathrm{rat}} + Q_{\mathrm{rat}}\sqrt{2})/D_{\mathrm{rat}}$ и строгие неравенства $137 < \alpha_{\mathrm{fs}}^{-1} < 138$ формально доказаны в `alpha_fs_exact_z_sqrt2_canonical_form_and_floor_137` (`lean/MtCarrier/ContinuumPhysics.lean`) для произвольного $d$ по `CatalanLaw`.
3. **Эпистемическая граница (статус анзаца):** как явно отмечено в `book/sources/chapters/07-alpha.tex`, конкретный вид дробно-рациональной функции от $(\hat M, \kappa, d_{\mathrm{soft}})$ является **мотивированным анзацем разложения**, а не единственно возможным выводом из локальной динамики; проверяется он численным согласием с CODATA-2022 ($+0{,}00007\ \mathrm{ppm}$) при отсутствии подгоночных параметров.
