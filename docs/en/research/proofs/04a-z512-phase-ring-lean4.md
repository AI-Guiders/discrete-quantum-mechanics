# Формальное доказательство канонических констант Z_512 в Lean 4 (Spec.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [04a. Девятибитный регистр Z_512 и три его разложения](../claims/04a-z512-phase-ring.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Теорема:** `canonical_d3_constants`

В `lean/MtCarrier/Spec.lean` теорема `canonical_d3_constants (d : Nat)` по цепному закону `CatalanLaw` фиксирует точные значения параметров $9$-битного регистра: `modBits = 9`, `nRing = 512`, `phiPauli = 256`, `qSquare = 128` и `kP = 64`.
