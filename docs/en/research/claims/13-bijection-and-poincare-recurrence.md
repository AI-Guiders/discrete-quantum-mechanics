# Сохранение информации, периодичность и возврат Пуанкаре

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Proposition`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `33/202` · **Language:** `ru-RU`
    - **Wikidata / References:** [`Q226014`](https://www.wikidata.org/wiki/Q226014)

## Prerequisites

- [Оператор шага эволюции g : C -> C](../operators/evolution-law-g.md)
- [Мировая линия (сорт M)](../definitions/world-line-m.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)

## Утверждение

Для конечного пространства конфигураций $\mathcal{C}$ и биективного оператора эволюции $g : \mathcal{C} \to \mathcal{C}$ ([оператор $g$](../operators/evolution-law-g.md)):

1.  Информация о начальном состоянии сохраняется точно: $\Psi^t$ однозначно восстанавливается из $\Psi^{t+1}$.
2.  Каждая [мировая линия](../definitions/world-line-m.md) $\Psi^t = g^t(\Psi^0)$ строго периодична с периодом $T(\Psi^0) \le |\mathcal{C}|$ (возврат Пуанкаре без тепловой смерти).
3.  У произвольной биекции на конечном $\mathcal{C}$ нет универсальных аддитивных первых интегралов вида $\sum_x f(z(x))$ без дополнительной динамической структуры.

## Proof (`Text`): [Текстовое доказательство сохранения информации и возврата Пуанкаре](../proofs/13-bijection-and-poincare-recurrence-text.md)

*Source:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Биективность и сохранение информации:** по [10](../claims/10-symplectic-verlet-a13.md) шаг локальной эволюции на конечном конфигурационном пространстве $\mathcal{C}$ задаётся явно обратимым симплектическим правилом $g^{-1}$. Следовательно, $g : \mathcal{C} \to \mathcal{C}$ инъективно и сюръективно (биекция), так что по любому состоянию $\Psi^{t+1}$ предыдущее состояние $\Psi^t = g^{-1}(\Psi^{t+1})$ восстанавливается однозначно без потери информации.

2.  **Теорема о возврате Пуанкаре (принцип Дирихле):** пусть $|\mathcal{C}| < \infty$ — число всех допустимых конфигураций конечной области решётки. Рассмотрим первые $|\mathcal{C}| + 1$ шагов орбиты $\Psi^0, g(\Psi^0), \dots, g^{|\mathcal{C}|}(\Psi^0) \in \mathcal{C}$. По принципу Дирихле среди $|\mathcal{C}| + 1$ элементов в множестве из $|\mathcal{C}|$ состояний найдутся два индекса $0 \le t_1 < t_2 \le |\mathcal{C}|$ таких, что $g^{t_1}(\Psi^0) = g^{t_2}(\Psi^0)$. Применяя обратную биекцию $g^{-t_1}$ к обеим частям, получаем:
    
    $$
    g^{t_2 - t_1}(\Psi^0) = \Psi^0, \qquad 1 \le t_2 - t_1 \le |\mathcal{C}|.
    $$
    
    Таким образом, каждая орбита строго периодична с конечным периодом возврата $\le |\mathcal{C}|$, и необратимый распад («тепловая смерть») невозможен.

3.  **Неэквивалентность биективности и суммарных интегралов (контрпример):** биекция конечного множества не обязана сохранять произвольный квадратичный функционал вида $\sum_x |z_x|^2$. Например, на кольце $\mathbb{Z}_{512}[i]$ отображение сдвига $z_x \mapsto z_x + 1$ во всех узлах имеет явный обратный $w_x \mapsto w_x - 1$ (биекция), но переводит конфигурацию $z \equiv 0$ с $\sum_x |z_x|^2 = 0$ в конфигурацию с $\sum_x |1|^2 = |\Lambda| > 0$.

## Dependents

- [Спектральная необратимость B_N и пятичастная классификация обратного оператора](14b-measurement-bn-inverse-decomposition.md)
- [Второе и третье начала термодинамики при обратимой микродинамике](21e-second-and-third-laws-of-thermodynamics.md)
- [Двухэпоховое прохождение затравки IV(3) = 263 через полупериодное горлышко Паули t = 256 (CE-C-04)](iv263-two-epoch-pauli-bottleneck.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Directed Acyclic Graph
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
