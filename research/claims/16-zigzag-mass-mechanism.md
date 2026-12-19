---
type: Claim
title: "16. Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса"
description: "Инерция и масса покоя в M возникают от внутренних отражений (зигзага) потока Arg-фазы на упругой ячейке K_P; первичный квант m_arg = m_P / sqrt(2) замыкает плотность rho_cell = m_P / l_P^3, а бозон Хиггса — вторичный макрорезонанс."
status: stable
tags: [claim, theorem, mass-mechanism, zigzag, binary-occupancy, higgs, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Theorem
depends_on:
  - definitions/binary-occupancy.md
  - claims/08a-a1-causality.md
  - claims/11a-a7-density-ceiling.md
  - claims/15b-fine-structure-alpha-q-sqrt2.md
book_ref: "book/sources/chapters/05-matter.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-19T21:00:00Z"
---

# 16. Механизм массы покоя: внутренний зигзаг $\mathrm{Arg}$-натяжения

## Утверждение

Инерция и масса покоя $m_{\mathrm{rest}}$ на микроуровне $\mathcal{M}$ не требуют отдельного скалярного поля Хиггса: они возникают как внутреннее запирание энергии локализованного топологического дефекта ([занятая ячейка $b = 1$](../definitions/binary-occupancy.md)) за счёт многократных отражений (зигзага) фазового потока в упругой ячейке $K_P$, а наблюдаемый в $\mathcal{T}$ бозон Хиггса $m_H \approx 125{,}31\ \mathrm{ГэВ}$ является вторичным макрорезонансом на восьмой ступени иерархии ослабления $\alpha_{\mathrm{fs}}^8$.

## Доказательство (`TextProof`)

1. Любой элементарный перенос по $12$ связям $O_2(3)$ идёт с одной и той же тактовой скоростью $c_0 = \Delta x/\Delta t = \sqrt{2}\,c$ ([08a](08a-a1-causality.md)). Когда дефект заперт в ячейке, перенос натыкается на модуль упругости среды $K_P = u_P$ ([11a](11a-a7-density-ceiling.md)) и испытывает внутренние отражения; осреднение этого зигзага макроприбором $\mathcal{T}$ считывается как замедление и масса покоя.
2. Из минимального фазового шага $\Delta\phi_{\min} = 1/2$ рад за такт $\Delta t = t_P/\sqrt{2}$ следуют первичные кванты действия, энергии и массы одного $\mathrm{Arg}$-события:

    $$
    \mathcal{A}_0 = \frac{\hbar}{2}, \qquad E_0 = \frac{\mathcal{A}_0}{\Delta t} = \frac{E_P}{\sqrt{2}}, \qquad m_{\arg} = \frac{E_0}{c^2} = \frac{m_P}{\sqrt{2}}.
    $$

3. Деление $m_{\arg}$ на объём ячейки Вороного $\mathrm{d}V = \ell_P^3/\sqrt{2}$ точно воспроизводит планковскую плотность ячейки без подгоночных констант Юкавы:

    $$
    \rho_{\mathrm{cell}} = \frac{m_{\arg}}{\mathrm{d}V} = \frac{m_P / \sqrt{2}}{\ell_P^3 / \sqrt{2}} = \frac{m_P}{\ell_P^3} = \mu_P.
    $$

4. На масштабе электрослабого порога после $8$ битовых ступеней ослабления $\alpha_{\mathrm{fs}}^8$ ([15b](15b-fine-structure-alpha-q-sqrt2.md)) макроскопическая пена даёт шкалу $v = r^{-1/2}\alpha_{\mathrm{fs}}^8 E_0$ и $m_H^{(\mathrm{bare})} = \kappa^2 v = v/2$, что на $\sim 6{,}89\times 10^{16}$ порядков слабее первичного кванта $E_0$.
