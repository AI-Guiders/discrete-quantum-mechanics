# Вывод клеточных комплексов пузырька, трубки и шестислойной кортикальной колонки (42, 147, 41)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `biology` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Топологические фазы морфогенеза, шестислойная кортикальная колонка (42, 147, 41) и обратный компилятор фенотипа](../claims/morphogenesis-topologies-and-cortical-column-41.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  После кавитации центрального узла $13$-клеточной морулы остаётся оболочка $O_2(3)$ с $V = 12$, $E = 24$, $F_{2\mathrm{D}} = 8 + 6 = 14$, откуда $\chi_{2\mathrm{D}} = 12 - 24 + 14 = 2$.
2.  Для трубки из $R$ гексагональных колец имеем $V = 6R$, $E = 6R + 10(R - 1) = 16R - 10$ и $F_{2\mathrm{D}} = 10(R - 1)$, откуда $\chi_{2\mathrm{D}} = 6R - (16R - 10) + 10R - 10 \equiv 0$.
3.  В $6$-слойной колонке из $7$-узловых гексагональных мини-колонок $V = 6 \cdot 7 = 42 = S_2(3)$; каждый из $6$ слоёв несёт $12$ внутрислойных связей ($72$), а каждый из $5$ межслойных переходов — $d \cdot d_{\mathrm{out}}(E) = 3 \cdot 5 = 15$ связей ($75$), итого $E = 72 + 75 = 147 = B_3(3)$ ([нуклеосома](../claims/chromatin-nucleosome-ball-147.md "")). Число $2\mathrm{D}$-граней равно $6 \cdot 6 + 22 \cdot 5 = 36 + 110 = 146$, откуда $\chi_{2\mathrm{D}} = 42 - 147 + 146 = 41 = 147 - 42 - 64$ ([порог Гейзенберга](../claims/11c-a8-heisenberg-deadband-41.md "")).
4.  Формулы $\sigma_{\mathrm{axis}} = 1 - \delta(\chi_{\mathrm{target}}, 2)$ и $\sigma_{\mathrm{Ig}} = \delta(\chi_{\mathrm{target}}, 41)$ взаимно однозначно отображают $\{2, 0, 41\}$ на $\{(0,0), (1,0), (1,1)\}$ (`Теорема 7.4(1)` и `OntogenyMutagenesis.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
