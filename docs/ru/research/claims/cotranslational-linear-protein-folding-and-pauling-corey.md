# Ко-трансляционная укладка белка за линейное время O(L) и геометрия вторичных структур Полинга–Кори

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Hypothesis`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `draft` · **Порядок в DAG:** `104/188` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [фолдинг белка (`Q847556`)](https://www.wikidata.org/wiki/Q847556)

## Предпосылки

- [Кликовый атлас 13-узлового ядра C_13 и отсутствие 5-клик (K_{>=5} = 0)](17a-c13-clique-atlas-k4-k5.md)
- [Четыре канала кубооктаэдра на сферах S_k ГЦК и правила отбора](fcc-four-channels-and-selection-rules.md)
- [Ковалентные радиусы первых трёх периодов и кратных связей](covalent-radii-periods-1-to-3.md)

1.  **Линейная сложность ко-трансляционной укладки:** при пошаговом выходе цепи длины $L$ из рибосомного туннеля каждый $\mathrm{C}_\alpha$-узел на решётке $O_2(3)$ выбирает один из $3$ дискретных пазов тетраэдра $K_4$ ([кликовый атлас $\mathcal{C}_{13}$](17a-c13-clique-atlas-k4-k5.md "")), максимизирующий число замкнутых водородных квантов в локальной $12$-лучевой окрестности, поэтому время укладки линейно:


$$
T_{\mathrm{fold}}(L) \le 3L = O(L).
$$


2.  **Безпараметрические размеры вторичных структур Полинга–Кори:** через $r_{\mathrm{cov}}(\mathrm{H}) = \kappa\,a_0 \approx 0{,}37418\text{ \AA}$ ([ковалентные радиусы](covalent-radii-periods-1-to-3.md "")) и ранги каналов $O_2(3)$ ([четыре канала](fcc-four-channels-and-selection-rules.md "")) число остатков на виток $\alpha$-спирали ($13$-атомное кольцо $N_\varphi$), осевой шаг $h_\alpha$, шаг витка $P_\alpha$, толщина $18$-остаточного трансмембранного стержня $L_{\mathrm{TM}}$ и шаг $\beta$-листа $h_\beta$ равны:


$$
n_\alpha = \frac{|O_2(3)| + |\square(3)|}{d_{\mathrm{out}}(E)} = \frac{18}{5} = 3{,}6, \qquad
h_\alpha = d_{\mathrm{in}}(\square)\,\kappa a_0 = 4\,\kappa a_0 \approx 1{,}497\text{ \AA},
$$


$$
P_\alpha = n_\alpha\,h_\alpha = \frac{72}{5}\,\kappa a_0 \approx 5{,}388\text{ \AA}, \qquad
L_{\mathrm{TM}} = 18\,h_\alpha = 72\,\kappa a_0 \approx 26{,}94\text{ \AA}, \qquad
h_\beta = \left(\mathrm{mod\_bits}(3) + \frac{1}{d}\right)\kappa a_0 = \frac{28}{3}\,\kappa a_0 \approx 3{,}492\text{ \AA}.
$$


## Открытый шаг (причина статуса `draft`)

Линейная оценка $O(L)$ по $3$ дискретным слотам $K_4$ строга на решёточном графе, однако рациональные множители $18/5$, $4$ и $28/3$ перед $r_{\mathrm{cov}}(\mathrm{H})$ для $\alpha$-спирали и $\beta$-листа требуют прямого вывода из минимизации билинейной энергии связи по углам Рамачандрана пептидного звена $\mathrm{C_\alpha\text{--}C\text{--}N}$.

## Доказательство (`Benchmark`): [Сверка параметров alpha-спирали и beta-листа с кристаллографическими эталонами Полинга–Кори](../proofs/cotranslational-linear-protein-folding-and-pauling-corey-benchmark.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

*Погрешность / мера согласия:* <= 0.36% across all secondary-structure steps

Сверка безпараметрических значений ($r_{\mathrm{cov}}(\mathrm{H}) = 0{,}37418\text{ \AA}$) с рентгеноструктурными эталонами Л. Полинга и Р. Кори:


-  число остатков на виток $\alpha$-спирали: $18/5 = 3{,}60$ против $3{,}60$ ($0{,}0\%$);
-  осевой шаг $\alpha$-спирали $h_\alpha$: $4\,r_{\mathrm{cov}}(\mathrm{H}) = 1{,}497\text{ \AA}$ против $1{,}50\text{ \AA}$ ($-0{,}22\%$);
-  шаг витка $\alpha$-спирали $P_\alpha$: $\frac{72}{5}\,r_{\mathrm{cov}}(\mathrm{H}) = 5{,}388\text{ \AA}$ против $5{,}40\text{ \AA}$ ($-0{,}22\%$);
-  осевой шаг антипараллельного $\beta$-листа $h_\beta$: $\frac{28}{3}\,r_{\mathrm{cov}}(\mathrm{H}) = 3{,}492\text{ \AA}$ против $3{,}48\text{ \AA}$ ($+0{,}36\%$);
-  толщина $18$-остаточного трансмембранного $\alpha$-стержня $L_{\mathrm{TM}}$: $72\,r_{\mathrm{cov}}(\mathrm{H}) = 26{,}94\text{ \AA}$ (гидрофобное ядро фосфолипидного бислоя мембраны $26\text{–}28\text{ \AA}$).

## Доказательство (`Text`): [Вывод оценки T_fold(L) <= 3L и параметров alpha-спирали и beta-листа Полинга–Кори](../proofs/cotranslational-linear-protein-folding-and-pauling-corey-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)

1.  Пептидная плоскость жёстко лежит в гексагональном сечении $O_2(3)$, а у каждого тетраэдрического $\mathrm{C}_\alpha$-узла остаются ровно $3$ дискретных слота $K_4$ ($\alpha$-поворот с водородным мостом $i \to i+4$, плоский $\beta$-зигзаг и $\gamma$-разворот петли). Поскольку оценка локальной голономии на $12$ соседях занимает $O(1)$ операций на остаток, последовательная укладка цепи длины $L$ требует не более $3L$ пробных шагов.
2.  Внутримолекулярный мост $i \to i+4$ замыкает $13$-членный цикл ($N_\varphi(3) = 13$), а отношение суммы $|O_2(3)| + |\square(3)| = 18$ к внешнему рёберному рангу $d_{\mathrm{out}}(E) = 5$ даёт $n_\alpha = 18/5 = 3{,}6$ остатка на виток. Умножение $r_{\mathrm{cov}}(\mathrm{H}) = \kappa a_0$ на $4$, $72/5$, $72$ (пять полных витков $5 \cdot 3{,}6 = 18$ остатков) и $9 + 1/3 = 28/3$ даёт $h_\alpha, P_\alpha, L_{\mathrm{TM}}$ и $h_\beta$ (`Теорема 7.3(1–2)` в `book1-monograph/ch07.md`).

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
