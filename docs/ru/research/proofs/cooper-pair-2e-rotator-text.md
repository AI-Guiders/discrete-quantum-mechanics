# Вывод куперовского 2e-ротатора на фазовом кольце Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Куперовский 2e-ротатор на фазовом кольце Z/512Z](../claims/cooper-pair-2e-rotator.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean)

Для $2e$-пары фазовый сдвиг удваивается ($2\,d\varphi$), поэтому $C_{2e}(d\varphi) = C(2\,d\varphi)$ и $S_{2e}(d\varphi) = S(2\,d\varphi)$: при $d\varphi = 0$ аргумент равен $0$ ($C=+128$), при $d\varphi = 128$ аргумент равен $256$ ($C=-128, S=0$), а при $d\varphi = 256$ аргумент равен $512 \equiv 0 \pmod{512}$ ($C=+128, S=0$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
