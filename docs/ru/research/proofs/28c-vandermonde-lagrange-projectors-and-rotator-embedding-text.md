# Доказательство интерполяционных проекторов Лагранжа и вложения в ротатор

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Интерполяционные проекторы Лагранжа и вложение в ротатор Z_4Q](../claims/28c-vandermonde-lagrange-projectors-and-rotator-embedding.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch04.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch04.tex)

Подстановка определений $S_k = \widetilde{A}X^k + \widetilde{B}Y^k - \widetilde{C}Z^k$ в правые части проекторов Лагранжа обнуляет коэффициенты при двух других валах и выносит соответствующие разности корней, оставляя $A(X-Y)(X-Z)$, $B(Y-X)(Y-Z)$ и $C(Z-X)(Z-Y)$. Для вложения в ротатор использование $\mathcal{C}_{\mathrm{rot}} + \mathcal{S}_{\mathrm{rot}} = Q$ в первом квадранте и $\mathcal{C} = \mathcal{A} + \mathcal{B}$ даёт $Q\mathcal{A} - \mathcal{C}\mathcal{C}_{\mathrm{rot}} = \mathcal{A}\mathcal{S}_{\mathrm{rot}} - \mathcal{B}\mathcal{C}_{\mathrm{rot}} = -I_{\mathrm{rot}}$ и симметрично $Q\mathcal{B} = \mathcal{C}\mathcal{S}_{\mathrm{rot}} + I_{\mathrm{rot}}$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
