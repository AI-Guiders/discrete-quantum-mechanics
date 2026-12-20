# Вывод куперовского 2e-спаривания и оболочечных замыканий сверхпроводников

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Куперовское 2e-спаривание и оболочечные замыкания сверхпроводников](../claims/cooper-pairing-superconductor-shells.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/SuperconductorBioCad.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/SuperconductorBioCad.lean)

1.  Для $2e$-пары фазовый сдвиг удваивается ($2\,d\varphi$), поэтому $C_{2e}(d\varphi) = C(2\,d\varphi)$ и $S_{2e}(d\varphi) = S(2\,d\varphi)$: при $d\varphi = 128$ аргумент равен $256$ ($C=-128, S=0$), а при $d\varphi = 256$ аргумент равен $512 \equiv 0$ ($C=+128, S=0$).
2.  Прямое суммирование атомных номеров: $\mathrm{Ti}(22)+\mathrm{Ni}(28)=50$, $\mathrm{Mg}(12)+2\cdot\mathrm{B}(5)=22$, $\mathrm{Cu}(29)+2\cdot\mathrm{O}(8)=45$, $\mathrm{Ca}(20)+45=65$, $\mathrm{Fe}(26)+\mathrm{S}(16)=42 = N_{\mathrm{shell}}(2)$.
