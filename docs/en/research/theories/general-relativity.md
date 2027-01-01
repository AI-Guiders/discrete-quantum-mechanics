# Общая теория относительности (уравнения Эйнштейна)

!!! info "OKF / OSN Passport"
    - **Type:** `Theory` (`Theory`) · **Domain:** `gravity` · **Sort:** `T` · **Status:** `stable` · **Language:** `ru-RU`
    - **Wikidata / References:** [`Q11452`](https://www.wikidata.org/wiki/Q11452)
    - **Precondition `{P}`:** Длинноволновое осреднение B_N упругой деформации |eps_e| << 1, плотность ниже потолка mu < K_P = 64
    - **Postcondition `{Q}`:** Уравнения Эйнштейна G_mu_nu = 8 pi l_P^2 T_mu_nu, gamma_PPN = 1, две поперечные поляризации (+, x) и горизонтная кривизна Lambda_bubble

## Prerequisites

- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](../claims/20a-gravity-elastic-regge-einstein.md)
- [Равенство gamma_PPN = 1 и отклонение света из тензорного тождества O_2(3)](../claims/20b-gravity-ppn-gamma-1-light-deflection.md)
- [Две поперечные поляризации гравитационных волн (+, x)](../claims/20c-gravitational-waves-two-polarizations.md)
- [Тождественный нуль вакуумной кривизны в сорте M (Lambda_M = 0)](../claims/vacuum-curvature-cancellation-lambda-m.md)
- [Горизонтная кривизна каузального пузыря Lambda_bubble](../claims/causal-bubble-horizon-lambda.md)
- [Несингулярное паулиевское ядро чёрной дыры и фактор сжатия 833](../claims/nonsingular-pauli-black-hole-core.md)

Общая теория относительности в матрёшке теорий возникает как континуальный длинноволновый предел упругой деформации решётки $\Lambda_{\mathrm{FCC}}$ по шаблону Редже:

- **Где работает:** при малых деформациях и плотности ниже потолка $K_P = 64$ воспроизводятся уравнения Эйнштейна ($20a$), параметр $\gamma_{\mathrm{PPN}} = 1$ ($20b$) и две поперечные поляризации гравитационных волн ($20c$).
- **Где ломается (границы $\mathcal{M}$):** отсутствует вакуумная катастрофа ($\Lambda_{\mathcal{M}} \equiv 0$, наблюдаемая $\Lambda_{\mathrm{bubble}}$ задана конечным радиусом пузыря), а в пределе сжатия ($\mu = 64, \Delta\varphi = 256$) сингулярность чёрной дыры заменяется паулиевским полом $D_{\min} = 8192 > 0$.
- **Связь с В. А. Фоком (1955):** в *«Теории пространства, времени и тяготения»* (§ 61, с. 278–279) Фок подчёркивает строго **локальный** характер эквивалентности ускорения и тяготения и невозможность абсолютно твёрдого каркаса (в $\mathcal{M}$ ускорение передаётся через упругую деформацию связей $O_2(3)$), а в § 93 (с. 441–444) сводит выбор координат к **гармоническим условиям** $\partial_\mu(\sqrt{-g}\,g^{\mu\nu}) = 0$ ($\square\psi = g^{\mu\nu}\partial_\mu\partial_\nu\psi$ без первых производных), единственным до преобразования Лоренца на галилеевом фоне. См. [разбор Фока (1955) и открытый тест гармоничности](../next-steps/fock-1955-harmonic-coordinates-and-wavefront.md).

## Dependents

- [В. А. Фок (1955): вывод Лоренца из фронта волны, локальность эквивалентности и гармонические координаты](../next-steps/fock-1955-harmonic-coordinates-and-wavefront.md)

*[FCC]: Face-Centered Cubic lattice
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
