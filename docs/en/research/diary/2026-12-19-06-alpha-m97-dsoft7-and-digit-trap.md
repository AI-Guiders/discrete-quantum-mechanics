# 2026-12-19: Счёт каналов M_hat = 97, мягкая грань d_soft = 7 и ловушка знаков

!!! info "OKF / OSN Passport"
    - **Type:** `Note` (`Observation`) · **Status:** `stable` · **Language:** `ru-RU`
    - **Files:** [`book/sources/chapters/07-alpha.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/07-alpha.tex) · [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean)

## Prerequisites

- [Теорема M_hat = 97: полное число каналов кулоновской силы](../claims/15a-coulomb-force-channels-m97.md)
- [Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](../claims/15b-fine-structure-alpha-q-sqrt2.md)

Перелом произошёл, когда $\alpha_{\mathrm{fs}}$ определили на микроуровне как долю первичного кванта силы между двумя вихрями. Счёт каналов в однотактовом кластере дал $\hat M = 1 + z/\kappa^6 = 1 + 12 \times 8 = 97$ ([15a](../claims/15a-coulomb-force-channels-m97.md "")), а сферическое приближение $\alpha_0 = \kappa/\hat M$ сразу вывело на $\alpha_0^{-1} = 97\sqrt{2} \approx 137{,}179$. Учёт гранёности кубооктаэдра с $d_{\mathrm{soft}} = (1 - \kappa^6)/\kappa^6 = 7$ внешними связями вершины привёл к точной алгебраической формуле в $\mathbb{Q}(\sqrt{2})$ без единого подгоночного числа ([15b](../claims/15b-fine-structure-alpha-q-sqrt2.md "")).


При этом путь принёс жёсткий урок верификации: в одной из ранних записей из-за неэквивалентной перестановки в знаменателе проскочило ошибочное `137.035999074` вместо точного `137.035999187...`. После этого каноническую форму зафиксировали строго через геометрию $(\hat M, \kappa, d_{\mathrm{soft}})$ и закрепили рационализацией в Lean 4 (`alpha_fs_exact_z_sqrt2_canonical_form_and_floor_137`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
