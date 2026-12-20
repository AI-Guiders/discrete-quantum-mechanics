# Куперовский 2e-ротатор на фазовом кольце Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `92/136` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

Для $2e$-ротатора куперовской пары с удвоенной фазой на кольце $\mathbb{Z}/512\mathbb{Z}$ продольная и поперечная проекции удовлетворяют:


$$
C_{2e}(0) = +128, \qquad C_{2e}(128) = -128, \qquad S_{2e}(128) = 0, \qquad C_{2e}(256) = +128, \qquad S_{2e}(256) = 0.
$$

## Доказательство (`Machine`): [Формальная верификация куперовского 2e-ротатора в Lean 4](../proofs/cooper-pair-2e-rotator-lean4.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean) · `generative_materials_cooper_pairing_and_superconductor_shells_operator`

## Доказательство (`Text`): [Вывод куперовского 2e-ротатора на фазовом кольце Z/512Z](../proofs/cooper-pair-2e-rotator-text.md)

*Lean 4:* [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean)

Для $2e$-пары фазовый сдвиг удваивается ($2\,d\varphi$), поэтому $C_{2e}(d\varphi) = C(2\,d\varphi)$ и $S_{2e}(d\varphi) = S(2\,d\varphi)$: при $d\varphi = 0$ аргумент равен $0$ ($C=+128$), при $d\varphi = 128$ аргумент равен $256$ ($C=-128, S=0$), а при $d\varphi = 256$ аргумент равен $512 \equiv 0 \pmod{512}$ ($C=+128, S=0$).

*[DAG]: Ориентированный ациклический граф (Directed Acyclic Graph)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
