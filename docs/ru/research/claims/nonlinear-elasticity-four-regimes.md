# Четыре режима нелинейной упругости на фазовом кольце Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `110/120` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)

Для упругого сдвига фазы $d\varphi \in [0, 257]$ на кольце $\mathbb{Z}/512\mathbb{Z}$ выделяются четыре режима отклика:


1.  **Бездиссипативный коридор Гука ($0 \le d\varphi < \Delta\varphi_{\mathrm{disc}} = 41$):** восстанавливающая сила линейна, внутреннее трение и циклическая усталость равны нулю.
2.  **Неупругое внутреннее трение ($41 \le d\varphi \le Q_\square = 128$):** активация трения при $d\varphi = 41$ и достижение максимума прочности $S(128) = Q_\square = 128$ ($C(128) = 0$).
3.  **Пост-пиковое разупрочнение ($128 < d\varphi < 256$):** убывание восстанавливающей силы с наклоном $-1$ вплоть до $1$ при $d\varphi = 255$.
4.  **Предел Паули ($d\varphi = \Phi_{\mathrm{Pauli}} = 256$) и дислокация Бюргерса:** обнуление силы при $256$ и скачок ветви $q_e : 0 \to +1$ при $d\varphi = 257$.

## Доказательство (`Machine`): [Формальная верификация четырёх режимов нелинейной упругости в Lean 4](../proofs/nonlinear-elasticity-four-regimes-lean4.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean) · `nonlinear_elasticity_four_regimes_metal_fatigue_and_coupled_pendulum_operator`

## Доказательство (`Text`): [Вывод четырёх режимов нелинейной упругости на Z/512Z](../proofs/nonlinear-elasticity-four-regimes-text.md)

*Lean 4:* [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

На фазовом кольце $\mathbb{Z}/512\mathbb{Z}$ с порогом $\Delta\varphi_{\mathrm{disc}} = 41$, четвертью $Q_\square = 128$ и полупериодом $\Phi_{\mathrm{Pauli}} = 256$:


1.  при $0 \le d\varphi \le 40$ сдвиг ниже порога $41$, поэтому внутреннее трение и скачок ветви равны нулю, а сила линейна по $d\varphi$;
2.  при $41 \le d\varphi \le 128$ активируется внутреннее трение и $S(d\varphi)$ возрастает до максимума $S(128) = 128$ ($C(128) = 0$);
3.  при $128 < d\varphi < 256$ имеем $C(d\varphi) < 0$ и $S(d\varphi) = 256 - d\varphi$ убывает с наклоном $-1$;
4.  при $d\varphi = 256$ сила $S(256) = 0$, а при $d\varphi = 257$ сдвинутое деление на $512$ даёт скачок ветви $q_e = +1$.
