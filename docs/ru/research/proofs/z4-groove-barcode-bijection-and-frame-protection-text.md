# Конечная проверка инверсии grooveReadOp(grooveSynthOp(b)) = b и отсутствия внефазового (2, 0, 3)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `genetics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Биективность четырёхслотового оператора чтения-синтеза на Z_4 и защита стыков кодонов от внефазового старта](../claims/z4-groove-barcode-bijection-and-frame-protection.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MendeleevPeriodicTable.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MendeleevPeriodicTable.lean)

1.  Четыре образа $\mathrm{grooveSynthOp}(3, b) \in \{3, 19, 15, 2\} \subset \{0, \dots, 20\}$ попарно различны, поэтому индикаторная сумма `grooveReadOp` восстанавливает $b$ на всех $b \in \{0, 1, 2, 3\}$.
2.  Старт-триплет в $\mathbb{Z}_4^3$ имеет вид $(2, 0, 3)$. Для появления $(2, 0, 3)$ при сдвиге $+1$ $(b_2, b_3, b_4) = (2, 0, 3)$ требуется $b_3 = 0$, а при сдвиге $+2$ $(b_3, b_4, b_5) = (2, 0, 3)$ требуется $b_3 = 2$. Поскольку в каноническом наборе из $20$ триплетов выполнено $b_3 \in \{1, 3\}$ ($b_3 \bmod 2 = 1$), оба условия невозможны ни на одной из $20 \times 20 = 400$ пар (`OntogenyMutagenesis.lean` и `MendeleevPeriodicTable.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
