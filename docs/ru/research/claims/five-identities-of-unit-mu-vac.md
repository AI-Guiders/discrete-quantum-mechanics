# Пять внутренних представлений фундаментальной единицы mu_vac = 1

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `103/166` · **Язык:** `ru-RU`

## Предпосылки

- [Физическое происхождение уравнения Каталана и единственность d = 3](03-catalan-equation.md)
- [Вакуумный квант сдвига mu_vac = 1](04b-vacuum-quantum-mu-vac.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Постоянный разностный вронскиан на Z_4Q и формула Ньютона–Лейбница](26a-constant-wronskian-and-newton-leibniz.md)
- [Параметризация окружности Вейерштрасса и матричное обращение без деления в Q(i, sqrt(d-1))](26b-weierstrass-circle-and-division-free-fields.md)

Фундаментальная единица носителя $\mu_{\mathrm{vac}} = 1$ тождественно связывает уравнение Каталана для размерности $d = 3$, симплектический вронскиан ротатора, проективную окружность Вейерштрасса, эйлерову характеристику комплекса $\mathcal{C}_{13}$ и замок Безу порога дискретности на $\mathbb{Z}/512\mathbb{Z}$:


$$
1 = d^2 - 2^d = \frac{\mathcal{W}_3(\varphi)}{Q_\square(3)} = \frac{X_T^2 + Y_T^2}{R_T^2} = \chi(\mathcal{C}_{13}) = 25\cdot 41 - 2\cdot 512.
$$

## Доказательство (`Text`): [Вывод пяти представлений единицы носителя mu_vac = 1](../proofs/five-identities-of-unit-mu-vac-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch08.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch08.md)

Прямая подстановка даёт:


-  $3^2 - 2^3 = 9 - 8 = 1$ ([03](../claims/03-catalan-equation.md ""));
-  $\mathcal{W}_3(\varphi) / Q_\square(3) = 128 / 128 = 1$ ([26a](../claims/26a-constant-wronskian-and-newton-leibniz.md ""));
-  $(X_T^2 + Y_T^2) / R_T^2 = 1$ ([26b](../claims/26b-weierstrass-circle-and-division-free-fields.md ""));
-  $\chi(\mathcal{C}_{13}) = K_1 - K_2 + K_3 - K_4 = 13 - 36 + 32 - 8 = 1$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md ""));
-  $25 \cdot 41 - 2 \cdot 512 = 1025 - 1024 = 1$.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
