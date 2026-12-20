# Машинное доказательство изотропии и единственности O_2(3) в Lean 4

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Теорема:** `cuboctahedron_unique_isotropic_shell_d3`

- `cuboctahedron_unique_isotropic_shell_d3` (`lean/MtCarrier/Spec.lean`) — исчерпывающая проверка всех $7$ непустых объединений орбит $(b_1, b_2, b_3)$ окрестности Мура, доказывающая единственность оболочки `O_2(3)` ($z = 12$) при условии изотропии и делимости бюджета фазы.
- `cuboctahedron_second_moment_isotropy_tensor` (`lean/MtCarrier/ContinuumPhysics.lean`) — формальное доказательство скалярной изотропии тензора второго момента на `O_2(d)` по `CatalanLaw`.
