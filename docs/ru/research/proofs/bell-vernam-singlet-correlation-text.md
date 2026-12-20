# Вывод синглетной корреляции Белла–Вернама на Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Синглетная корреляция Белла–Вернама на кольце Z/512Z](../claims/bell-vernam-singlet-correlation.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

1.  Прямое вычитание фаз двух узлов синглетной пары с общим ключом $\varphi_{\mathrm{key}}$ и полупериодом $\Phi_{\mathrm{Pauli}} = 256$ тождественно сокращает $\varphi_{\mathrm{key}}$: $(\varphi_{\mathrm{key}} + 256 - \theta_B) - (\varphi_{\mathrm{key}} - \theta_A) = 256 + (\theta_A - \theta_B)$.
2.  На кольце $\mathbb{Z}/512\mathbb{Z}$ сдвиг аргумента кусочно-линейного косинуса $C(\delta)$ на полупериод $256$ инвертирует его знак во всех $512$ точках: $C(256 + \delta) = -C(\delta)$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
