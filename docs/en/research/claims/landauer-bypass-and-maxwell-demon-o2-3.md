# Преодоление предела Ландауэра и 12-лучевой демон Максвелла без памяти

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `120/187` · **Language:** `ru-RU`

## Prerequisites

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

На носителе $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$:


1.  биективная эволюция Верле внутри подпорогового коридора $|\Phi| < \Delta\varphi_{\mathrm{disc}} = 41$ не порождает диссипативных энергетических квантов ($\hat{n}_E = 0$, преодоление теплового предела Ландауэра в обратимом вычислении без стирания);
2.  двенадцатилучевая воронка кубооктаэдра $O_2(3)$ без записи в память расщепляет даже максимальный шестиквантовый удар $\Phi_{\mathrm{Pauli}} = 256$ на подпороговый шаг по каждому лучу:


$$
\Delta\varphi_{\mathrm{seam}} = \left\lfloor \frac{256}{12} \right\rfloor = 21 < 41, \qquad
J_{\mathrm{ballistic}} = 12 \cdot 21 = 252,
$$


обращая диссипативное излучение фононов в нуль при ненулевом баллистическом токе.

## Proof (`Text`): [Вывод преодоления предела Ландауэра и 12-лучевого демона Максвелла](../proofs/landauer-bypass-and-maxwell-demon-o2-3-text.md)

*Source:* [`docs/ru/books/book1-monograph/ch08.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch08.md)

1.  При эволюции в обратимой двухшаговой схеме Верле ([10](../claims/10-symplectic-verlet-a13.md "")) без необратимого стирания и при амплитуде импульса $|\Phi| < 41$ ([11c](../claims/11c-a8-heisenberg-deadband-41.md "")) квантовое число энергии равно $\hat{n}_E(\Phi) = 0$.
2.  Деление максимального сдвига $\Phi_{\mathrm{Pauli}} = 256$ по $12$ лучам кубооктаэдра $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md "")) с округлением вниз даёт $\lfloor 256 / 12 \rfloor = 21 < 41$, поэтому диссипативный затвор не срабатывает, а суммарный баллистический ток равен $12 \cdot 21 = 252$.

## Dependents

- [Сбалансированный троичный 4-тритный кодек в коридоре Гейзенберга [-40, +40], бабочка Грея и запорный экран 833](balanced-ternary-4trit-subthreshold-codec-and-shield-833.md)
- [Классическая термодинамика и статистическая физика](../theories/classical-thermodynamics.md)

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
