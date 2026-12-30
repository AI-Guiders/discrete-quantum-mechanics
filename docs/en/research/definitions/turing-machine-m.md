# Физическая машина Тьюринга ФМТ (сорт M)

!!! info "OKF / OSN Passport"
    - **Type:** `Definition` (`Definition`) · **Domain:** `model-theory` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Entity:** [Машина Тьюринга](../entities/turing-machine.md)
    - **Paired sort (T):** [Абстрактная машина Тьюринга АМТ (сорт T)](turing-machine-t.md)

## Prerequisites

- [Отсутствие внешней памяти у физической природы](../claims/02a-no-external-memory.md)
- [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](../claims/post-completeness-and-3sat-channel-branching.md)

**Физическая машина Тьюринга (ФМТ)** — внутренний вычислитель сорта $\mathcal{M}$ на конечных $72$-битных двухтактовых ячейках $B_2(3)$ решётки $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ без внешней ленты и без произвольной адресации памяти:

- обладает функциональной полнотой Поста на булевых полюсах $\{0, 256\}$;
- реализует прямую и обратную эволюцию за линейное время $T_{\mathrm{sim}}(V, N) = O(V \cdot N)$.

## Dependents

- [Барьер алгебризации (Aaronson–Wigderson)](algebrization-barrier.md)
- [Барьер естественных доказательств (Razborov–Rudich)](natural-proofs-barrier.md)
- [Барьер релятивизации (Baker–Gill–Solovay)](relativization-barrier.md)
- [Абстрактная машина Тьюринга АМТ (сорт T)](turing-machine-t.md)

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
