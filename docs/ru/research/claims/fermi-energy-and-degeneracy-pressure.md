# Энергия Ферми и давление вырождения в длинноволновом пределе сорта T

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `103/175` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A4: спинорная когерентность U(1) x SU(2)](09c-a4-spinor-coherence.md)
- [Теорема A16: стационарность фермионного запрета Паули](11e-a16-pauli-exclusion.md)
- [Естественная система единиц от одной ступени действия A_0](18a-natural-units-ladder.md)
- [Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера](19b-ginzburg-landau-and-nlse.md)
- [Закон сохранения импульса](21b-conservation-of-momentum.md)

В длинноволновом пределе сорта $\mathcal{T}$ ($n\,\Delta x^3 \ll 1$, $T \to 0$) для системы $N_f$ фермионов в макрообъёме $V$ ($n = N_f / V$) с эффективной массой $m_{\mathrm{eff}}$:


$$
k_F = (3\pi^2 n)^{1/3}, \qquad
E_F = \frac{\hbar^2}{2 m_{\mathrm{eff}}}\,(3\pi^2 n)^{2/3}, \qquad
P_{\mathrm{deg}} = \frac{2}{5}\,n\,E_F = \frac{(3\pi^2)^{2/3}}{5}\,\frac{\hbar^2}{m_{\mathrm{eff}}}\,n^{5/3}.
$$

## Доказательство (`Text`): [Вывод энергии Ферми и давления вырождения из запрета Паули A16 и дисперсии НУШ](../proofs/fermi-energy-and-degeneracy-pressure-text.md)

*Источник:* [`docs/ru/making-of/vol2-floors/ch01.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/making-of/vol2-floors/ch01.md)

1.  По [теореме о сохранении импульса](../claims/21b-conservation-of-momentum.md "") собственные моды свободного сдвига на $\Lambda_{\mathrm{FCC}}$ параметризуются квазиимпульсом $\mathbf{k}$ в первой зоне Бриллюэна (плотность состояний в $k$-пространстве при макрообъёме $V$ равна $V / (2\pi)^3$).
2.  По [теореме о спинорной когерентности](../claims/09c-a4-spinor-coherence.md "") каждое состояние обладает $g_s = 2$ спиновыми компонентами ($U(1) \times SU(2)$), а по [теореме A16](../claims/11e-a16-pauli-exclusion.md "") фермионный запрет Паули допускает не более одного возбуждения в каждой спин-орбитальной моде.
3.  При $T \to 0$ в изотропном длинноволновом пределе ($k_F \Delta x \ll 1$) заполняются все моды внутри сферы $|\mathbf{k}| \le k_F$:


$$
N_f = 2\,\frac{V}{(2\pi)^3}\,\frac{4\pi}{3}\,k_F^3 = \frac{V\,k_F^3}{3\pi^2} \implies k_F = (3\pi^2 n)^{1/3}.
$$


4.  Из длинноволнового предела [уравнения Шрёдингера](../claims/19b-ginzburg-landau-and-nlse.md "") и [лестницы действия](../claims/18a-natural-units-ladder.md "") ($\mathcal{A}_0 = \hbar/2$) закон дисперсии имеет вид $E(\mathbf{k}) = \frac{\hbar^2 k^2}{2 m_{\mathrm{eff}}}$, откуда энергия Ферми равна $E_F = \frac{\hbar^2 k_F^2}{2 m_{\mathrm{eff}}} = \frac{\hbar^2}{2 m_{\mathrm{eff}}}(3\pi^2 n)^{2/3}$.
5.  Интегрирование по заполненной сфере Ферми даёт полную энергию $U = 2\frac{V}{(2\pi)^3}\int_0^{k_F} \frac{\hbar^2 k^2}{2m_{\mathrm{eff}}}\,4\pi k^2\,\mathrm{d}k = \frac{3}{5} N_f E_F$, а дифференцирование по объёму при постоянном $N_f$ — давление вырождения:


$$
P_{\mathrm{deg}} = -\left(\frac{\partial U}{\partial V}\right)_{N_f} = \frac{2}{5}\,\frac{U}{V} = \frac{2}{5}\,n\,E_F.
$$

## Следствия

- [Релятивистский предел вырождения, масштаб Чандрасекара и остановка коллапса на потолке A7](relativistic-degeneracy-and-chandrasekhar-limit.md)
- [Классическая термодинамика и статистическая физика](../theories/classical-thermodynamics.md)

*[DAG]: Ориентированный ациклический граф
*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[НУШ]: Нелинейное уравнение Шрёдингера
