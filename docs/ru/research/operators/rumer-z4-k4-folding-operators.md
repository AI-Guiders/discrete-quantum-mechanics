# Биомолекулярные операторы инволюции Румера на Z_4 / Z_16 и укладки в пазы K_4

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Operator` (`Operator`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Сигнатура:** `Z_16 -> Z_16; (Lambda_FCC x Z_21) -> Lambda_FCC`
    - **Файлы:** [`lean/MtCarrier/OntogenyMutagenesis.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/OntogenyMutagenesis.lean) · [`book/sources/chapters/06-stage6-biology.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-stage6-biology.tex)

## Предпосылки

- [Двухбитный регистр основания и октеты Румера на Z_4 / Z_16](../definitions/z4-base-register-and-rumer-octets.md)
- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](../claims/17a-c13-clique-atlas-k4-k5.md)

На биомолекулярном этаже сорта $\mathcal{M}$ перенос генетической информации и пространственная сборка полипептидной цепи управляются конечными комбинаторными операторами без стохастического перебора и свободных весов.


## 1. Побитовые операторы на регистрах $\mathbb{Z}_4$ и $\mathbb{Z}_{16}$

Для $2$-битного регистра основания $b = 2 b_{\mathrm{ring}} + b_{\mathrm{keto}} \in \mathbb{Z}_4$ и $4$-битного динуклеотидного стебля $s = (b_1 \ll 2) \mid b_2 \in \mathbb{Z}_{16}$ ([определение регистра $\mathbb{Z}_4 / \mathbb{Z}_{16}$](../definitions/z4-base-register-and-rumer-octets.md "")):


$$
\operatorname{comp}(b) := b \oplus 2, \qquad
\mathcal{R}(s) := s \oplus 15 = 15 - s, \qquad
\mathcal{R}\bigl(\mathcal{R}(s)\bigr) \equiv s,
$$


где инволюция Румера $\mathcal{R}$ переставляет кето/амино- и пурин/пиримидиновые биты обеих позиций стебля и переводит $8$ четырёхкратно вырожденных стеблей Октета I в $8$ расщепляемых стеблей Октета II.


## 2. Локальный $O(1)$-оператор ко-трансляционной укладки на кликах $K_4$

На каждом шаге рибосомного выхода $i \mapsto i + 1$ ($1 \le i \le L$) локальный оператор укладки выбирает для очередного класса $a_i \in \mathbb{Z}_{21}$ свободный узел $x_{i+1} \in (x_i + O_2(3)) \setminus V_{\mathrm{occ}}$ по четырём тетраэдрическим пазам $K_4 \subset \mathcal{C}_{13}$ ([17a](../claims/17a-c13-clique-atlas-k4-k5.md "")), максимизирующий локальный прирост целых водородных квантов $\Delta Q(x_{i+1}) \in \mathbb{Z}_{\ge 0}$, что строит самоизбегающую трёхмерную траекторию на $\Lambda_{\mathrm{FCC}}$ за линейное время $O(L)$.

## Следствия

- [Синонимичность 14/16 стеблей и сохранение октетов Румера](../claims/z4-rumer-synonymy-14-of-16.md)

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
