# Приведение alpha_fs^-1 к виду в Z[sqrt(2)] и проверка 137

!!! info "OKF / OSN Passport"
    - **Type:** `Solution` (`Solution`) · **Domain:** `electrodynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Solves:** [Задача: приведение alpha_fs^-1 к Q(sqrt(2)) и оценка целой части](../problems/alpha-fs-q-sqrt2-reduction.md)
    - **Solution kind:** `Text`

Вычислим промежуточные произведения:


$$
d_{\mathrm{soft}}\hat M = 7 \cdot 97 = 679, \qquad d_{\mathrm{soft}}\hat M^2 = 679 \cdot 97 = 65\,863, \qquad 65\,863^2 = 4\,337\,934\,769.
$$


Учитывая $\kappa = \sqrt{2}/2$ и $\kappa^3 = \sqrt{2}/4$, умножим числитель и знаменатель на $4$:


$$
4\bigl(65\,863^2 - 8 - \tfrac{679}{4}\sqrt{2}\bigr) = 17\,351\,739\,044 - 679\sqrt{2},
$$


$$
4\cdot 65\,863 \cdot \frac{1}{\sqrt{2}}\left(679 + \frac{1}{\sqrt{2}}\right) = 2\cdot 65\,863\,(1 + 679\sqrt{2}) = 131\,726 + 89\,441\,954\sqrt{2}.
$$


Таким образом:


$$
\alpha_{\mathrm{fs}}^{-1} = \frac{17\,351\,739\,044 - 679\sqrt{2}}{131\,726 + 89\,441\,954\sqrt{2}} \in \mathbb{Q}(\sqrt{2}).
$$


Используя рациональные границы $1{,}4142135 < \sqrt{2} < 1{,}4142136$, получаем:


$$
137 \cdot (131\,726 + 89\,441\,954\sqrt{2}) < 17\,351\,739\,044 - 679\sqrt{2} < 138 \cdot (131\,726 + 89\,441\,954\sqrt{2}),
$$


откуда $\alpha_{\mathrm{fs}}^{-1} = 137{,}03599918685\ldots$ и $\lfloor \alpha_{\mathrm{fs}}^{-1} \rfloor = 137$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
