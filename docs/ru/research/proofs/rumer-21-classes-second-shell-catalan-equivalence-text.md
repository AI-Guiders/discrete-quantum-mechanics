# Вывод разбиения 8 + 13 = 21 и операторных тождеств второй сферы S_2(3) = 42

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Операторное замыкание 21 смыслового класса кода Румера на второй сфере S_2(3) = 42](../claims/rumer-21-classes-second-shell-catalan-equivalence.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  По теореме Каталана–Михэйлеску ([03](../claims/03-catalan-equation.md), `catalan_lock_iff_d3` в `Spec.lean`) уравнение $1 + 2^d = d^2$ на $\mathbb{N}$ имеет единственное решение $d = 3$.
2.  Подстановка $d = 3$ даёт $d_{\mathrm{in}}(\square)^3 = 4^3 = 64 = 2^{9-3} = K_P(3)$, $|\triangle(3)| = 2^3 = 8$, $|O_2(3)| = 2 \cdot 3 \cdot 2 = 12$, $N_\varphi(3) = 1 + 12 = 13$, $(c_0/c)^2 = d - 1 = 2$, $S_2(3) = 10 \cdot 2^2 + 2 = 42$ и $N_{\mathrm{HB}}(3) = 64 - 1 = 63$.
3.  В таблице канонического кода NCBI-1 $8$ стеблей Октета I не расщеплены по 3-й позиции ($8$ семейных классов), а $8$ стеблей Октета II расщеплены по 3-й позиции на $12$ аминокислотных классов и $1$ класс `Stop` (`UAA, UAG, UGA`), откуда $8 + 13 = 21$, $2 \cdot 21 = 42 = S_2(3)$ и $2 \cdot 63 = 126 = 3 \cdot 42$ (`Теорема 7.2(3)` Книги 1, `Теорема 4.3(ii)` Тома 6 и `OntogenyMutagenesis.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
