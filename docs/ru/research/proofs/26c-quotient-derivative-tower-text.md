# Доказательство формулы высших разностных производных частного

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Высшие разностные производные частного без полюсов](../claims/26c-quotient-derivative-tower.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Из определения $G_n(x) = \prod_{j=0}^n g(x+j)$ следует сдвиговое соотношение:


$$
G_n(x + 1)\,g(x) = g(x + n + 1)\,G_n(x) = G_{n+1}(x).
$$


Подстановка этого равенства в $(N_n(x+1)G_n(x) - N_n(x)G_n(x+1))g(x)$ выносит общий множитель $G_n(x)$ и даёт $N_{n+1}(x) G_n(x)$. Поскольку знаменатель Вейерштрасса строго положителен во всех точках кольца $\mathbb{Z}_{4Q}$, произведение $G_n(\varphi) > 0$ при любом $n \ge 0$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
