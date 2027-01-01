# Вывод самоподобия ячеек Вороного и размерности Хаусдорфа D_H = 3

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `lattice-geometry` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Самоподобие ячеек Вороного на ГЦК и целая размерность Хаусдорфа D_H = 3](../claims/voronoi-self-similarity-and-hausdorff-dimension.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book1-monograph/ch04.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book1-monograph/ch04.md)

1.  **Масштабирование объёма ячейки Вороного:** на трёхмерной ГЦК-решётке $\Lambda_{\mathrm{FCC}}$ элементарная ячейка Вигнера–Зейтца (ромбододекаэдр) с шагом $dh$ имеет объём $V_1 = \kappa\,dh^3$ ($\kappa = 1/\sqrt{2}$). При огрублении в $K$ раз по каждой оси макро-ячейка масштаба $K\,dh$ имеет объём:
    $$V_K = \kappa\,(K\,dh)^3 = K^3\,(\kappa\,dh^3) = K^3\,V_1.$$

2.  **Точная мультипликативность упаковки:** число элементарных ячеек в макро-ячейке этажа $K$ равно $N_{\mathrm{pack}}(3, K) = V_K / V_1 = K^3$. Для последовательных масштабирований $K_1, K_2$:
    $$N_{\mathrm{pack}}(3, K_1 K_2) = (K_1 K_2)^3 = K_1^3 K_2^3 = N_{\mathrm{pack}}(3, K_1)\,N_{\mathrm{pack}}(3, K_2).$$

3.  **Размерность Хаусдорфа:** для любого $K > 1$ логарифмическое отношение даёт точную объёмную размерность:
    $$D_H^{(\mathrm{bulk})} = \frac{\ln N_{\mathrm{pack}}(3, K)}{\ln K} = \frac{\ln(K^3)}{\ln K} = \frac{3\ln K}{\ln K} = 3.$$

*[FCC]: Гранецентрированная кубическая решётка (Face-Centered Cubic)
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
*[ГЦК]: Гранецентрированная кубическая решётка
