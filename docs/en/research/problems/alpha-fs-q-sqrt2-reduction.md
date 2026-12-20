# Задача: приведение alpha_fs^-1 к Q(sqrt(2)) и оценка целой части

!!! info "OKF / OSN Passport"
    - **Type:** `Problem` (`Problem`) · **Domain:** `electrodynamics` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`

## Prerequisites

- [Теорема M_hat = 97: полное число каналов кулоновской силы](../claims/15a-coulomb-force-channels-m97.md)

При заданных параметрах $\hat M = 97$, $d_{\mathrm{soft}} = 7$ и $\kappa = 1/\sqrt{2}$ упростить выражение


$$
\alpha_{\mathrm{fs}}^{-1} = \frac{d_{\mathrm{soft}}^2 \hat M^4 - d_{\mathrm{soft}} \hat M \kappa^3 - (d_{\mathrm{soft}} + 1)}{d_{\mathrm{soft}} \hat M^2 \kappa (d_{\mathrm{soft}} \hat M + \kappa)}
$$


к отношению целых линейных форм в $\mathbb{Z}[\sqrt{2}]$ и доказать, что $\lfloor \alpha_{\mathrm{fs}}^{-1} \rfloor = 137$.

## Solution (`Text`): [Приведение alpha_fs^-1 к виду в Z[sqrt(2)] и проверка 137](../solutions/alpha-fs-q-sqrt2-reduction-text.md)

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
