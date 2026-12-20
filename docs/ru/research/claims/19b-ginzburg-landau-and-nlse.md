# Макропредел Гинзбурга–Ландау и нелинейное уравнение Шрёдингера

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M->T` · **Статус:** `stable` · **Порядок в DAG:** `51/136` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A14: калибровочная U(1)-инвариантность и C/P/T-симметрия](11d-a14-u1-cpt-symmetry.md)
- [Точная коммутативность оператора измерения B_N при конечном N >= 1](14-measurement-commutativity-bn.md)
- [Оператор макроизмерения B_N (прибор разрешения N >= 1)](../operators/measurement-operator-bn.md)

## Утверждение

В длинноволновом пределе для медленного макрополя $\Phi = \mathcal{B}_N z$ ([оператор $\mathcal{B}_N$](../operators/measurement-operator-bn.md "")):


1.  глобальная $\mathrm{U}(1)$-инвариантность $\Phi \mapsto \Phi e^{i\theta}$ и малость градиентов фиксируют функционал свободной энергии Гинзбурга–Ландау и обратимую динамику нелинейного уравнения Шрёдингера:
   
       $$
       i\hbar\,\frac{\partial\Phi}{\partial t} = \frac{\delta\mathcal{F}_{\mathrm{GL}}}{\delta\Phi^*} = \alpha\,\Phi - \frac{\hbar^2}{2m}\,\nabla^2\Phi + \beta\,|\Phi|^2\Phi;
       $$
2.  необратимость крупномасштабного осреднения $\mathcal{B}_N$ добавляет в макроскопическое уравнение диссипативный член $\nu_{\mathrm{CA}}\nabla^2\Phi$ без введения диссипации в обратимый закон $g$ сорта $\mathcal{M}$.

## Доказательство (`Text`): [Вывод функционала Гинзбурга–Ландау и НУШ с диссипацией осреднения](../proofs/19b-ginzburg-landau-and-nlse-text.md)

*Источник:* [`book/sources/chapters/04-macro.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/04-macro.tex)

1.  **Построение функционала $\mathcal{F}_{\mathrm{GL}}[\Phi]$:** медленное поле $\Phi = \mathcal{B}_N z$ преобразуется глобальным сдвигом фазы $\mathrm{U}(1)$ ([11d](../claims/11d-a14-u1-cpt-symmetry.md "")) как $\Phi \mapsto \Phi e^{i\theta}$. Инвариантность плотности свободной энергии от $\theta$ и малость старших производных после $\mathcal{B}_N$ оставляют в разложении лишь $|\Phi|^2$, ведущий член насыщения фазы $|\Phi|^4$ (при $\rho_E \ll K_P$) и первый градиент $|\nabla\Phi|^2$:
   
       $$
       \mathcal{F}_{\mathrm{GL}}[\Phi] = \mathcal{F}_0 + \int_V \left(\alpha|\Phi|^2 + \frac{\beta}{2}|\Phi|^4 + \frac{\hbar^2}{2m}|\nabla\Phi|^2\right)\mathrm{d}^3 x.
       $$
2.  **Первая вариация и обратимое НУШ:** при вариации $\Phi^* \mapsto \Phi^* + \delta\Phi^*$ с фиксированными данными на границе $\partial V$ интегрирование градиентного слагаемого по частям $\int_V \nabla\Phi\cdot\nabla\delta\Phi^*\,\mathrm{d}^3 x = -\int_V (\nabla^2\Phi)\,\delta\Phi^*\,\mathrm{d}^3 x$ даёт:
   
       $$
       \frac{\delta\mathcal{F}_{\mathrm{GL}}}{\delta\Phi^*} = \alpha\Phi - \frac{\hbar^2}{2m}\nabla^2\Phi + \beta|\Phi|^2\Phi.
       $$
   
       Подстановка в динамическое уравнение $i\hbar\,\partial_t\Phi = \delta\mathcal{F}_{\mathrm{GL}}/\delta\Phi^*$ даёт консервативное нелинейное уравнение Шрёдингера.
3.  **Диссипация осреднения $\nu_{\mathrm{CA}}\nabla^2\Phi$:** поскольку оператор макроизмерения $\mathcal{B}_N$ ([14](../claims/14-measurement-commutativity-bn.md "")) отбрасывает мелкомасштабные моды (не инъективен на $\mathcal{T}$), учёт крупномасштабного огрубления добавляет к проекции в $\mathcal{T}$ эффективную кинематическую вязкость $\nu_{\mathrm{CA}}\nabla^2\Phi$ при сохранении строгой биективности закона $g$ в $\mathcal{M}$.

## Следствия

- [Границы применимости непрерывной квантовой механики (CQM)](25a-cqm-applicability-hoare-triple.md)
- [Энергия Ферми и давление вырождения в длинноволновом пределе сорта T](fermi-energy-and-degeneracy-pressure.md)
- [Continuous Quantum Mechanics (CQM): эффективная предельная теория](../theories/cqm.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[CQM]: Continuous Quantum Mechanics (непрерывная квантовая механика)
*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[DQM]: Discrete Quantum Mechanics (дискретная квантовая механика)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[НУШ]: Нелинейное уравнение Шрёдингера
