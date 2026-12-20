# Доказательство запрета объёмного сжатия и условия Tr(h^wave) = 0

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Лемма: нулевой след безмассовой упругой волны Tr(h^wave) = 0](../claims/20-incompressible-traceless-wave-lemma.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  **Вычисление следа $\operatorname{Tr}(h)$ на звезде $O_2(3)$:** по определению усреднённого по $12$-лучевой звезде тензора деформации $h_{ij} = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,\hat e_i \hat e_j$ при $d = 3$, $|O_2(3)| = 12$ и единичной длине направляющих векторов ($\sum_{i=1}^3 \hat e_i^2 = 1$) взятие следа даёт:
   
       $$
       \operatorname{Tr}(h) = \sum_{i=1}^3 h_{ii} = \frac{6}{12}\sum_{e \in O_2(3)} \varepsilon_e \left(\sum_{i=1}^3 \hat e_i^2\right) = \frac{1}{2}\sum_{e \in O_2(3)} \varepsilon_e = 6\,\bar{\varepsilon},
       $$
   
       где $\bar{\varepsilon} := \frac{1}{12}\sum_{e \in O_2(3)} \varepsilon_e = \delta\rho / \rho_{\mathrm{vac}}$ — среднее по звезде относительное изменение плотности океана.
2.  **Запрет свободного объёмного сжатия на безмассовом фронте:**
   
   -  В сорте $\mathcal{M}$ дискретная унитарность $A_3$ ([09b](../claims/09b-a3-unitarity.md "")) сохраняет локальную квадратичную норму $\mu_0^2 + \mu_1^2$ в каждой ячейке при сдвиге фазы; океан локально несжимаем.
   -  Одновременно предельная мантисса $K_P = 64$ ($A_7$, [11a](../claims/11a-a7-density-ceiling.md "")) задаёт конечную жёсткость среды: любое ненулевое объёмное сжатие $\bar{\varepsilon} \ne 0$ порождает локальную плотность энергии упругого сжатия $\propto K_P^2\,\bar{\varepsilon}^2$ и восстанавливающую продольную силу давления (т.е. либо продольную моду, либо массивную щель, не лежащую на безмассовом световом конусе $\omega = c k$).
   -  Для свободного безмассового волнового фронта в пустом океане плотность обязана оставаться на равновесном фоне ($\bar{\varepsilon} = \delta\rho/\rho_{\mathrm{vac}} = 0$), откуда немедленно следует $\operatorname{Tr}(h^{\mathrm{wave}}) = 6\bar{\varepsilon} = 0$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
