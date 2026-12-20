# Открытие каталитических ворот в инкапсулированном 3D-автомате

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `155/175` · **Язык:** `ru-RU`

## Предпосылки

- [Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)
- [Билинейные операторы многочастичного окружения](multibody-holonomy-bilinear-operators.md)
- [Пороговый затвор Гейзенберга–Паули Phi_gate и оператор энергии n_E](../operators/heisenberg-pauli-gate-and-energy-operator.md)

Для центральной молекулы с амплитудой $\mu_{\mathrm{center}} = N_\varphi = 13$ на входе инкапсулированного 3D-автомата $\Psi_{\mathrm{out}} = \mathrm{runCarrierAutomatonOp}(3, t, \Psi_{\mathrm{in}})$:


1.  в инертной тепловой оболочке растворителя ($\varphi_{\mathrm{env}} = \Delta\varphi_{\mathrm{disc}} = 41$, $C(41) = +87$) продольный вклад $12$ лучей $O_2(3)$ повышает импеданс до $D_{\mathrm{uncat}}(13) = 206\,260$, откуда


$$
|\Phi_{\mathrm{raw}}| = \left\lfloor \frac{64 \cdot 12 \cdot 169 \cdot 41}{206\,260} \right\rfloor = 25 < \Delta\varphi_{\mathrm{disc}} = 41 \implies \Phi_{\mathrm{gate}} = 0;
$$


2.  в координационной полости катализатора $O_2(3)$ ($\varphi_{\mathrm{env}} = A_{\mathrm{coh}} = 139$, $C(139) = -11$, $S(139) = +117$) $12$ отрицательных вкладов компенсируют барьер узла, снижая импеданс до $D_{\mathrm{cat}}(13) = 7\,516$ и открывая затвор за $t = 1$ такт:


$$
|\Phi_{\mathrm{gate}}| = 160 > Q_\square = 128 \implies C(\Phi_{\mathrm{gate}}) = -32 < 0.
$$

## Доказательство (`Machine`): [Формальная верификация открытия каталитических ворот на O_2(3) в Lean 4](../proofs/encapsulated-3d-catalytic-gate-chemical-lean4.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean) · `catalytic_reaction_gate_opening_on_cuboctahedron`

## Доказательство (`Machine`): [Формальная верификация открытия каталитических ворот в 3D-автомате в Lean 4](../proofs/encapsulated-3d-catalytic-gate-lean4.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean) · `encapsulated_automaton_input_output_theorem`

## Доказательство (`Text`): [Вывод переключения затвора в инкапсулированном 3D-автомате](../proofs/encapsulated-3d-catalytic-gate-text.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

Для центрального узла с $\mu_{\mathrm{center}} = 13$ ($\mu_{\mathrm{center}}^2 = 169$) в $12$-лучевом окружении кубооктаэдра $O_2(3)$:


1.  в инертном растворителе ($\varphi_{\mathrm{env}} = 41$, $C(41) = +87$, $S(41) = +41$) все $12$ продольных вкладов положительны и складываются с полом $\varepsilon(3) = 8192$ и барьером узла $128 \cdot 169 = 21\,632$:


$$
D_{\mathrm{uncat}}(13) = 8192 + 128 \cdot 169 + 12 \cdot 169 \cdot 87 = 206\,260, \qquad
|\Phi_{\mathrm{raw}}| = \left\lfloor \frac{64 \cdot 12 \cdot 169 \cdot 41}{206\,260} \right\rfloor = 25 < 41,
$$


   поэтому пороговый затвор остаётся закрытым ($\Phi_{\mathrm{gate}} = 0$);


2.  в полости катализатора ($\varphi_{\mathrm{env}} = A_{\mathrm{coh}} = 139$, $C(139) = -11$, $S(139) = +117$) $12$ отрицательных вкладов $12 \cdot 169 \cdot (-11) = -22\,308$ компенсируют собственный барьер $21\,632$:


$$
D_{\mathrm{cat}}(13) = 8192 + 21\,632 - 22\,308 = 7\,516, \qquad
|\Phi_{\mathrm{gate}}| = 160 > Q_\square = 128,
$$


   что за $t = 1$ такт переводит центр за седло переходного состояния ($C(\Phi_{\mathrm{gate}}) = 128 - 160 = -32 < 0$).

## Следствия

- [Аддитивный гомоморфизм многокомпонентной внешней среды и достаточность одеяла Маркова](markov-blanket-environment-homomorphism.md)
- [Метод функционала плотности (DFT Кон–Шэма)](../theories/kohn-sham-dft.md)

*[DAG]: Ориентированный ациклический граф
*[DFT]: Метод функционала плотности (Density Functional Theory)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
