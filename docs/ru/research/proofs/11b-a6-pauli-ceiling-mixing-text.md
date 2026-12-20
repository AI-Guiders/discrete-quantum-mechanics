# Текстовое доказательство полупериода Паули A6 (256 тиков)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](../claims/11b-a6-pauli-ceiling-mixing.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  На циклическом кольце длины $512$ старший бит ($2^8 = 256$) задаёт границу направленного сдвига со знаком:
   
       $$
       |\Phi| \le \Phi_{\mathrm{Pauli}}(3) = 256.
       $$
2.  В связке с обратимым шагом Верле [10](../claims/10-symplectic-verlet-a13.md "") сверхпороговые сдвиги закручивают фазу по всему кольцу $\mathbb{Z}_{512}$, порождая обратимое фазовое перемешивание без потери информации.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
