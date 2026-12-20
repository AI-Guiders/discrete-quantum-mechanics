# Киральный фазовый храповик целочисленного округления и контраст просветления барьера (25, 587, 833)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `91/189` · **Язык:** `ru-RU`
    - **Wikidata / Справочники:** [Броуновский храповик (`Q1777915`)](https://www.wikidata.org/wiki/Q1777915)

## Предпосылки

- [Теорема A7: потолок плотности четверть-диска rho_q <= 4096](11a-a7-density-ceiling.md)
- [Теорема A8: порог дискретности 41 и мёртвая зона Гейзенберга](11c-a8-heisenberg-deadband-41.md)
- [Когерентное схлопывание барьера реакции на угле A_coh = 139](22e-coherent-barrier-collapse-139.md)
- [Теорема A10: целочисленное квантование потока и заряда](12a-a10-flux-quantization.md)

1.  **Киральный фазовый храповик на доменной стенке:** для любого положительного знаменателя импеданса $D > 0$ и некратного нечётного привода $u \not\equiv 0 \pmod D$ асимметрия целочисленного деления с округлением вниз порождает одношаговый направленный дрейф за симметричный знакопеременный полупериод $(+u, -u)$:


$$
\left\lfloor \frac{+u}{D} \right\rfloor + \left\lfloor \frac{-u}{D} \right\rfloor = q + (-q - 1) = -1,
$$


накапливающий макроскопический топологический поток плакетов $B_f = (d_1 A)_f = 512\,n_f$ ([квантование потока](12a-a10-flux-quantization.md "")).


2.  **Контраст параметрического просветления барьера на $O_2(3)$:** между некогерентным тепловым режимом на пороге $41$ ($D_{\mathrm{thermal}}(\mu) = 1172\,\mu^2 + 8192$), синфазным стазисом ($D_{\max}(\mu) = 1664\,\mu^2 + 8192$) и когерентным противофазным сбросом до пола $\varepsilon(3) = 8192$ ([схлопывание на 139](22e-coherent-barrier-collapse-139.md "")) коэффициенты ослабления импеданса равны:


$$
\left\lfloor \frac{D_{\mathrm{thermal}}(13)}{\varepsilon(3)} \right\rfloor = \left\lfloor \frac{206\,260}{8192} \right\rfloor = 25, \qquad
\frac{D_{\mathrm{thermal}}(64)}{\varepsilon(3)} = \frac{4\,808\,704}{8192} = 587, \qquad
\frac{D_{\max}(64)}{\varepsilon(3)} = \frac{6\,823\,936}{8192} = 833.
$$

## Доказательство (`Text`): [Вывод тождества храповика floor(+u/D) + floor(-u/D) = -1 и отношений импеданса 25, 587, 833](../proofs/chiral-floor-phase-ratchet-and-plaquette-accumulator-text.md)

*Источник:* [`docs/ru/books/book3-engineering/ch06.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book3-engineering/ch06.md)

1.  Пусть $u = q D + r$ при $0 < r < D$. Тогда $\lfloor u/D \rfloor = q$, а $-u = (-q - 1)D + (D - r)$ с остатком $0 < D - r < D$, откуда $\lfloor -u/D \rfloor = -q - 1$ и сумма за два полутакта тождественно равна $-1$.
2.  При однородном сдвиге $41$ имеем $\mathcal{C}_3(41) = 128 - 41 = 87$, поэтому $D_{\mathrm{thermal}}(\mu) = 12 \cdot 87\,\mu^2 + 128\,\mu^2 + 8192 = 1172\,\mu^2 + 8192$: при $\mu = 13$ получаем $1172 \cdot 169 + 8192 = 206\,260$ ($\lfloor 206\,260 / 8192 \rfloor = 25$), при $\mu = 64$ — $1172 \cdot 4096 + 8192 = 4\,808\,704 = 587 \cdot 8192$.
3.  В синфазном пределе $\Delta\varphi = 0$ имеем $\mathcal{C}_3(0) = 128$, откуда $D_{\max}(64) = (12 \cdot 128 + 128)\cdot 64^2 + 8192 = 13 \cdot 128 \cdot 4096 + 8192 = 832 \cdot 8192 + 8192 = 833 \cdot 8192 = 6\,823\,936$ (`book3-engineering/ch05.md`–`ch06.md` и `ReversibleComputing.lean`).

## Следствия

- [Синдромная телепортация на синглете Паули, бескоординатная ФАПЧ и компенсация джиттера каскада](pauli-singlet-syndrome-teleportation-and-pll-jitter-cancellation.md)
- [Discrete Quantum Mechanics (DQM): Единое естествознание](../theories/dqm.md)

*[DAG]: Ориентированный ациклический граф
*[DQM]: Дискретная квантовая механика (Discrete Quantum Mechanics)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
