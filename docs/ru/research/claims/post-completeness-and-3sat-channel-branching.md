# Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `151/201` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

На булевых полюсах $\{0, \Phi_{\mathrm{Pauli}}\} = \{0, 256\} \subset \mathbb{Z}/512\mathbb{Z}$:

1.  Канал $1$ (сложение фаз до проекции $C$) реализует линейный класс Поста ($\mathrm{NOT}, \mathrm{XOR}$), а Канал $2$ (сложение проекций $C$ с усечённым делением на $512$) реализует нелинейные вентили $\mathrm{OR}, \mathrm{AND}$, образуя функционально полный булев базис Поста;
2.  выполнимость формулы 3-SAT из $M$ дизъюнктов эквивалентна равенству нулю суммы дефектных частных Канала $2$, причём каждый дизъюнкт склеивает $7$ выполняющих октантов в нулевой выход, порождая ветвление прообразов $7^T$ и нижнюю оценку $2^{W - 3}$ для древовидной резолюции ширины $W \ge 3$.

## Доказательство (`Machine`): [Формальная верификация полноты Поста и редукции 3-SAT в Lean 4](../proofs/post-completeness-and-3sat-channel-branching-lean4.md)

*Lean 4:* [`lean/Constructive/LogicCohomology.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/LogicCohomology.lean) · `thm4_boolean_post_completeness_3sat_reduction_and_channel_orthogonality`

## Доказательство (`Text`): [Вывод полноты Поста, редукции 3-SAT и ветвления 7^T на Z/512Z](../proofs/post-completeness-and-3sat-channel-branching-text.md)

*Lean 4:* [`lean/Constructive/LogicCohomology.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/LogicCohomology.lean)

1.  На полюсах $\{0, 256\}$ имеем $C(0) = +128$ (истина) и $C(256) = -128$ (ложь). Сложение фаз реализует $\mathrm{NOT}$ ($\varphi \mapsto \varphi + 256$) и линейную чётность $\mathrm{XOR}$ (аффинный класс Поста).
2.  Для тройки литералов $(\psi_1, \psi_2, \psi_3) \in \{0, 256\}^3$ частное $\bigl\lfloor (128 - \sum C(\psi_i)) / 512 \bigr\rfloor$ равно $1$ только при $(256, 256, 256)$ и $0$ на остальных $7$ выполняющих октантах, что задаёт нелинейный вентиль $\mathrm{OR}$ (выводящий из линейного и самодвойственного классов, а вместе с $\mathrm{NOT}$ — из монотонного, сохраняющих $0$ и сохраняющих $1$).
3.  Поскольку $7$ выполняющих октантов склеиваются в $0$, обратный прообраз глубины $T$ ветвится как $7^T$.

## Следствия

- [Точная степень, мировая линия и старший коэффициент Жегалкина переноса Канала 2](channel2-carry-degree-and-zhegalkin-worldline.md)
- [Линейная динамика ФМТ в классе P и необратимость макропроекции](fmt-linear-dynamics-and-projection-irreversibility.md)
- [Четыре физических барьера обращения причинного конуса внутренним вычислителем (невозможность демона Лапласа)](four-causal-cone-inversion-barriers-laplace-demon.md)
- [Теоремы Гёделя и Тарского внутри ФМТ и необходимость внешнего арбитража](godel-tarski-limit-and-external-arbiter.md)
- [Барьер алгебризации (Aaronson–Wigderson)](../definitions/algebrization-barrier.md)
- [Барьер естественных доказательств (Razborov–Rudich)](../definitions/natural-proofs-barrier.md)
- [Физическая машина Тьюринга ФМТ (сорт M)](../definitions/turing-machine-m.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ФМТ]: Физическая машина Тьюринга
