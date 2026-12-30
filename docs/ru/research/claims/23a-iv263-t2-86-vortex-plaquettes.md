# Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Corollary`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `64/199` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

## Утверждение

При детерминированной эволюции 3D-автомата от канонического начального слова $\mathrm{IV}(3) = 263$ ([08c](08c-a15-iv263-seed.md)) на втором такте $t = 2$ по трём координатным плоскостям $(xy, yz, xz)$ рождается ровно $86$ нетривиальных вихревых плакетов ($n_f \ne 0$) с тождественно нулевой дивергенцией на каждом кубе:

$$
N_{\mathrm{vortex}}(t = 2) = 2N_\varphi + 2N_\varphi + (2N_\varphi + |\triangle|) = 26 + 26 + 34 = |\square|\,N_\varphi + |\triangle| = 86.
$$

## План эксперимента (`ExperimentPlan`): [План CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 и контроль хиральности](../plans/ce-c-01-iv263-3d-plan.md)

*Источник:* [`docs/ru/making-of/vol3-cosmology/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol3-cosmology/ch06.md)

*Критерий фальсификации:* Рождение ненулевого топологического заряда из однородного сдвига без стыка K_3, необращение знака sum n при инверсии 263 -> 7 или разрушение горлышка tau_neck = 256.

*Дизайн (DoE):* `controlled_bitexact_ablation`

*Параметры:* параметры `IV in {263, 7}, grid in {36^3, 48^3, 54^3, 60^3}, t in [0..512]`

Протокол задаёт серию контролируемых 3D-прогонов дискретного автомата:

1.  **Контроль хиральности:** парный запуск от $\mathrm{IV} = 263$ и инвертированного по старшему биту $\mathrm{IV} = 7$ с подсчётом числа вихревых плакетов на $t = 2$ и знака суммарного заряда $\sum n$.
2.  **Масштабная независимость:** сопоставление траекторий до $\tau = 512$ на решётках $36^3, 48^3, 54^3, 60^3$ при фиксированном фазовом классе центра `11`.

## Доказательство (`Computational`): [CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 против IV = 7 и горлышко 256](../proofs/23a-iv263-t2-86-vortex-plaquettes-experimental.md)

*Источник:* [`docs/ru/making-of/vol3-cosmology/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol3-cosmology/ch06.md)

*Критерий фальсификации:* Рождение ненулевого топологического заряда b = 1 из однородного сдвига без стыка K_3, необращение знака sum n при инверсии хиральности 263 -> 7, либо разрушение горлышка tau_neck = 256 на кубах 36^3..60^3.

*План эксперимента:* [План CE-C-01 / CE-C-04: 3D-прогон сида IV(3) = 263 и контроль хиральности](../plans/ce-c-01-iv263-3d-plan.md)

*Параметры:* сид `IV(3) = 263 (control IV = 7)` · параметры `grid in {36^3, 48^3, 54^3, 60^3}, center_class=11, t in [0..512]`

1.  **CE-C-01 (контроль хиральности $\mathrm{IV} = 263$ vs $\mathrm{IV} = 7$):** инверсия старшего бита $b_{\mathrm{chir}}: 1 \mapsto 0$ обращает знак суммарного топологического заряда $\sum n$, а на $t = 2$ рождается ровно $86$ вихревых плакетов.
2.  **CE-C-04 (инвариантность объёма $36^3, 48^3, 54^3, 60^3$):** при фиксированном фазовом классе центра `11` траектория до $\tau = 512$ побитово идентична и проходит через полупериодное горлышко $\tau_{\mathrm{neck}} = 256$.

## Доказательство (`Machine`): [Формальная верификация рождения 86 вихревых плакетов в Lean 4](../proofs/23a-iv263-t2-86-vortex-plaquettes-lean4.md)

*Lean 4:* [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · `iv263_full_3d_lattice_t0_t1_t2_census, t2_vortex_loop_census_and_eta_b_rational`

## Доказательство (`Text`): [Подсчёт 86 вихревых плакетов из IV(3) = 263 на такте t = 2](../proofs/23a-iv263-t2-86-vortex-plaquettes-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

При старте от единственного начального слова $\mathrm{IV}(3) = 263$ ([08c](../claims/08c-a15-iv263-seed.md)) на тактах $t = 0, 1, 2$ детерминированного 3D-шага по [12a](../claims/12a-a10-flux-quantization.md) на каждом плакете вычисляется целое число намотки $n_f = -(d_1 k)_f \in \mathbb{Z}$.

Прямой подсчёт ненулевых плакетов ($n_f \ne 0$) на такте $t = 2$ по трём координатным плоскостям даёт $26 = 2 N_\varphi$ в $xy$, $26 = 2 N_\varphi$ в $yz$ и $34 = 2 N_\varphi + |\triangle|$ в $xz$:

$$
26 + 26 + 34 = 86 = 6 \cdot 13 + 8 = |\square|\,N_\varphi + |\triangle|.
$$

В силу точной нильпотентности $d_2 d_1 = 0$ ([12a](../claims/12a-a10-flux-quantization.md)) дивергенция $n_f$ на каждом элементарном кубе равна нулю.

## Следствия

- [Двухэпоховое прохождение затравки IV(3) = 263 через полупериодное горлышко Паули t = 256 (CE-C-04)](iv263-two-epoch-pauli-bottleneck.md)
- [Барион-фотонное отношение Вселенной eta_B = (45/208) alpha_fs^4](../next-steps/23c-baryon-asymmetry-eta-b.md)
- [Аудит CE-C-04: перепись намоток Эпохи II {61, 11, 1} — конфигурационно-зависимая выборка, а не инвариант 86](../next-steps/ce-c-04-epoch2-census-audit.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
