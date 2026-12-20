# Куперовское 2e-спаривание и оболочечные замыкания сверхпроводников

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `99/120` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Подоболочки (s, p, d, f) и благородные газы из инвариантов O_2(3)](22a-periodic-shells-and-noble-gases.md)
- [Ядерные магические оболочки и остров стабильности N = 184](22b-nuclear-magic-shells-and-island-184.md)

1.  Для $2e$-ротатора куперовской пары на $\mathbb{Z}/512\mathbb{Z}$ продольная и поперечная проекции удовлетворяют:


$$
C_{2e}(0) = +128, \qquad C_{2e}(128) = -128, \qquad S_{2e}(128) = 0, \qquad C_{2e}(256) = +128, \qquad S_{2e}(256) = 0.
$$


2.  Суммарные заряды формульных единиц сверхпроводников и сплавов с памятью формы совпадают с инвариантами оболочек $O_2(3)$ и $9$-битного регистра:


$$
Z(\mathrm{TiNi}) = 50 = M_{\mathrm{magic}}^{(\mathrm{high})}(5), \quad
Z(\mathrm{MgB}_2) = 22 = Z(\mathrm{Ti}), \quad
Z(\mathrm{CuO}_2) = 45 = m \cdot d_{\mathrm{out}}(E), \quad
Z(\mathrm{CaCuO}_2) = 65 = K_P + \mu_{\mathrm{vac}}, \quad
Z(\mathrm{FeS}) = 42 = N_{\mathrm{shell}}(2).
$$

## Доказательство (`Machine`): [Формальная верификация куперовского спаривания и оболочек сверхпроводников в Lean 4](../proofs/cooper-pairing-superconductor-shells-lean4.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean) · `generative_materials_cooper_pairing_and_superconductor_shells_operator`

## Доказательство (`Text`): [Вывод куперовского 2e-спаривания и оболочечных замыканий сверхпроводников](../proofs/cooper-pairing-superconductor-shells-text.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean)

1.  Для $2e$-пары фазовый сдвиг удваивается ($2\,d\varphi$), поэтому $C_{2e}(d\varphi) = C(2\,d\varphi)$ и $S_{2e}(d\varphi) = S(2\,d\varphi)$: при $d\varphi = 128$ аргумент равен $256$ ($C=-128, S=0$), а при $d\varphi = 256$ аргумент равен $512 \equiv 0$ ($C=+128, S=0$).
2.  Прямое суммирование атомных номеров: $\mathrm{Ti}(22)+\mathrm{Ni}(28)=50$, $\mathrm{Mg}(12)+2\cdot\mathrm{B}(5)=22$, $\mathrm{Cu}(29)+2\cdot\mathrm{O}(8)=45$, $\mathrm{Ca}(20)+45=65$, $\mathrm{Fe}(26)+\mathrm{S}(16)=42 = N_{\mathrm{shell}}(2)$.
