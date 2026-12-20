# Несингулярное паулиевское ядро чёрной дыры и фактор сжатия 833

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `130/188` · **Язык:** `ru-RU`

## Предпосылки

- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

В предельном режиме плотности $\mu = K_P = 64$ на полуобороте Паули $\Delta\varphi = \Phi_{\mathrm{Pauli}} = 256$ на решётке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$:


1.  знаменатель импеданса ворот остаётся строго положительным и достигает защитного вакуумного пола:


$$
D_{\mathrm{shell}}(64, 256) = \varepsilon(3) = 8192 > 0;
$$


2.  отношение сжимаемости при нулевом фазовом сдвиге к минимальному полу равно точному целому фактору:


$$
\frac{D_{\mathrm{shell}}(64, 0)}{D_{\mathrm{shell}}(64, 256)} = 833 = 7^2 \cdot (13 + 4).
$$

## Доказательство (`Machine`): [Формальная верификация несингулярного паулиевского ядра чёрной дыры в Lean 4](../proofs/nonsingular-pauli-black-hole-core-lean4.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean) · `post_island_cavitated_hypernuclei_neutron_pasta_and_nonsingular_black_hole_core`

## Доказательство (`Text`): [Вывод несингулярного паулиевского ядра чёрной дыры](../proofs/nonsingular-pauli-black-hole-core-text.md)

*Lean 4:* [`lean/MtCarrier/NuclearShells.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/NuclearShells.lean)

При максимальной амплитуде $\mu = K_P = 64$ ($\mu^2 = 4096$) и $12$ соседях кубооктаэдра $O_2(3)$:


1.  на полуобороте Паули $\Delta\varphi = 256$ имеем $C(256) = -128$, сырая сумма отрицательна, и обрезка $\max(\cdot, \varepsilon(3))$ фиксирует $D_{\mathrm{shell}}(64, 256) = \varepsilon(3) = 8192 > 0$;
2.  при нулевом сдвиге $\Delta\varphi = 0$ имеем $C(0) = +128$, откуда $D_{\mathrm{shell}}(64, 0) = 8192 + 128 \cdot 4096 + 12 \cdot 128 \cdot 4096 = 8192 \cdot (1 + 64 + 768) = 8192 \cdot 833$, что даёт отношение $833 = 49 \cdot 17$.

## Следствия

- [Полное квантование фазового пространства и всех наблюдаемых в сорте M](complete-quantization-phase-space-and-observables.md)
- [Релятивистский предел вырождения, масштаб Чандрасекара и остановка коллапса на потолке A7](relativistic-degeneracy-and-chandrasekhar-limit.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)
- [Общая теория относительности (уравнения Эйнштейна)](../theories/general-relativity.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
