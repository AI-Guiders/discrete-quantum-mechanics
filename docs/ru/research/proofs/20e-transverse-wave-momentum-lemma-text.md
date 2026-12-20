# Вывод поперечности k_j A_ij = 0 из сохранения импульса и тензора напряжений

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Лемма: поперечность упругой волны k_j A_ij = 0 из сохранения импульса](../claims/20e-transverse-wave-momentum-lemma.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  В макроскопической линейной теории упругости океана ([20a](../claims/20a-gravity-elastic-regge-einstein.md ""), [предел Навье–Стокса](../claims/navier-stokes-hydrodynamic-limit.md "")) изотропный тензор напряжений выражается через деформацию $h_{ij}$ формулой Ламе $\sigma_{ij} = \lambda\,\delta_{ij}\operatorname{Tr}(h) + 2\mu\,h_{ij}$ с ненулевым модулем сдвига $\mu > 0$.
2.  В свободной волне без внешних массовых источников и без продольного переноса импульса дивергенция сдвиговых напряжений на фронте равна нулю: $\partial_j \sigma_{ij} = 0$ (иначе возникало бы продольное ускорение $\partial_t \pi_i \ne 0$ вдоль $\mathbf{k}$). При $\operatorname{Tr}(h) = 0$ и $\mu > 0$ это сводится к $\partial_j h_{ij} = 0$.
3.  Подстановка плоской волны $h_{ij}(x, t) = \operatorname{Re}\bigl(A_{ij}\,e^{i(\mathbf{k}\cdot\mathbf{x} - \omega t)}\bigr)$ заменяет $\partial_j$ на $i k_j$, что даёт $d = 3$ независимых линейных условия поперечности:
   
       $$
       k_j A_{ij} = 0 \qquad (i = 1, 2, 3).
       $$
   
       При выборе оси $z$ вдоль волнового вектора $\mathbf{k} = (0, 0, k)$ ($k \ne 0$) отсюда следует $A_{13} = A_{23} = A_{33} = 0$ (и $A_{31} = A_{32} = 0$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
