# Сверка параметров alpha-спирали и beta-листа с кристаллографическими эталонами Полинга–Кори

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `biology` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Ко-трансляционная укладка белка за линейное время O(L) и геометрия вторичных структур Полинга–Кори](../claims/cotranslational-linear-protein-folding-and-pauling-corey.md)
    - **Вид доказательства:** `Benchmark`
    - **Файл:** [`docs/ru/books/book1-monograph/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch07.md)
    - **Погрешность / мера согласия:** <= 0.36% across all secondary-structure steps
    - **Набор данных:** `Pauling, Corey & Branson (1951) PNAS X-ray parameters of alpha-helix, antiparallel beta-sheet & lipid bilayer hydrophobic thickness`

Сверка безпараметрических значений ($r_{\mathrm{cov}}(\mathrm{H}) = 0{,}37418\text{ \AA}$) с рентгеноструктурными эталонами Л. Полинга и Р. Кори:


-  число остатков на виток $\alpha$-спирали: $18/5 = 3{,}60$ против $3{,}60$ ($0{,}0\%$);
-  осевой шаг $\alpha$-спирали $h_\alpha$: $4\,r_{\mathrm{cov}}(\mathrm{H}) = 1{,}497\text{ \AA}$ против $1{,}50\text{ \AA}$ ($-0{,}22\%$);
-  шаг витка $\alpha$-спирали $P_\alpha$: $\frac{72}{5}\,r_{\mathrm{cov}}(\mathrm{H}) = 5{,}388\text{ \AA}$ против $5{,}40\text{ \AA}$ ($-0{,}22\%$);
-  осевой шаг антипараллельного $\beta$-листа $h_\beta$: $\frac{28}{3}\,r_{\mathrm{cov}}(\mathrm{H}) = 3{,}492\text{ \AA}$ против $3{,}48\text{ \AA}$ ($+0{,}36\%$);
-  толщина $18$-остаточного трансмембранного $\alpha$-стержня $L_{\mathrm{TM}}$: $72\,r_{\mathrm{cov}}(\mathrm{H}) = 26{,}94\text{ \AA}$ (гидрофобное ядро фосфолипидного бислоя мембраны $26\text{–}28\text{ \AA}$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
