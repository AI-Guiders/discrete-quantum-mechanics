# Лемма: симметрия тензора деформации h_ij и 6 степеней свободы

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Lemma`) · **Домен:** `gravity` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `55/136` · **Язык:** `ru-RU`

## Предпосылки

- [Гравитация как упругая деформация океана и дискретный тензор Эйнштейна](20a-gravity-elastic-regge-einstein.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

## Утверждение

Пространственный тензор упругой деформации $h_{ij}$ на $12$-лучевой звезде кубооктаэдра $O_2(3)$ ([20a](20a-gravity-elastic-regge-einstein.md "")) симметричен ($h_{ij} = h_{ji}$) и в размерности $d = 3$ имеет ровно шесть независимых компонент, совпадающих с числом квадратных граней $|\square|$ кубооктаэдра:


$$
\dim_{\mathrm{sym}}(h) = \frac{d(d + 1)}{2} = 6 = |\square|.
$$

## Доказательство (`Machine`): [Формальная верификация симметрии и 6 степеней свободы тензора деформации в Lean 4](../proofs/20f-symmetric-strain-tensor-dof-lemma-lean4.md)

*Lean 4:* [`lean/MtCarrier/ContinuumPhysics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ContinuumPhysics.lean) · `gravitational_strain_tensor_lock_iff_d3`

## Доказательство (`Text`): [Вывод симметрии h_ij = h_ji и подсчёт d(d+1)/2 = 6 компонент](../proofs/20f-symmetric-strain-tensor-dof-lemma-text.md)

*Источник:* [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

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

## Следствия

- [Две поперечные поляризации гравитационных волн (+, x)](20c-gravitational-waves-two-polarizations.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
