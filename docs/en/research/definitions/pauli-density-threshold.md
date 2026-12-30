# Полупорог плотности Паули P_Pauli(3) = 2048

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Files:** [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean) · [`docs/ru/books/book1-monograph/ch10.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch10.md)

## Prerequisites

- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](../claims/11a-a7-density-ceiling.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](../claims/11b-a6-pauli-ceiling-mixing.md)

**Полупорог плотности Паули $P_{\mathrm{Pauli}}(3)$** — половина потолка плотности четверть-диска $K_P^2 = 4096$ ([11a](../claims/11a-a7-density-ceiling.md)):

$$
P_{\mathrm{Pauli}}(3) := \frac{K_P(3)^2}{2} = \frac{4096}{2} = 2048,
$$

что для целочисленной амплитуды $\mu \in [1, 64]$ эквивалентно порогу $\mu^2 > 2048 \iff \mu \ge 46$ ($45^2 = 2025 < 2048 < 2116 = 46^2$), при котором активируется антиподальный затвор Паули $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md)).

## Dependents

- [Фазовое геодинамо и инверсии магнитного поля на полупороге плотности Паули](../claims/planetary-phase-geodynamo-pauli-flip.md)
- [Релятивистский предел вырождения, масштаб Чандрасекара и остановка коллапса на потолке A7](../claims/relativistic-degeneracy-and-chandrasekhar-limit.md)
- [Инвариант относительной спинорной фазы Δφ = φ₁ − φ₀ и заморозка срабатываний Паули](../claims/spinor-relative-phase-invariant.md)
- [Дискретный аналог критерия Лоусона из одного такта g (счёт 81/512 в M и переход к T)](../next-steps/discrete-lawson-criterion-on-m-from-g.md)
- [Бесфононная кремниевая фотовольтаика: деление синего кванта 441 -> 2 x 882 нм, замок тетрацена 128 и пассивация Паули](../next-steps/singlet-fission-silicon-photovoltaics-128-lock.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
