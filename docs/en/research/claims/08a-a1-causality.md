# 08a. Теорема A1: каузальность одношаговой эволюции на O_2(3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Lean 4:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Источник в монографии:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки (сгенерировано из `depends_on`)

- [02c. Обратимость и двухтактовость локальной эволюции](02c-reversible-two-step-evolution.md)
- [05. Шаг эволюции строго по ближайшему двухосевому ребру](05-nearest-edge-step.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Световой конус (сорт M)](../definitions/light-cone-m.md)

## Утверждение

В дискретной модели $O_2(3) \times \mathbb{Z}_{512}$ сигнал за один такт эволюции распространяется не дальше одного ребра координационной оболочки $O_2(3)$ ($A_1$).

## Доказательство (`TextProof`): [Текстовое доказательство каузальности A1 на O_2(3)](../proofs/08a-a1-causality-text.md)

*Источник:* [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. По [02c](../claims/02c-reversible-two-step-evolution.md) у системы нет внешней памяти или глобального буфера, способного передавать состояние между удалёнными узлами в обход решётки.
2. По [05](../claims/05-nearest-edge-step.md) и [определению $O_2(3)$](../definitions/cuboctahedron-o2-3.md) любой элементарный перенос за один такт $\Delta t = 1$ соединяет узел $x$ только с $12$ ближайшими двухосевыми соседями $\mathbf{e} \in O_2(3)$. Следовательно, локальный оператор эволюции в узле $x$ является функцией исключительно $13$-узлового ядра $B_1(x) = \{x\} \cup (x + O_2(3))$:

    $$
    s_{t+1}(x) = g_{\mathrm{loc}}\bigl(s_t|_{B_1(x)}\bigr).
    $$

3. Если $y$ лежит вне единичного шара в метрике ГЦК-решётки $d_{\mathrm{FCC}}(x, y) = \max\bigl(\|x - y\|_\infty,\; \tfrac{1}{2}\|x - y\|_1\bigr) > 1$, то $y \notin B_1(x)$, поэтому значение $s_t(y)$ не входит в область аргументов $g_{\mathrm{loc}}$ и любое его изменение даёт тождественно нулевой вклад в $s_{t+1}(x)$.
4. По индукции по числу тактов $t \ge 0$ возмущение из $y$ может достичь $x$ лишь за $t \ge d_{\mathrm{FCC}}(x, y)$ шагов. Это исключает мгновенное дальнодействие и задаёт конечный [световой конус](../definitions/light-cone-m.md) $d_{\mathrm{FCC}}(x, y) \le t$ с предельной скоростью фронта $c_0 = 1\text{ ребро/такт}$.

## Следствия (где используется)

- [08b. Теорема A2: локальность и центральная симметрия O_2(3)](08b-a2-locality.md)
- [16. Механизм массы покоя: внутренний зигзаг Arg-натяжения без фундаментального поля Хиггса](16-zigzag-mass-mechanism.md)
- [16b. Три слоя плотности и минимальный радиус одевания ореола R_dress = dx](16b-floor1-dressing-radius-and-cloud.md)
- [18c. Отношение скоростей c_0 / c = sqrt(2) и запрет кинематического доступа к c_0 из T](18c-two-speeds-c0-and-c.md)
- [19a. Гидродинамический предел Навье–Стокса и снятие вихревой сингулярности](19a-navier-stokes-and-vortex-regularization.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

---

← [07. Изотропия второго момента и сцепление четвёртого момента на O_2(3)](07-cuboctahedron-laplacian-isotropy.md) | [08b. Теорема A2: локальность и центральная симметрия O_2(3)](08b-a2-locality.md) →
