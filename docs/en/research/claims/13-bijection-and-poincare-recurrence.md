# 13. Сохранение информации, периодичность и возврат Пуанкаре

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/WorldTrajectory.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/WorldTrajectory.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)
    - **Wikidata / Справочники:** [теорема Пуанкаре о возвращении (`Q226014`)](https://www.wikidata.org/wiki/Q226014)

## Предпосылки (сгенерировано из `depends_on`)

- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)
- [Мировая линия (сорт M)](../definitions/world-line-m.md)
- [10. Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)

## Утверждение

Для конечного пространства конфигураций $\mathcal{C}$ и биективного оператора эволюции $g : \mathcal{C} \to \mathcal{C}$ ([оператор $g$](../operators/evolution-law-g.md)):

1. Информация о начальном состоянии сохраняется точно: $\Psi^t$ однозначно восстанавливается из $\Psi^{t+1}$.
2. Каждая [мировая линия](../definitions/world-line-m.md) $\Psi^t = g^t(\Psi^0)$ строго периодична с периодом $T(\Psi^0) \le |\mathcal{C}|$ (возврат Пуанкаре без тепловой смерти).
3. У произвольной биекции на конечном $\mathcal{C}$ нет универсальных аддитивных первых интегралов вида $\sum_x f(z(x))$ без дополнительной динамической структуры.

## Доказательство (`TextProof`)

1. Существование обратного оператора $g^{-1}$ ([10](10-symplectic-verlet-a13.md)) означает, что $g$ — биекция на $\mathcal{C}$, поэтому $\Psi^t = g^{-1}(\Psi^{t+1})$ определено однозначно.
2. Поскольку множество $\mathcal{C}$ конечно, орбита $\{g^t(\Psi^0)\}_{t \ge 0} \subseteq \mathcal{C}$ не может состоять более чем из $|\mathcal{C}|$ различных элементов. По принципу Дирихле найдутся $0 \le t_1 < t_2 \le |\mathcal{C}|$ с $g^{t_1}(\Psi^0) = g^{t_2}(\Psi^0)$; применяя $g^{-t_1}$, получаем $\Psi^0 = g^{t_2 - t_1}(\Psi^0)$, то есть строгий период $\le |\mathcal{C}|$ и отсутствие необратимого распада (тепловой смерти).
3. Контрпример для суммарных интегралов: сдвиг на ненулевую константу или умножение на неединичный элемент в $\mathbb{Z}_{512}[i]$ биективны, но меняют $\sum |z|^2$.

## Следствия (где используется)

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [12g. Тождественное сохранение вихревого заряда без внешних источников](12g-discrete-charge-conservation.md) | [14. Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md) →
