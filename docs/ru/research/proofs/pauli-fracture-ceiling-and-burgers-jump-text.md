# Вывод предела Паули и скачка дислокации Бюргерса

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Предел разрушения Паули и скачок дислокации Бюргерса](../claims/pauli-fracture-ceiling-and-burgers-jump.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

При $d\varphi = 256 = \Phi_{\mathrm{Pauli}}$ имеем $S(256) = 0$, $U_{\mathrm{el}}(1, 256) = 256$, а сдвинутое евклидово деление на $512$ даёт $q_e(256) = \lfloor(256 + 255)/512\rfloor = 0$. На следующем тике $d\varphi = 257$ остаток заворачивается в отрицательную полуплоскость, и частное скачком увеличивается на единицу: $q_e(257) = +1$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
