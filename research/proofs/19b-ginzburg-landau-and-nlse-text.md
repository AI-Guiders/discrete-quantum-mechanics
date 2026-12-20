---
type: Proof
title: "Вывод функционала Гинзбурга–Ландау и НУШ с диссипацией осреднения"
description: "Вариация F_GL[Phi] по Phi* с интегрированием по частям на фиксированной границе dV и добавка вязкости nu_CA от B_N."
status: stable
tags: [proof, ginzburg-landau, nlse, schrodinger, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/19b-ginzburg-landau-and-nlse.md"
file: "book/sources/chapters/04-macro.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T07:15:00Z"
---

1. **Построение функционала $\mathcal{F}_{\mathrm{GL}}[\Phi]$:** медленное поле $\Phi = \mathcal{B}_N z$ преобразуется глобальным сдвигом фазы $\mathrm{U}(1)$ ([11d](../claims/11d-a14-u1-cpt-symmetry.md)) как $\Phi \mapsto \Phi e^{i\theta}$. Инвариантность плотности свободной энергии от $\theta$ и малость старших производных после $\mathcal{B}_N$ оставляют в разложении лишь $|\Phi|^2$, ведущий член насыщения фазы $|\Phi|^4$ (при $\rho_E \ll K_P$) и первый градиент $|\nabla\Phi|^2$:

    $$
    \mathcal{F}_{\mathrm{GL}}[\Phi] = \mathcal{F}_0 + \int_V \left(\alpha|\Phi|^2 + \frac{\beta}{2}|\Phi|^4 + \frac{\hbar^2}{2m}|\nabla\Phi|^2\right)\mathrm{d}^3 x.
    $$

2. **Первая вариация и обратимое НУШ:** при вариации $\Phi^* \mapsto \Phi^* + \delta\Phi^*$ с фиксированными данными на границе $\partial V$ интегрирование градиентного слагаемого по частям $\int_V \nabla\Phi\cdot\nabla\delta\Phi^*\,\mathrm{d}^3 x = -\int_V (\nabla^2\Phi)\,\delta\Phi^*\,\mathrm{d}^3 x$ даёт:

    $$
    \frac{\delta\mathcal{F}_{\mathrm{GL}}}{\delta\Phi^*} = \alpha\Phi - \frac{\hbar^2}{2m}\nabla^2\Phi + \beta|\Phi|^2\Phi.
    $$

    Подстановка в динамическое уравнение $i\hbar\,\partial_t\Phi = \delta\mathcal{F}_{\mathrm{GL}}/\delta\Phi^*$ даёт консервативное нелинейное уравнение Шрёдингера.
3. **Диссипация осреднения $\nu_{\mathrm{CA}}\nabla^2\Phi$:** поскольку оператор макроизмерения $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md)) отбрасывает мелкомасштабные моды (не инъективен на $\mathcal{T}$), учёт крупномасштабного огрубления добавляет к проекции в $\mathcal{T}$ эффективную кинематическую вязкость $\nu_{\mathrm{CA}}\nabla^2\Phi$ при сохранении строгой биективности закона $g$ в $\mathcal{M}$.
