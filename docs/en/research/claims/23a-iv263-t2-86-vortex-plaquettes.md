# 23a. Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Corollary`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`

## Предпосылки (сгенерировано из `depends_on`)

- [08c. Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md)
- [12a. Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)
- [17a. Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)

## Утверждение

При детерминированной эволюции 3D-автомата от канонического начального слова $\mathrm{IV}(3) = 263$ ([08c](08c-a15-iv263-seed.md)) на втором такте $t = 2$ по трём координатным плоскостям $(xy, yz, xz)$ рождается ровно $86$ нетривиальных вихревых плакетов ($n_f \ne 0$) с тождественно нулевой дивергенцией на каждом кубе:

$$
N_{\mathrm{vortex}}(t = 2) = 2N_\varphi + 2N_\varphi + (2N_\varphi + |\triangle|) = 26 + 26 + 34 = |\square|\,N_\varphi + |\triangle| = 86.
$$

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

## Следствия (где используется)

- [23c. Барион-фотонное отношение Вселенной eta_B = (45/208) alpha_fs^4](23c-baryon-asymmetry-eta-b.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [22e. Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md) | [23b. Запрет частиц тёмной материи (D_dark = 0) и голономное гало 16/3](23b-no-dark-matter-and-halo-16-3.md) →
