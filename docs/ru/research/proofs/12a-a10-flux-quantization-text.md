# Текстовое доказательство квантования потока и закона Гаусса A10

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [12a. Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1. Целочисленное деление с остатком на $512$ расщепляет кограницу фазы на [связность](../definitions/gauge-connection-m.md) $A_e \in \mathbb{Z}_{512}$ и целое [число намотки](../definitions/winding-number-m.md) $k_e, n_f \in \mathbb{Z}$:

    $$
    (d_0 \varphi)_e = 512\,k_e + A_e, \qquad (d_1 A)_f = 512\,n_f, \qquad \operatorname{div}_{\mathrm{cube}} n_f = 0.
    $$

2. В силу нильпотентности $D_2 D_1 = 0$ ([01](../claims/01-no-external-observer.md)) дивергенция $n_f$ тождественно равна нулю, фиксируя квантование и сохранение топологического заряда.
