# Четыре физических барьера обращения причинного конуса внутренним вычислителем (невозможность демона Лапласа)

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `model-theory` · **Sort:** `M->T` · **Status:** `stable` · **DAG order:** `148/187` · **Language:** `ru-RU`
    - **Wikidata / References:** [Демон Лапласа (`Q44666`)](https://www.wikidata.org/wiki/Q44666)

## Prerequisites

- [Отсутствие внешнего наблюдателя (замкнутость природы по взаимодействиям)](01-no-external-observer.md)
- [Следствие: разрядность локального регистра ячейки m = 9 бит](04d-cell-register-bitwidth.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Линейная динамика ФМТ в классе P и необратимость макропроекции](fmt-linear-dynamics-and-projection-irreversibility.md)
- [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](post-completeness-and-3sat-channel-branching.md)

Никакая физическая подсистема (внутренний демон Лапласа объёма $V_{\mathrm{adv}} < V_{O_2}(3, T)$, [нет внешнего наблюдателя](01-no-external-observer.md "")) не может точно обратить или предсказать микросостояние своего причинного шара радиуса $T$ тактов ввиду четырёх независимых барьеров:


1.  **Барьер I (дефицит регистровой ёмкости Дирихле):** при двухтактовом бюджете $B_2(3) = 72$ бита на ячейку ([04d](04d-cell-register-bitwidth.md "")) и объёме причинного шара кубооктаэдра $V_{O_2}(3, T) = \frac{10 T^3 + 15 T^2 + 11 T + 3}{3}$ имеем строгое неравенство $72\,V_{\mathrm{adv}} < 72\,V_{O_2}(3, T)$ ($72 < 936$ при $T = 1$; $936 < 10\,584$ при $T = 3$).
2.  **Барьер II (квадратичная проекционная слепота макрослоя):** в каждой ячейке макронаблюдатель в сорте $\mathcal{T}$ не различает $K_P(3)\,|\mathcal{E}_{\mathrm{Heis}}(3)| = 64 \times 81 = 5184 = 72^2 = B_2(3)^2$ микросостояний мантиссы и мёртвой зоны Гейзенберга ([необратимость макропроекции](fmt-linear-dynamics-and-projection-irreversibility.md "")).
3.  **Барьер III (убегание горизонта со скоростью $c_0$ и ветвление $7^T$):** сбор данных от края шара радиуса $T$ требует $\Delta t \ge T$ тактов, за которые причинный конус расширяется до $R_{\mathrm{cone}} \ge 2T > T$, а обращение склейки остатка ветвится как $7^T$ ($7^3 = 343 > 147 = V_{O_2}(3, 3)$, [ветвление 3-SAT](post-completeness-and-3sat-channel-branching.md "")).
4.  **Барьер IV (обратное топологическое действие при записи):** надпороговая запись бита в память демона ($|\Phi_{\mathrm{probe}}| \ge 41$, переброс ветви на $512$) сама возмущает измеряемый плакетный поток на $\delta(d_1 A)_f = 512\,\delta n_f \ne 0$.

## Proof (`Machine`): [Формальная верификация четырёх барьеров необратимости демона Лапласа в Lean 4](../proofs/four-causal-cone-inversion-barriers-laplace-demon-lean4.md)

*Lean 4:* [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean) · `laplace_demon_impossibility_and_geometric_maxwell_demon_operator`

## Proof (`Text`): [Вывод кубического полинома причинного шара V_O2(3, T) и четырёх барьеров демона Лапласа](../proofs/four-causal-cone-inversion-barriers-laplace-demon-text.md)

*Source:* [`docs/ru/books/book1-monograph/ch10.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch10.md)

1.  Суммируя координационные сферы кубооктаэдра $V_{O_2}(3, T) = 1 + \sum_{k=1}^T (10k^2 + 2) = 1 + 2T + \frac{10\,T(T+1)(2T+1)}{6} = \frac{10T^3 + 15T^2 + 11T + 3}{3}$, получаем $V_{O_2}(3, 1) = 13$ ($72 \cdot 13 = 936$ бит) и $V_{O_2}(3, 3) = 147$ ($72 \cdot 147 = 10\,584$ бит). Поскольку $V_{\mathrm{adv}} < V_{O_2}(3, T)$ и $B_2(3) = 72 > 0$, по принципу Дирихле отображение микросостояний шара в память демона неинъективно.
2.  Число неразличимых состояний одной ячейки равно $64 \cdot (2 \cdot 41 - 1) = 8^2 \cdot 9^2 = 72^2 = 5184$.
3.  Сигнал вдоль рёбер $O_2(3)$ распространяется не быстрее одного ребра за такт ($c_0$), поэтому за время доставки $\Delta t \ge T$ радиус причинного конуса возрастает до $T + \Delta t \ge 2T$, а необратимая склейка $7 \to 1$ даёт $7^3 = 343 > 147$ ветвей прообраза на глубине $T = 3$ (`book1-monograph/ch10.md` и `HardwarePhotovoltaics.lean`).

## Dependents

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Directed Acyclic Graph
*[DQM]: Discrete Quantum Mechanics
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
