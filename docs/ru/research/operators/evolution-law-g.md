# Оператор шага эволюции g : C -> C

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `C -> C`
    - **Файлы:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean) · [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [клеточный автомат (`Q189156`)](https://www.wikidata.org/wiki/Q189156) · [MathWorld](https://mathworld.wolfram.com/CellularAutomaton.html)

## Предпосылки

- [Обратимость и двухтактовость локальной эволюции](../claims/02c-reversible-two-step-evolution.md)
- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](../claims/04a-z512-phase-ring.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](../claims/10-symplectic-verlet-a13.md)

**Оператор эволюции $g$** — детерминированное локальное отображение на пространстве конфигураций $\mathcal{C} = \bigl(\mathbb{Z}_{512}[i]^2\bigr)^{\Lambda_{\mathrm{FCC}}}$:


$$
g : \mathcal{C} \to \mathcal{C}, \qquad \Psi^{t+1} = g(\Psi^t) = g^{t+1}(\Psi^0).
$$


## Область зависимости и правило действия

1.  **Пространственная локальность:** значение $g(\Psi)$ в узле $x \in \Lambda_{\mathrm{FCC}}$ зависит только от $13$-узловой окрестности $B_1(x) = \{x\} \cup (x + O_2(3))$ ([определение $O_2(3)$](../definitions/cuboctahedron-o2-3.md "")).
2.  **Временной порядок и обратимость:** в силу [02c](../claims/02c-reversible-two-step-evolution.md "") и симплектического закона Верле [10](../claims/10-symplectic-verlet-a13.md "") оператор $g$ действует по двухтактовой схеме $(\Psi^{t-1}, \Psi^t) \mapsto (\Psi^t, \Psi^{t+1})$ и обладает точным обратным оператором $g^{-1} : \mathcal{C} \to \mathcal{C}$.
3.  **Космологический старт:** для начального состояния Вселенной $\Psi^0 = \mathrm{IV}(3) = 263$ ([08c](../claims/08c-a15-iv263-seed.md "")) траектория задаётся итерациями $\Psi^t = g^t(\mathrm{IV}(3))$.

## Следствия

- [Сохранение информации, периодичность и возврат Пуанкаре](../claims/13-bijection-and-poincare-recurrence.md)
- [Мировая линия (сорт M)](../definitions/world-line-m.md)
- [Симплектический шаг Верле и полевые операторы Лагранжа и Гамильтона (L_world, H_world)](verlet-lagrangian-hamiltonian-operators.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
