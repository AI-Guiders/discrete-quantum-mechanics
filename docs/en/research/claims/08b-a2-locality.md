# Теорема A2: локальность и центральная симметрия O_2(3)

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `15/136` · **Language:** `ru-RU`

## Prerequisites

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Теорема A1: каузальность одношаговой эволюции на O_2(3)](08a-a1-causality.md)

## Утверждение

Оператор шага эволюции полностью локален на $13$-узловом ядре $B_1(3) = \{0\} \cup O_2(3)$ и инвариантен относительно центральной инверсии $-O_2(3) = O_2(3)$ ($A_2$).

## Proof (`Machine`): [Машинное доказательство центральной симметрии O_2(3) в Lean 4 (Spec.lean)](../proofs/08b-a2-locality-lean4.md)

*Lean 4:* [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean) · `fcc_cuboctahedron_centrosymmetric_and_planar_incidence`

## Proof (`Text`): [Текстовое доказательство локальности и центральной симметрии A2](../proofs/08b-a2-locality-text.md)

*Source:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

По теореме каузальности [08a](../claims/08a-a1-causality.md "") за один такт состояние ячейки $x$ на шаге $t + 1$ зависит исключительно от состояния самой ячейки $x$ и её $12$ ближайших соседей на оболочке $O_2(3)$, то есть от $13$-узлового ядра $B_1(3) = \{0\} \cup O_2(3)$ ($N_\varphi(3) = 1 + 12 = 13$).


Каждая вершина $e \in O_2(3)$ имеет две ненулевые координаты $\pm 1$ и один нуль, поэтому противоположный вектор $-e$ также принадлежит $O_2(3)$:


$$
-O_2(3) = O_2(3).
$$


Напротив, у антикубооктаэдра гексагональной плотной упаковки (ГПУ) нижнее треугольное основание повёрнуто на $60^\circ$, и инверсия $e \mapsto -e$ выводит из оболочки. Требование центральной симметрии однозначно отсекает ГПУ-упаковку и фиксирует ГЦК-звезду $O_2(3)$ с попарно противоположно ориентированными рёбрами $(+e, -e)$.

## Dependents

- [Теорема A15: единственность начального 9-битного вектора IV(3) = 263](08c-a15-iv263-seed.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Закон сохранения импульса](21b-conservation-of-momentum.md)
- [2026-12-19: Развилка ГЦК (кубооктаэдр) против ГПУ (антикубооктаэдр)](../diary/2026-12-19-03-fcc-vs-hcp-anticuboctahedron.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
