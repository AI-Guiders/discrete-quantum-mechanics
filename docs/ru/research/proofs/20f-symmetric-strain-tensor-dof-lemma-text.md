# Вывод симметрии h_ij = h_ji и подсчёт d(d+1)/2 = 6 компонент

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Лемма: симметрия тензора деформации h_ij и 6 степеней свободы](../claims/20f-symmetric-strain-tensor-dof-lemma.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  **Симметрия $h_{ij} = h_{ji}$:** по определению звёздного тензора деформации ([20a](../claims/20a-gravity-elastic-regge-einstein.md "")) на оболочке $O_2(3)$:
   
       $$
       h_{ij} = \frac{2d}{|O_2(3)|}\sum_{e \in O_2(3)} \varepsilon_e\,\hat e_i \hat e_j.
       $$
   
       В силу коммутативности умножения вещественных компонент направляющих векторов $\hat e_i \hat e_j = \hat e_j \hat e_i$ для каждой пары индексов $(i, j)$ выполняется $h_{ij} = h_{ji}$.
2.  **Число независимых компонент:** симметричная матрица размера $d \times d$ полностью задаётся своими $d$ диагональными элементами $h_{ii}$ ($1 \le i \le d$) и $\binom{d}{2} = \frac{d(d - 1)}{2}$ строго наддиагональными элементами $h_{ij}$ ($1 \le i < j \le d$):
   
       $$
       \dim_{\mathrm{sym}}(h) = d + \frac{d(d - 1)}{2} = \frac{d(d + 1)}{2}.
       $$
   
       При $d = 3$ это даёт $\frac{3 \cdot 4}{2} = 6$, что совпадает с числом квадратных граней $|\square| = 6$ кубооктаэдра $O_2(3)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
