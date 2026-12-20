# Четырёхканальная голономная томография сред и обращение 4D-нильпотентного томографа без деления

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `126/188` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [томография (`Q841267`)](https://www.wikidata.org/wiki/Q841267)

## Предпосылки

- [Четыре канала кубооктаэдра на сферах S_k ГЦК и правила отбора](fcc-four-channels-and-selection-rules.md)
- [Матричный комплекс когомологий де Рама и обращение нильпотентных матриц](26g-de-rham-cohomology-and-nilpotent-inversion.md)
- [Запрет калибровочно-стерильных частиц тёмной материи (D_dark = 0)](no-sterile-dark-matter-particles.md)

1.  **Томографическое разложение импеданса без тёмного остатка:** для любого узла $\mathbf{x}$ с чётным рёберным дефицитом Бома $\delta K_{\mathbf{x}\mathbf{y}} = 128\,\mu_{\mathbf{x}}\mu_{\mathbf{y}} - \mu_{\mathbf{x}}\mu_{\mathbf{y}}\mathcal{C}_3(A_{\mathbf{x}\mathbf{y}}) = \mu_{\mathbf{x}}\mu_{\mathbf{y}}|A_{\mathbf{x}\mathbf{y}}| \ge 0$ знаменатель импеданса раскладывается на барионную массу и фазовый дефицит при тождественно нулевом тёмном остатке ([отсутствие стерильных тёмных частиц](no-sterile-dark-matter-particles.md "")):


$$
D(\mathbf{x}) = D_{\mathrm{baryon}}(\mu) - \sum_{\mathbf{y} \in \mathbf{x} + O_2(3)} \mu_{\mathbf{x}}\mu_{\mathbf{y}}|A_{\mathbf{x}\mathbf{y}}|, \qquad D_{\mathrm{dark}}(\mathbf{x}) \equiv 0.
$$


2.  **Точное обращение $4$-канального нильпотентного томографа:** на четырёх каналах сфер кубооктаэдра $(V, E, \square, \triangle)$ ([четыре канала](fcc-four-channels-and-selection-rules.md "")) верхнетреугольное смешивание $N_{\mathrm{nil}}$ удовлетворяет $N_{\mathrm{nil}}^3 = 0$, поэтому обратный оператор реконструкции $(I_4 + N_{\mathrm{nil}})^{-1} = I_4 - N_{\mathrm{nil}} + N_{\mathrm{nil}}^2$ ([26g](26g-de-rham-cohomology-and-nilpotent-inversion.md "")) восстанавливает все четыре канала точно за конечное число целочисленных сложений и сдвигов (`nilpotentTomographInverse24xOp ∘ nilpotentTomographForward2xOp = id`).

## Доказательство (`Machine`): [Формальная верификация точного обращения 4D-нильпотентного томографа в Lean 4](../proofs/four-channel-nilpotent-holonomy-tomography-lean4.md)

*Lean 4:* [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean) · `laplace_demon_impossibility_and_geometric_maxwell_demon_operator`

## Доказательство (`Text`): [Вывод томографического баланса D_baryon - delta K и обращения 4D-каскада при N_nil^3 = 0](../proofs/four-channel-nilpotent-holonomy-tomography-text.md)

*Источник:* [`docs/ru/books/book3-engineering/ch07.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book3-engineering/ch07.md)

1.  Подставляя $\mathcal{C}_3(A_{\mathbf{x}\mathbf{y}}) = 128 - |A_{\mathbf{x}\mathbf{y}}|$ в $\zeta_{\mathrm{real}}(\mathbf{x}) = \sum_{\mathbf{y}} \mu_{\mathbf{x}}\mu_{\mathbf{y}}\mathcal{C}_3(A_{\mathbf{x}\mathbf{y}})$, получаем $D(\mathbf{x}) = \varepsilon(3) + 128\mu_{\mathbf{x}}^2 + 128\sum_{\mathbf{y}}\mu_{\mathbf{x}}\mu_{\mathbf{y}} - \sum_{\mathbf{y}}\mu_{\mathbf{x}}\mu_{\mathbf{y}}|A_{\mathbf{x}\mathbf{y}}|$, где дополнительных слагаемых вне $\mu$ и $A$ нет ($D_{\mathrm{dark}} \equiv 0$).
2.  Для прямого $2\times$-оператора $y = (2s_0 + s_1,\; 2s_1 + 2s_2,\; 2s_2,\; 2s_3)$ обратные формулы $(12y_0 - 6y_1 + 6y_2)/24 = s_0$, $(12y_1 - 12y_2)/24 = s_1$, $12y_2/24 = s_2$, $12y_3/24 = s_3$ восстанавливают $(s_0, s_1, s_2, s_3)$ тождественно для всех целых входов (`book3-engineering/ch07.md` и `HardwarePhotovoltaics.lean`).

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
