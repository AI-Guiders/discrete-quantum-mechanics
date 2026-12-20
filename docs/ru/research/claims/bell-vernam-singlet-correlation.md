# Синглетная корреляция Белла–Вернама на кольце Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Theorem`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `86/187` · **Язык:** `ru-RU`

## Предпосылки

- [Лемма: l_1-тождество квадратной грани |C(A)| + |S(A)| = 128](04c-square-face-l1-identity.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

На фазовом кольце $\mathbb{Z}/512\mathbb{Z}$ с полупериодом Паули $\Phi_{\mathrm{Pauli}} = 256$:


1.  для произвольного общего ключа $\varphi_{\mathrm{key}}$ и углов анализаторов $\theta_A, \theta_B$ разность фаз сокращает ключ:


$$
(\varphi_{\mathrm{key}} + 256 - \theta_B) - (\varphi_{\mathrm{key}} - \theta_A) = 256 + (\theta_A - \theta_B);
$$


2.  сдвиг на полуоборот Паули меняет знак продольной проекции во всех точках кольца:


$$
\forall \delta \in \mathbb{Z}/512\mathbb{Z}: \quad C(256 + \delta) = -C(\delta).
$$

## Доказательство (`Machine`): [Формальная верификация синглетной корреляции Белла–Вернама в Lean 4](../proofs/bell-vernam-singlet-correlation-lean4.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean) · `bell_vernam_key_cancellation_and_antiparallel_singlet_correlation`

## Доказательство (`Text`): [Вывод синглетной корреляции Белла–Вернама на Z/512Z](../proofs/bell-vernam-singlet-correlation-text.md)

*Lean 4:* [`lean/MtCarrier/ChemicalBonding.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/ChemicalBonding.lean)

1.  Прямое вычитание фаз двух узлов синглетной пары с общим ключом $\varphi_{\mathrm{key}}$ и полупериодом $\Phi_{\mathrm{Pauli}} = 256$ тождественно сокращает $\varphi_{\mathrm{key}}$: $(\varphi_{\mathrm{key}} + 256 - \theta_B) - (\varphi_{\mathrm{key}} - \theta_A) = 256 + (\theta_A - \theta_B)$.
2.  На кольце $\mathbb{Z}/512\mathbb{Z}$ сдвиг аргумента кусочно-линейного косинуса $C(\delta)$ на полупериод $256$ инвертирует его знак во всех $512$ точках: $C(256 + \delta) = -C(\delta)$.

## Следствия

- [Синдромная телепортация на синглете Паули, бескоординатная ФАПЧ и компенсация джиттера каскада](pauli-singlet-syndrome-teleportation-and-pll-jitter-cancellation.md)

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
