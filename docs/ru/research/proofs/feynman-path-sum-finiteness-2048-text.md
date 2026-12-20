# Вывод конечности суммы по путям Фейнмана на Z/512Z

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Конечность суммы по путям Фейнмана на решётке без УФ-расходимостей](../claims/feynman-path-sum-finiteness-2048.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch08.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch08.md)

По теореме о квадратичных суммах Гаусса–Френеля на $\mathbb{Z}/4Q\mathbb{Z}$ ([26e](../claims/26e-discrete-fresnel-gauss-sums-and-parseval.md "")) при $Q = Q_\square = 128$ ($4Q = 512$) $512$ вычетов квадратичной параболы действия разбиваются на $240$ антиподальных пар со сдвигом $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md "")), которые попарно сокращаются, и $32$ стационарных вычета на биссектрисе $K_P = 64$, что даёт конечную целочисленную сумму $32 \cdot 64 = 2048$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
