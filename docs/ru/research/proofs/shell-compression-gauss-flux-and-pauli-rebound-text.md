# Вывод телескопической формулы межсферных рёбер ГЦК, скачка G_FCC(0) - G_FCC(1) = 3 и стенки отскока Паули

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `nuclear-physics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Ряд сферического сжатия Гаусса–Грина, межсферная ёмкость ГЦК и стенка отскока Паули](../claims/shell-compression-gauss-flux-and-pauli-rebound.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch09.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch09.md)

1.  Суммирование $E(k-1 \leftrightarrow k) = 12(k^3 - (k-1)^3)$ по $k = 1,\dots,K$ телескопируется к $12(K^3 - 0^3) = 12 K^3$. Выделение первого члена $m = 1$ ($\Delta V_1 = 1^3 - 0^3 = 1$) из $G_{\mathrm{FCC}}^{(M+1)}(0) = \frac{3}{1} + \sum_{m=2}^{M+1}\frac{3}{m^3-(m-1)^3}$ даёт $3 + G_{\mathrm{FCC}}^{(M)}(1)$ при любом порядке усечения $M \ge 1$.
2.  Деление $256$ на $41$ с остатком даёт $256 = 6 \cdot 41 + 10$ ($0 \le 10 < 41$).
3.  Из определения кусочно-линейного ротатора на $\mathbb{Z}_{512}$ с $Q = 128$ получаем $(\mathcal{C}_3(41), \mathcal{S}_3(41)) = (87, 41)$, $(\mathcal{C}_3(128), \mathcal{S}_3(128)) = (0, 128)$ и $(\mathcal{C}_3(256), \mathcal{S}_3(256)) = (-128, 0)$, что останавливает дальнейшее радиальное сжатие сферы (`book1-monograph/ch09.md`, Теорема 9.2 и `NuclearShells.lean`).

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
