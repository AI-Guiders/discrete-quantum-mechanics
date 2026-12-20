---
type: Claim
title: "Сверка переброса фазовой ветви на O_2(3) и кликах K_3 с КХД-инстантонами (ATLAS 3.5 sigma)"
description: "Рабочая гипотеза: локализованный переброс ветви голономии k_e -> k_e +- 1 через порог Паули 256 на 12-лучевой оболочке O_2(3), сцепляющий барионные 3-клики K_3 и квадратные грани, порождает изотропную разрядку с D_DD -> 1, 4 активными ароматами и потолком затвора n_max = 6 (сверка с ATLAS arXiv:2611.22092v2)."
status: draft
tags: [next-steps, hypothesis, instanton, qcd, atlas, k3, branch-flip, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Hypothesis
wikidata: "Q1192916"
depends_on:
  - claims/07-cuboctahedron-laplacian-isotropy.md
  - claims/12a-a10-flux-quantization.md
  - claims/12b-a11-vortex-stability.md
  - claims/17a-c13-clique-atlas-k4-k5.md
  - claims/energy-operator-spectrum-0-to-6-squares.md
  - claims/quark-mass-ladder-six-flavors.md
  - claims/alpha-s-ir-threshold-and-dimensional-transmutation.md
  - definitions/cuboctahedron-o2-3.md
source_url: "https://arxiv.org/abs/2611.22092"
language: ru-RU
generated:
  by: opencode-go/gemini-4-argon
  at: "2026-12-20T16:30:00Z"
---

## Экспериментальные параметры поиска ATLAS (`arXiv:2611.22092v2`)

В первом прямом поиске КХД-инстантонов на БАК в $pp$-столкновениях при $\sqrt{s} = 13\text{ ТэВ}$ и сверхнизкой светимости $1{,}6\ \text{nb}^{-1}$ ($\langle\mu\rangle = 0{,}028$, [`arXiv:2611.22092v2`](https://arxiv.org/abs/2611.22092)) зафиксирован избыток низкомассовых изотропных событий со значимостью **$3{,}5\sigma$** ($\sigma_{\mathrm{vis}} = 2{,}4 \pm 0{,}7\ \mu\text{b}$):

- сигнал сосредоточен в мягком окне поперечных импульсов треков $10 < S_T < 20\text{ ГэВ}$ (при $20 < S_T < 40\text{ ГэВ}$ вклад падает более чем в $30$ раз и совместим с нулём);
- события выделяются узкой полосой псевдобыстрот $\langle|\Delta\eta|\rangle$ и систематическим избытком при больших значениях 3D-сферичности $D_{\mathrm{DD}} = 27\,\lambda_1\lambda_2\lambda_3 \in [0, 1]$ для собственных чисел тензора импульсов $S^{\alpha\beta} = \sum_i p_i^\alpha p_i^\beta / \sum_i \mathbf{p}_i^2$;
- для полуклассического перехода $gg \to u\bar{u}d\bar{d}s\bar{s}c\bar{c} + N_g g$ обратный размер инстантона лежит в окне $\langle 1/\rho \rangle \in [1{,}6;\; 3{,}1]\text{ ГэВ}$, а среднее число глюонов — $\langle N_g \rangle \in [5{,}5;\; 6{,}8]$.

## Аналитические точки стыковки с DQM

1. **Разграничение мировой трубки и локализованного переброса:** устойчивый вихрь $n_f \ne 0$ ([квантование потока](../claims/12a-a10-flux-quantization.md), [устойчивость вихрей](../claims/12b-a11-vortex-stability.md)) является 3D-пространственной нитью ($\operatorname{div}_{\mathrm{cube}} n_f \equiv 0$ в силу $d_2 \circ d_1 = 0$), а дискретным аналогом инстантона служит локализованный в $(x, t)$ акт смены топологического сектора $k_e \to k_e \pm 1$ при переходе разности фаз через разрез Паули $\Phi_{\mathrm{Pauli}}(3) = 256$.
2. **Сцепление с барионными кликами $K_3$:** на поверхности кубооктаэдра $O_2(3)$ ([кликовый атлас $\mathcal{C}_{13}$](../claims/17a-c13-clique-atlas-k4-k5.md)) каждое из $24$ поверхностных рёбер разделяет ровно одну треугольную барионную грань $K_3 \in 8\triangle$ и одну квадратную грань $\square \in 6\square$, поэтому переброс ветви $k_e \to k_e \pm 1$ одновременно перестраивает сильный ($K_3$) и калибровочный секторы.
3. **Изотропный предел $D_{\mathrm{DD}}(O_2(3)) = 1$:** из тождества второго момента оболочки $O_2(3)$ $\sum_{a=1}^{12} e_a^\alpha e_a^\beta = 8\,\delta^{\alpha\beta}$ при $\sum_{a=1}^{12} \|\mathbf{e}_a\|^2 = 24$ ([изотропия лапласиана](../claims/07-cuboctahedron-laplacian-isotropy.md)) следует, что равномерная разрядка локализованного топологического сброса по $12$ каналам $O_2(3)$ имеет тензор сферичности $S^{\alpha\beta} = \frac{1}{3}\delta^{\alpha\beta}$ ($\lambda_1 = \lambda_2 = \lambda_3 = 1/3$) и $D_{\mathrm{DD}} = 27\,(1/3)^3 = 1$ без кубической анизотропии.
4. **Число активных ароматов и потолок множественности затвора:** окно $\langle 1/\rho \rangle \in [1{,}6;\; 3{,}1]\text{ ГэВ}$ попадает строго между выведенными в [лестнице масс кварков](../claims/quark-mass-ladder-six-flavors.md) порогами $m_c = \frac{4}{3}m_p \approx 1{,}25\text{ ГэВ}$ и $m_b = \frac{7}{3}\alpha_{\mathrm{fs}}v \approx 4{,}18\text{ ГэВ}$ (оставляя активными ровно $4$ аромата $u, d, s, c$), а среднее число глюонов $\langle N_g \rangle \in [5{,}5;\; 6{,}8]$ на пороге переброса $256$ совпадает с потолком энергетического спектра затвора одной ячейки $n_{\max} = \lfloor 256 / 41 \rfloor = 6 = |\square(3)|$ ([спектр оператора энергии](../claims/energy-operator-spectrum-0-to-6-squares.md)).

## Открытый шаг (причина статуса `draft`)

Требуется вывести абсолютное видимое сечение порождения перебросов ветви $\sigma_{\mathrm{vis}}$ в $pp$-столкновениях при $\sqrt{s} = 13\text{ ТэВ}$ путём сшивки локального порога переброса на $\mathcal{C}_{13}$ с партонной (глюонной) светимостью протона при малых $x$ и сверить с измеренным $\sigma_{\mathrm{vis}} = 2{,}4 \pm 0{,}7\ \mu\text{b}$.
