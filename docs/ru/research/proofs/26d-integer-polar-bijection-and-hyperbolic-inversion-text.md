# Доказательство целочисленной биекции и обращения гиперболических функций

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Целочисленная биекция полярных координат и обращение гиперболических функций](../claims/26d-integer-polar-bijection-and-hyperbolic-inversion.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

В первом квадранте $X = M(Q - \varphi)$ и $Y = M\varphi$, откуда $QY / (|X| + |Y|) = QM\varphi / (MQ) = \varphi$. Для гиперболической тройки раскрытие квадратов даёт $(\mathcal{C}_Q^2 + \mathcal{S}_Q^2)^2 - (2\mathcal{C}_Q\mathcal{S}_Q)^2 = (\mathcal{C}_Q^2 - \mathcal{S}_Q^2)^2 = D_{\mathrm{hyp}}^2$, а числитель обратного оператора факторизуется:


$$
\mathcal{Ch}_Q(\varphi) + \mathcal{Sh}_Q(\varphi) - D_{\mathrm{hyp}}(\varphi) \equiv 2\,\mathcal{S}_Q(\varphi)\,\bigl(\mathcal{C}_Q(\varphi) + \mathcal{S}_Q(\varphi)\bigr) = 2\varphi Q,
$$


что после деления на $2Q$ даёт точное значение фазового угла $\varphi$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
