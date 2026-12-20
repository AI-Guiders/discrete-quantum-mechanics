# Конечность суммы по путям Фейнмана на решётке без УФ-расходимостей

!!! info "OKF / OSN Passport"
    - **Type:** `Claim` (`Theorem`) · **Domain:** `quantum-dynamics` · **Sort:** `M` · **Status:** `stable` · **DAG order:** `106/188` · **Language:** `ru-RU`

## Prerequisites

- [Квадратичные суммы Гаусса на Z_4Q, равенство Парсеваля и интегралы Френеля](26e-discrete-fresnel-gauss-sums-and-parseval.md)
- [Теорема A6: полупериод насыщения 256 и фазовое перемешивание](11b-a6-pauli-ceiling-mixing.md)

Сумма амплитуд переходов по причинным светоподобным путям за $N$ тактов на решётке $O_2(3) \times \mathbb{Z}/512\mathbb{Z}$ строго конечна без ультрафиолетовых расходимостей: на квадратичной параболе действия из $512$ вычетов кольца ровно $480$ осциллирующих вычетов попарно аннигилируют за счёт полупериодного сдвига $\Phi_{\mathrm{Pauli}} = 256$, а $32$ стационарные траектории на биссектрисе $K_P = 64$ дают конечную целочисленную сумму Френеля:


$$
\sum_{\varphi \in \mathbb{Z}/512\mathbb{Z}} \chi_{\mathrm{quad}}(\varphi) = 32 \cdot 64 = 2048.
$$

## Proof (`Text`): [Вывод конечности суммы по путям Фейнмана на Z/512Z](../proofs/feynman-path-sum-finiteness-2048-text.md)

*Source:* [`docs/ru/books/book1-monograph/ch08.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch08.md)

По теореме о квадратичных суммах Гаусса–Френеля на $\mathbb{Z}/4Q\mathbb{Z}$ ([26e](../claims/26e-discrete-fresnel-gauss-sums-and-parseval.md "")) при $Q = Q_\square = 128$ ($4Q = 512$) $512$ вычетов квадратичной параболы действия разбиваются на $240$ антиподальных пар со сдвигом $\Phi_{\mathrm{Pauli}} = 256$ ([11b](../claims/11b-a6-pauli-ceiling-mixing.md "")), которые попарно сокращаются, и $32$ стационарных вычета на биссектрисе $K_P = 64$, что даёт конечную целочисленную сумму $32 \cdot 64 = 2048$.

## Dependents

- [Квантовая теория поля и Стандартная модель (КТП / QFT)](../theories/quantum-field-theory.md)

*[DAG]: Directed Acyclic Graph
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
