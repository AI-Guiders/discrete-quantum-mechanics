# Формальное доказательство канонических констант Z_512 в Lean 4 (Spec.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [04a. Девятибитный регистр Z_512 и три его разложения](../claims/04a-z512-phase-ring.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4`
    - **Файл:** [`lean/MtCarrier/Spec.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/Spec.lean)
    - **Теорема:** `canonical_d3_constants`

В `Spec.lean` (строки 237–250) теорема `canonical_d3_constants (d : Nat)` доказывает для произвольного `d : Nat` эквивалентность `CatalanLaw` с системой операторных тождеств:

- `modBits d = d * d`
- `nRing d = dInSquare * qSquare d`
- `nRing d = 2 * phiPauli d`
- `2 ^ (nNeighbors d) = (kP d) ^ 2`
- `epsDenom d = kP d * qSquare d`

В сочетании с `eq_three_of_catalan_lock : CatalanLock d → d = 3` (строка 253) при `d = 3` это даёт `modBits 3 = 9`, `nRing 3 = 512`, `phiPauli 3 = 256`, `qSquare 3 = 128`, `kP 3 = 64` (конструктивно, без `Classical.choice` и `sorryAx`).
