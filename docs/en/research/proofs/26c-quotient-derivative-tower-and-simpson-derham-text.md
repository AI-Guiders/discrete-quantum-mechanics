# Доказательство башни производных частного, кубатуры Симпсона и комплекса де Рама

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [26c. Башня производных частного C^infty, кубатура Симпсона на O_2(d) и комплекс де Рама](../claims/26c-quotient-derivative-tower-and-simpson-derham.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`books/book5-mathematics/ru/ch02.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/books/book5-mathematics/ru/ch02.tex)

Из определения произведения $G_n(x) = \prod_{j=0}^n g(x+j)$ немедленно следует сдвиговое соотношение:

$$
G_n(x + 1)\,g(x) = g(x + n + 1)\,G_n(x) = G_{n+1}(x),
$$

откуда вынесение общего множителя в $(N_n(x+1)G_n(x) - N_n(x)G_n(x+1))g(x)$ доказывает рекуррентный шаг для $N_{n+1}(x)$. Поскольку знаменатель Вейерштрасса строго положителен ($2R_T \ge Q^2 \ge 1$), $G_n(x) \ne 0$ для всех $n \ge 0$. Тождество весов Симпсона $2(d-1)(1,4,1)$ и обращение $(I_n + N_{\mathrm{nil}})(I_n - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2) = I_n + N_{\mathrm{nil}}^3 = I_n$ проверяются прямым раскрытием скобок.

