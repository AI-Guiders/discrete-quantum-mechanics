# Доказательство через Mathlib в Lean 4 (CatalanBridge.lean)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [03. Физическое происхождение уравнения Каталана и единственность d = 3](../claims/03-catalan-equation.md)
    - **Вид доказательства:** `Machine`
    - **Прувер / верификатор:** `Lean 4 (Mathlib)`
    - **Файл:** [`lean/MathlibBridge/MathlibBridge/CatalanBridge.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MathlibBridge/MathlibBridge/CatalanBridge.lean)
    - **Теорема:** `catalan_pow_eq_iff, catalanLock_iff_three`

Во втором контуре (`lean/MathlibBridge/MathlibBridge/CatalanBridge.lean`) выполнена независимая проверка стандартной библиотекой `Mathlib`:

- `catalan_pow_eq_iff (d : Nat) : 1 + 2 ^ d = d * d ↔ d = 3` — перебор случаев $d < 6$ (`interval_cases d`) и индуктивная оценка `(k + 6)^2 < 1 + 2^(k + 6)` (`nlinarith`) для $d \ge 6$;
- `catalanLock_iff_three (d : Nat) : MtCarrier.CatalanLock d ↔ d = 3` — мост к определению первого контура `MtCarrier.CatalanLock`.
