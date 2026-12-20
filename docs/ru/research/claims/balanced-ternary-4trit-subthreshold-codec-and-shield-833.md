# Сбалансированный троичный 4-тритный кодек в коридоре Гейзенберга [-40, +40], бабочка Грея и запорный экран 833

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `model-theory` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `121/187` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [сбалансированная троичная система счисления (`Q2346165`)](https://www.wikidata.org/wiki/Q2346165) · [ProofWiki](https://proofwiki.org/wiki/Definition:Balanced_Ternary_Representation)

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Преодоление предела Ландауэра и 12-лучевой демон Максвелла без памяти](landauer-bypass-and-maxwell-demon-o2-3.md)

1.  **Сбалансированный троичный $4$-тритный кодек без потерь:** подпороговый коридор $[-40, +40]$ мёртвой зоны $\Delta\varphi_{\mathrm{disc}}(3) = 41$ ([11c](11c-a8-heisenberg-deadband-41.md "")) содержит ровно $|\mathcal{E}_{\mathrm{Heis}}(3)| = 2 \cdot 41 - 1 = 81 = 3^4 = \mathrm{mod\_bits}(3)^2$ состояний и находится в точной биекции с $4$-тритными словами $(t_3, t_2, t_1, t_0) \in \{-1, 0, +1\}^4$:


$$
\Delta\varphi = 27\,t_3 + 9\,t_2 + 3\,t_1 + t_0 \in [-40, +40] \quad\Longrightarrow\quad \hat{n}_E(\Delta\varphi) \equiv 0, \qquad \mathcal{S}_3(\Delta\varphi) \equiv \Delta\varphi.
$$


2.  **Бабочка ротатора в коде Грея:** на всех $512$ точках кольца $\mathbb{Z}/512\mathbb{Z}$ проекции $(\mathcal{C}_3, \mathcal{S}_3)$ побитово совпадают с безветвевой квадрантной бабочкой Грея $\mathbb{Z}_{512} \cong \mathbb{Z}_4^{\mathrm{Gray}} \ltimes \mathbb{Z}_{128}$ (`grayButterflyRotatorPairOp`).
3.  **Внутренний запорный экран и потолок баллистического волновода:** при синфазном запирании на потолке $\mu = 64$ импеданс экрана равен $D_{\mathrm{shield,\max}}(3) = 833\,\varepsilon(3) = 6\,823\,936$ (гася внешние удары с $\lfloor 64 z_{\mathrm{rad}} / 6\,823\,936 \rfloor < 41$ в нуль рассеяния $\Phi_{\mathrm{scatter}} = 0$), а максимальный беспотерьный ток волновода равен $\mathcal{J}_{\max}(3) = K_P(3)^2 Q_\square(3) = 64^2 \cdot 128 = 524\,288$.

## Доказательство (`Machine`): [Формальная верификация 4-тритного кодека Гейзенберга и бабочки Грея на Z_512 в Lean 4](../proofs/balanced-ternary-4trit-subthreshold-codec-and-shield-833-lean4.md)

*Lean 4:* [`lean/MtCarrier/ReversibleComputing.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ReversibleComputing.lean) · `reversible_computing_zero_landauer_heat_and_paradox_resolutions_operator`

## Доказательство (`Text`): [Вывод биекции [-40, +40] <-> {-1, 0, +1}^4, бабочки Грея и порога экранирования 6 823 936](../proofs/balanced-ternary-4trit-subthreshold-codec-and-shield-833-text.md)

*Источник:* [`docs/ru/books/book1-monograph/ch10.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch10.md)

1.  Сдвиг $u = \Delta\varphi + 40$ переводит $[-40, +40]$ в $[0, 80] = [0, 3^4 - 1]$; однозначная запись $u$ в системе счисления по основанию $3$ с цифрами $d_k \in \{0, 1, 2\}$ и сдвигом $t_k = d_k - 1 \in \{-1, 0, +1\}$ даёт искомую биекцию. Поскольку $|\Delta\varphi| \le 40 < 41 \le 128$, имеем $\hat{n}_E(\Delta\varphi) = \lfloor |\Delta\varphi|/41 \rfloor = 0$ и $\mathcal{S}_3(\Delta\varphi) = 128 - |128 - \Delta\varphi| = \Delta\varphi$.
2.  Разбиение $9$-битного фазового индекса на два старших квадрантных бита $(q_1, q_0)$ и $7$-битную мантиссу $m_7 \in [0, 127]$ с дополнением $128 - m_7$ воспроизводит знаки и величины $(\mathcal{C}_3, \mathcal{S}_3)$ на всём $\mathbb{Z}_{512}$.
3.  При $\mu = 64$ и $\Delta\varphi = 0$ имеем $D_{\mathrm{shield,\max}} = 833 \cdot 8192 = 6\,823\,936$ и $\mathcal{J}_{\max} = 64^2 \cdot 128 = 524\,288$ (`book1-monograph/ch10.md`, `ReversibleComputing.lean` и `HardwarePhotovoltaics.lean`).

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
