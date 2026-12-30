# Вихрь (сорт M)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Definition` (`Definition`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Файлы:** [`lean/MtCarrier/HolonomyMaxwell.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HolonomyMaxwell.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Сущность:** [Вихрь](../entities/vortex.md)
    - **Парный сорт (T):** [Вихрь (сорт T)](vortex-t.md)

## Предпосылки

- [Число намотки (сорт M)](winding-number-m.md)
- [Голономия (сорт M)](holonomy-m.md)
- [Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)

**Вихрь в сорте $\mathcal{M}$** — локализованный топологический дефект фазового поля на элементарной грани-плакете $f$, где переброс хотя бы одного частного ветви $k_e = \pm 1$ даёт ненулевое [число намотки](winding-number-m.md) $n_f \in \mathbb{Z} \setminus \{0\}$ и ненулевую [плакетную голономию](holonomy-m.md) $B_f = 512\,n_f$.

В силу дискретного закона Гаусса $\sum_{f \in \partial\mathrm{cube}} n_f \equiv 0$ ([12a](../claims/12a-a10-flux-quantization.md)) вихревые плакеты в $\Lambda_{\mathrm{FCC}}$ не могут обрываться внутри ячейки и выстраиваются в замкнутые вихревые нити (кольца), стабилизированные потолком плотности $\rho_q \le 4096$ и каузальным пределом скорости.

Проекция в сорт макроприбора: [Вихрь (сорт $\mathcal{T}$)](vortex-t.md).

## Следствия

- [Теорема A11: топологическая устойчивость вихрей](../claims/12b-a11-vortex-stability.md)
- [Структура электрона: 13-узловой лептонный ротор (1 + 1 + 4 + 7)](../claims/17b-electron-rotor-1-1-4-7.md)
- [Снятие вихревой сингулярности на решётке O_2(3)](../claims/vortex-singularity-regularization.md)
- [Постоянная тонкой структуры α_fs (сорт M)](fine-structure-constant-m.md)
- [Вихрь (сорт T)](vortex-t.md)
- [Электрон](../entities/electron.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
