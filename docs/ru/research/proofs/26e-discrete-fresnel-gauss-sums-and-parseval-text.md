# Доказательство квадратичной суммы Гаусса и интегралов Френеля

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Квадратичные суммы Гаусса на Z_4Q, равенство Парсеваля и интегралы Френеля](../claims/26e-discrete-fresnel-gauss-sums-and-parseval.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Раскрытие квадрата нечётного кратного даёт тождество:


$$
\bigl(b(2k + 1)\bigr)^2 - b^2 = 4b^2\,k(k + 1) = \Phi_{\mathrm{half}}(b)\,k(k + 1).
$$


Поскольку произведение $k(k+1)$ всегда чётно, разность делится на $8b^2 = N_{\mathrm{ring}}(b)$, так что все $4b$ элементов нечётной оболочки попадают в биссектрису $K_P(b) = b^2$, где $\mathcal{C}_Q(b^2) = \mathcal{S}_Q(b^2) = b^2$. Отсюда $\mathcal{C}_{\mathrm{Fresnel}}(b) = \mathcal{S}_{\mathrm{Fresnel}}(b) = 4b^3$, что после возведения в квадрат даёт $2 \cdot 16 b^6 = 32 b^6 = N_{\mathrm{ring}}(b) Q(b)^2$ и непрерывный предел $\pi / 8$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
