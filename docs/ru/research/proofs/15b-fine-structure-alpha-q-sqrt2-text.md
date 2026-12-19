# Текстовое обоснование и статус анзаца alpha_fs в Q(sqrt(2))

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [15b. Алгебраическая формула α_fs ∈ Q(√2) и целая часть ⌊α_fs⁻¹⌋ = 137](../claims/15b-fine-structure-alpha-q-sqrt2.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/07-alpha.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/07-alpha.tex)

1. **Вынужденные аргументы:** $\hat M = 97$ доказано в [15a](../claims/15a-coulomb-force-channels-m97.md); $\kappa^2 = 1/2$ следует из геометрии $O_2(3)$; отсюда $d_{\mathrm{soft}} = (1 - \kappa^6)/\kappa^6 = 7$ (доля мягкой грани $U = d_{\mathrm{soft}}/(d_{\mathrm{soft}} + 1) = 7/8$) является точным равенством в $\mathbb{Q}$.
2. **Эпистемическая граница (статус анзаца):** как явно отмечено в `book/sources/chapters/07-alpha.tex`, конкретный вид дробно-рациональной функции от $(\hat M, \kappa, d_{\mathrm{soft}})$ является мотивированным анзацем разложения, а не единственно возможным выводом из локальной динамики; проверяется он численным согласием с CODATA-2022 ($+0{,}00007\ \mathrm{ppm}$) при отсутствии подгоночных параметров.
