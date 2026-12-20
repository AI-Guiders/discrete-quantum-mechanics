---
type: Proof
title: "Текстовый вывод CKM и моментов нуклонов из M_hat = 4^2 + 9^2"
description: "Гауссова факторизация 97 = 4^2 + 9^2 в Z[i] на 2 N_phi = 26, расчёт lambda = 35/156, A = 5/6 и точных рациональных моментов протона 67/24 и нейтрона -23/12."
status: stable
tags: [proof, text-proof, ckm, nucleon, standard-model, dqm]
domain: quantum-dynamics
sort: M->T
osn_kind: Proof
kind: Text
proves: "claims/17c-baryon-clique-k3-and-ckm.md"
file: "book/sources/chapters/06-si-sm.tex"
language: ru-RU
generated:
  by: opencode/gemini-4-hydrogen
  at: "2026-12-20T09:15:00Z"
---

1. **Гауссова факторизация $\hat M = 97$ и вершина треугольника унитарности:** по [15a](../claims/15a-coulomb-force-channels-m97.md) число каналов силы равно $\hat M = 97$, которое в гауссовом кольце $\mathbb{Z}[i]$ единственным образом (с точностью до ассоциирования и сопряжения) раскладывается на сумму квадратов внутреннего ветвления квадратной грани $d_{\mathrm{in}}(\square) = 4$ и разрядности регистра $\mathrm{mod\_bits} = 9$:

    $$
    \hat M = 4^2 + 9^2 = (4 + 9i)(4 - 9i) = 97.
    $$

    Нормировка на удвоенный по спину $13$-узловой кластер $2N_\varphi = 26$ даёт комплексную координату вершины треугольника унитарности:

    $$
    \bar\rho + i\bar\eta = \frac{4 + 9i}{26}, \qquad
    \bar\rho = \frac{2}{13} \approx 0{,}1538, \qquad
    \bar\eta = \frac{9}{26} \approx 0{,}3462, \qquad
    \gamma = \arctan\!\left(\frac{9}{4}\right) \approx 66{,}04^\circ.
    $$

2. **Параметры Вольфенштейна $\lambda$ и $A$:** при кванте упаковки $\delta_{\mathrm{pack}} = \kappa^2 / z = (1/2) / 12 = 1/24$ на трёх ортогональных плоскостях клики $K_3$ ($d = 3$, $N_\varphi = 13$):

    $$
    \lambda = \frac{d}{N_\varphi}\left(1 - \frac{d - 1}{d}\,\delta_{\mathrm{pack}}\right) = \frac{3}{13}\left(1 - \frac{2}{3}\cdot\frac{1}{24}\right) = \frac{3}{13}\cdot\frac{35}{36} = \frac{35}{156} \approx 0{,}22436, \qquad
    A = \frac{z - 2}{z} = \frac{10}{12} = \frac{5}{6} \approx 0{,}8333.
    $$

3. **Магнитные моменты нуклонов:** при мантиссе $K_P = 64$, размерности $d = 3$ и $\delta_{\mathrm{pack}} = 1/24$ дипольный момент протона равен $\mu_p / \mu_N = (K_P + d)\,\delta_{\mathrm{pack}} = \frac{64 + 3}{24} = \frac{67}{24} \approx 2{,}7917$. В силу изоскалярной доли мягкой грани $\mu_p + \mu_n = \frac{d_{\mathrm{soft}}}{d_{\mathrm{soft}} + 1}\,\mu_N = \frac{7}{8}\,\mu_N$ момент нейтрона равен:

    $$
    \frac{\mu_n}{\mu_N} = \frac{7}{8} - \frac{67}{24} = \frac{21 - 67}{24} = -\frac{46}{24} = -\frac{23}{12} \approx -1{,}9167.
    $$
