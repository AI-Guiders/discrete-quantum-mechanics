# Вывод полноты Поста, редукции 3-SAT и ветвления 7^T на Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Функциональная полнота Поста на Z/512Z, редукция 3-SAT и ветвление 7^T](../claims/post-completeness-and-3sat-channel-branching.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/Constructive/LogicCohomology.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/Constructive/LogicCohomology.lean)

1.  На полюсах $\{0, 256\}$ имеем $C(0) = +128$ (истина) и $C(256) = -128$ (ложь). Сложение фаз реализует $\mathrm{NOT}$ ($\varphi \mapsto \varphi + 256$) и линейную чётность $\mathrm{XOR}$ (аффинный класс Поста).
2.  Для тройки литералов $(\psi_1, \psi_2, \psi_3) \in \{0, 256\}^3$ частное $\bigl\lfloor (128 - \sum C(\psi_i)) / 512 \bigr\rfloor$ равно $1$ только при $(256, 256, 256)$ и $0$ на остальных $7$ выполняющих октантах, что задаёт нелинейный вентиль $\mathrm{OR}$ (выводящий из линейного и самодвойственного классов, а вместе с $\mathrm{NOT}$ — из монотонного, сохраняющих $0$ и сохраняющих $1$).
3.  Поскольку $7$ выполняющих октантов склеиваются в $0$, обратный прообраз глубины $T$ ветвится как $7^T$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
