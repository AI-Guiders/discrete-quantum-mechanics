# 08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [05. Шаг эволюции строго по ближайшему двухосевому ребру](../claims/05-nearest-edge-step.md)
- [06. Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../claims/06-cuboctahedron-o2-3.md)

## Утверждение

В дискретной модели $O_2(3) \times \mathbb{Z}_{512}$ сигнал за один такт эволюции распространяется не дальше одного ребра координационной оболочки $O_2(3)$ ($A_1$).

## Доказательство (`TextProof`)

1. По [05](05-nearest-edge-step.md) и [06](06-cuboctahedron-o2-3.md) допустимый переход за один такт соединяет ячейку только с её $12$ ближайшими двухосевыми соседями $\mathbf{e} \in O_2(3)$.
2. Мгновенного дальнодействия нет: любая ячейка на расстоянии графа $> 1$ даёт нулевой вклад в состояние центра на следующем такте, что задаёт конечный дискретный световой конус.

## Следствия (где используется)

- [08b. Теорема A2: локальность и центральная симметрия O_2(3)](../claims/08b-a2-locality.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](../claims/07-cuboctahedron-laplacian-isotropy.md) | [08b. Теорема A2: локальность и центральная симметрия O_2(3)](../claims/08b-a2-locality.md) →
