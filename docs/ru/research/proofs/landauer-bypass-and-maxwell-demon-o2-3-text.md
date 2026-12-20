# Вывод преодоления предела Ландауэра и 12-лучевого демона Максвелла

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Преодоление предела Ландауэра и 12-лучевой демон Максвелла без памяти](../claims/landauer-bypass-and-maxwell-demon-o2-3.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch08.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch08.md)

1.  При эволюции в обратимой двухшаговой схеме Верле ([10](../claims/10-symplectic-verlet-a13.md "")) без необратимого стирания и при амплитуде импульса $|\Phi| < 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) квантовое число энергии равно $\hat{n}_E(\Phi) = 0$.
2.  Деление максимального сдвига $\Phi_{\mathrm{Pauli}} = 256$ по $12$ лучам кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")) с округлением вниз даёт $\lfloor 256 / 12 \rfloor = 21 < 41$, поэтому диссипативный затвор не срабатывает, а суммарный баллистический ток равен $12 \cdot 21 = 252$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
