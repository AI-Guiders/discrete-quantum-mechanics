# Вывод телескопирования синдромов Паули–Вернама и компенсации джиттера каскада

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Синдромная телепортация на синглете Паули, бескоординатная ФАПЧ и компенсация джиттера каскада](../claims/pauli-singlet-syndrome-teleportation-and-pll-jitter-cancellation.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book3-engineering/ch09.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book3-engineering/ch09.md)

1.  В кольце $\mathbb{Z}/512\mathbb{Z}$ маскирующий одноразовый ключ $a + 256$ сокращается в сумме $(a + 256) + (\psi_{\mathrm{src}} - a - 256) = \psi_{\mathrm{src}}$ (для цепочки промежуточных ретрансляторов $r_1, r_2$ телескопическая сумма $(r_2 + P) + (r_1 - r_2) + (a - r_1) + (\psi_{\mathrm{src}} - a - P) \equiv \psi_{\mathrm{src}}$ также не раскрывает $\psi_{\mathrm{src}}$ ни в одном промежуточном узле). Обмен $(\mu_{\mathrm{src}}, 1) \mapsto (1, \mu_{\mathrm{src}})$ сохраняет $\mu_A^2 + \mu_B^2$ и исключает дублирование состояния.
2.  По индукции вдоль списка задержек $J = [j_1, \dots, j_m]$ имеем $(\varphi_{\mathrm{target}} - \sum J) + \sum J \equiv \varphi_{\mathrm{target}}$ и $(\varphi_{\mathrm{atom}} + \Delta\varphi_{\mathrm{mode}}) - \varphi_{\mathrm{atom}} \equiv \Delta\varphi_{\mathrm{mode}}$ (`book3-engineering/ch09.md`, `HardwarePhotovoltaics.lean` и `ReversibleComputing.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
