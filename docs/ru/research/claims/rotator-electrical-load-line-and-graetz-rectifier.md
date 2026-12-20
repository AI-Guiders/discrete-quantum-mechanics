# Нагрузочная прямая, реактивная ортогональность, выпрямитель Гретца и диагонализация 12 катушек на Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `161/190` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [диодный мост (`Q1146554`)](https://www.wikidata.org/wiki/Q1146554)

## Предпосылки

- [Следствие: мощность фазовой группы N_ring = 512 (Z/512Z)](04a-z512-phase-ring.md)
- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Кубооктаэдр O_2(3) как координационная оболочка 12 соседей](../definitions/cuboctahedron-o2-3.md)

В теоретической электротехнике фазовой эстафеты на $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ напряжение $V(\varphi) = \mathcal{C}_3(\varphi)$ и ток $I(\varphi) = \mathcal{S}_3(\varphi)$ подчиняются четырём точным законам:


1.  **Нагрузочная прямая постоянного тока и согласование мощности (MPPT):** при $0 \le k \le 128$ сумма $V(k) + I(k) = (128 - k) + k \equiv 128 = Q_\square(3)$ ([L1-тождество](04c-square-face-l1-identity.md "")), а мощность достигает потолка $K_P(3)^2 = 4096$ ([11a](11a-a7-density-ceiling.md "")) на биссектрисе согласования $k = 64$:


$$
P(k) = V(k)\,I(k) = 64^2 - (64 - k)^2 \le 4096.
$$


2.  **Ортогональность переменного тока и резонанс $LC$:** $\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\,\mathcal{S}_3(\varphi) = 0$, $\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)^2 = 2\,796\,288$ и противофазное гашение реактивностей $\mathcal{C}_3(\varphi + 128) + \mathcal{C}_3(\varphi + 384) \equiv 0$.
3.  **Выпрямители:** за период $512$ сумма однополупериодного выпрямления равна $\sum_{\varphi=0}^{511}\max(0, \mathcal{S}_3(\varphi)) = 16\,384 = 128^2$ ($\bar{I}_{1/2} = 32$), а двухполупериодного моста Гретца — $\sum_{\varphi=0}^{511}|\mathcal{S}_3(\varphi)| = 32\,768 = 2 \cdot 128^2$ ($\bar{I}_{\mathrm{Graetz}} = 64 = K_P$).
4.  **Диагонализация взаимной индуктивности на $O_2(3)$:** для любой катушки на вершине $v_0 \in O_2(3)$ сумма наводок от $10$ внеосевых катушек ($4$ под $+60^\circ$, $2$ ортогональные под $90^\circ$ и $4$ под $120^\circ$) тождественно зануляется: $4(+M_1 I) + 2 \cdot 0 + 4(-M_1 I) \equiv 0$.

## Доказательство (`Machine`): [Формальная верификация диагонализации 12 катушек и параболы мощности в Lean 4](../proofs/rotator-electrical-load-line-and-graetz-rectifier-lean4.md)

*Lean 4:* [`lean/MtCarrier/HardwarePhotovoltaics.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/HardwarePhotovoltaics.lean) · `laplace_demon_impossibility_and_geometric_maxwell_demon_operator`

## Доказательство (`Text`): [Вывод нагрузочной параболы 64^2 - (64 - k)^2, сумм выпрямителей и компенсации 12 катушек](../proofs/rotator-electrical-load-line-and-graetz-rectifier-text.md)

*Источник:* [`docs/ru/books/book3-engineering/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book3-engineering/ch02.md)

1.  При $0 \le k \le 128$ имеем $\mathcal{C}_3(k) = 128 - k$ и $\mathcal{S}_3(k) = k$, откуда $(128 - k)k = 128k - k^2 = 64^2 - (64 - k)^2 \le 4096$ с равенством при $k = 64$.
2.  При замене $\varphi \mapsto -\varphi \pmod{512}$ функция $\mathcal{C}_3$ чётна, а $\mathcal{S}_3$ нечётна, поэтому $\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\mathcal{S}_3(\varphi) = 0$; сдвиг на полупериод $256 = 384 - 128$ меняет знак $\mathcal{C}_3(\psi + 256) = -\mathcal{C}_3(\psi)$.
3.  На положительном полупериоде $\varphi \in [0, 256]$ треугольная волна $\mathcal{S}_3(\varphi) = 128 - |\varphi - 128|$ имеет сумму $128 + 2\sum_{m=1}^{127} m = 128 + 127 \cdot 128 = 128^2 = 16\,384$ ($16\,384 / 512 = 32$); учёт обоих полупериодов удваивает сумму до $32\,768$ ($32\,768 / 512 = 64$).
4.  Относительно выбранной пары антиподов $\pm v_0 \in O_2(3)$ остальные $10$ вершин разбиваются на $4$ ближайших соседа ($\cos\theta = +1/2$), $2$ экваториальных ($\cos\theta = 0$) и $4$ антисоседа ($\cos\theta = -1/2$), что зануляет перекрёстную индуктивность (`book3-engineering/ch02.md` и `HardwarePhotovoltaics.lean`).

## Следствия

- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
