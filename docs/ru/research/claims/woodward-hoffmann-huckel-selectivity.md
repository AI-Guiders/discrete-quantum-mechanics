# Селективность Хюккеля и Вудворда–Хоффмана на кольце Z_512

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `chemistry` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `184/190` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [L1-закон сохранения химической связи и седло переходного состояния |A^‡| = 128](chemical-bond-l1-and-saddle-128.md)

На фазовом кольце $\mathbb{Z}_{512}$ с квантом порога $\Delta\varphi_{\mathrm{disc}} = 41$ и седловой точкой $Q_\square = 128$:


1.  трёхквантовый тепловой сдвиг $3\Delta\varphi_{\mathrm{disc}} = 123 < 128$ остаётся в связывающей яме ($C(123) = +5 > 0$), тогда как четырёхквантовый сдвиг $4\Delta\varphi_{\mathrm{disc}} = 164 > 128$ перебрасывает фазу за седло в режим разрыва ($C(164) = -36 < 0$);
2.  для сопряжённого кольца с числом $\pi$-центров $N_\pi$ суммарная фаза $\Phi_{\mathrm{ring}}(N_\pi) \equiv 128\,N_\pi + 256 \pmod{512}$ даёт связывающий максимум ($C = +128$) при $N_\pi = 4n + 2$ (термически разрешённый переход $[4+2]$ на гексагональном срезе $\{111\}$ кубооктаэдра) и антисвязывающий полюс ($C = -128$) при $N_\pi = 4n$ (запрещённый термически переход $[2+2]$ на квадратной грани $\square$).

## Доказательство (`Machine`): [Формальная верификация селективности Вудворда–Хоффмана в Lean 4](../proofs/woodward-hoffmann-huckel-selectivity-lean4.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean) · `woodward_hoffmann_and_valence_123_stability_from_d3`

## Доказательство (`Text`): [Вывод селективности Хюккеля и Вудворда–Хоффмана из порога 41 и седла 128](../proofs/woodward-hoffmann-huckel-selectivity-text.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

1.  По [теореме о пороге дискретности](../claims/11c-a8-heisenberg-deadband-41.md "") минимальный надпороговый сдвиг равен $\Delta\varphi_{\mathrm{disc}} = 41$. Для трёх квантов $3 \cdot 41 = 123 < 128 \implies C(123) = 128 - 123 = +5 > 0$ (связывание сохраняется), а для четырёх квантов $4 \cdot 41 = 164 > 128 \implies C(164) = 128 - 164 = -36 < 0$ (переход через седло к разрыву связи).
2.  На замкнутом сопряжённом кольце из $N_\pi$ центров суммарная фаза $\Phi_{\mathrm{ring}}(N_\pi) \equiv 128\,N_\pi + 256 \pmod{512}$:
   
   -  при $N_\pi = 4n + 2$ ($6$-вершинный гексагональный срез $\{111\}$ кубооктаэдра, $[4+2]$): $\Phi_{\mathrm{ring}} \equiv 512n + 512 \equiv 0 \pmod{512}$, $C(0) = +128$;
   -  при $N_\pi = 4n$ ($4$-вершинная квадратная грань $\square$, $[2+2]$): $\Phi_{\mathrm{ring}} \equiv 512n + 256 \equiv 256 \pmod{512}$, $C(256) = -128$ (требуется фотохимическое возбуждение на $6$ квантов).

## Следствия

- [Водородно-стекинговый порог устойчивости динуклеотидного стебля и линейное разделение октетов Румера](codon-stem-hbond-stability-and-rumer-threshold.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
