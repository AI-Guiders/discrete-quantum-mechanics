# Текстовое доказательство дискретной унитарности A3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Теорема A3: дискретная унитарность (сохранение квадратичной нормы)](../claims/09b-a3-unitarity.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

По замку Каталана $1 + 2^3 = 3^2 = 9$ ([03](../claims/03-catalan-equation.md "")) и разрядности кольца $\mathbb{Z}_{512}$ ([04a](../claims/04a-z512-phase-ring.md "")) динамический канал ячейки за один такт передаёт одно групповое фазовое слово $\Phi \in \mathbb{Z}_{512}$.


В полярном представлении при вакуумном поле $\mu_c \ge 1$ ([09a](../claims/09a-a5-vacuum-floor.md "")) действие фазового поворота $\Phi$ сдвигает только фазовые регистры $\varphi_c' \equiv \varphi_c + \Phi \pmod{512}$, оставляя обе амплитуды инвариантными ($\mu_0' = \mu_0$, $\mu_1' = \mu_1$). Следовательно, квадратичная норма состояния сохраняется точно:


$$
\mu_0'^2 + \mu_1'^2 = \mu_0^2 + \mu_1^2.
$$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
