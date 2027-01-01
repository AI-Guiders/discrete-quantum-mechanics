# Структурный фактор O_2(3) и устойчивый закон дисперсии в зоне Бриллюэна

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `87/202` · **Язык:** `ru-RU`

## Предпосылки

- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)
- [Теорема A13: единственность двухшагового симплектического закона Верле](10-symplectic-verlet-a13.md)

Для двенадцати связей кубооктаэдра $O_2(3)$ структурный фактор в первой зоне Бриллюэна:

$$
S_{O_2}(\mathbf{q}) := \frac{1}{|O_2(3)|}\sum_{\mathbf{e}\in O_2(3)} e^{i\mathbf{q}\cdot\mathbf{e}} = \frac{1}{3}\bigl(\cos q_x\cos q_y + \cos q_y\cos q_z + \cos q_z\cos q_x\bigr)
$$

удовлетворяет $-\frac{1}{3} \le S_{O_2}(\mathbf{q}) \le 1$, а точный закон дисперсии двухшагового шага Верле:

$$
\sin^2\!\left(\frac{\omega(\mathbf{q})\,dt}{2}\right) = \frac{d}{2(d-1)}\bigl(1 - S_{O_2}(\mathbf{q})\bigr) = \frac{3}{4}\bigl(1 - S_{O_2}(\mathbf{q})\bigr) \in [0, 1]
$$

переходит при $|\mathbf{q}| \ll 1$ в изотропный световой конус $\omega(\mathbf{q}) = \kappa\,c_0\,|\mathbf{k}| = c\,|\mathbf{k}|$ и исключает экспоненциально растущие гиперболические моды во всей зоне Бриллюэна.

## Доказательство (`Text`): [Вывод структурного фактора O_2(3) и устойчивой дисперсии в зоне Бриллюэна](../proofs/brillouin-dispersion-o2-3-stability-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch03.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch03.md)

1.  Суммирование $e^{i\mathbf{q}\cdot\mathbf{e}}$ по $12$ векторам $O_2(3)$ ([определение](../definitions/cuboctahedron-o2-3.md)) даёт $4(\cos q_x\cos q_y + \cos q_y\cos q_z + \cos q_z\cos q_x)/12 = S_{O_2}(\mathbf{q})$.
2.  Из неотрицательности $(\cos q_x + \cos q_y + \cos q_z)^2 \ge 0$ следует $2(\cos q_x\cos q_y + \cos q_y\cos q_z + \cos q_z\cos q_x) \ge -(\cos^2 q_x + \cos^2 q_y + \cos^2 q_z) \ge -3$, откуда $S_{O_2}(\mathbf{q}) \ge -1/3$ и $\frac{3}{4}(1 - S_{O_2}(\mathbf{q})) \in [0, 1]$ во всей зоне Бриллюэна.
3.  При $|\mathbf{q}| \ll 1$ разложение даёт $S_{O_2}(\mathbf{q}) = 1 - \frac{1}{6}|\mathbf{q}|^2 + O(|\mathbf{q}|^4)$, откуда $\omega(\mathbf{q})\,dt \simeq |\mathbf{q}|/\sqrt{2} = \kappa\,|\mathbf{q}| \implies \omega = c\,|\mathbf{k}|$.

## Следствия

- [Распределение Бозе–Эйнштейна, закон Стефана–Больцмана и снятие УФ-катастрофы](bose-einstein-and-stefan-boltzmann-no-uv.md)
- [Дискретное уравнение Клейна–Гордона–Фока на O_2(3): обратимость, энергия Верле, предел c_0 и коротковолновой потолок](discrete-klein-gordon.md)
- [Релятивистский предел вырождения, масштаб Чандрасекара и остановка коллапса на потолке A7](relativistic-degeneracy-and-chandrasekhar-limit.md)
- [Специальная теория относительности (СТО)](../theories/special-relativity.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
