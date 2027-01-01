---
type: Proof
title: "Вывод самоподобия ячеек Вороного и размерности Хаусдорфа D_H = 3"
description: "Пошаговый вывод мультипликативности числа ячеек N_pack(3, K) = K^3 в ромбододекаэдре Вигнера–Зейтца на ГЦК и размерности Хаусдорфа D_H = 3."
status: stable
tags: [proof, text-proof, lattice-geometry, voronoi, hausdorff-dimension, dqm]
domain: lattice-geometry
sort: M
osn_kind: Proof
kind: Text
proves: "claims/voronoi-self-similarity-and-hausdorff-dimension.md"
file: "docs/ru/books/book1-monograph/ch04.md"
language: ru-RU
generated:
  by: opencode/gemini-helium
  at: "2027-01-01T16:10:00Z"
---

1. **Масштабирование объёма ячейки Вороного:** на трёхмерной ГЦК-решётке $\Lambda_{\mathrm{FCC}}$ элементарная ячейка Вигнера–Зейтца (ромбододекаэдр) с шагом $dh$ имеет объём $V_1 = \kappa\,dh^3$ ($\kappa = 1/\sqrt{2}$). При огрублении в $K$ раз по каждой оси макро-ячейка масштаба $K\,dh$ имеет объём:
   $$V_K = \kappa\,(K\,dh)^3 = K^3\,(\kappa\,dh^3) = K^3\,V_1.$$
2. **Точная мультипликативность упаковки:** число элементарных ячеек в макро-ячейке этажа $K$ равно $N_{\mathrm{pack}}(3, K) = V_K / V_1 = K^3$. Для последовательных масштабирований $K_1, K_2$:
   $$N_{\mathrm{pack}}(3, K_1 K_2) = (K_1 K_2)^3 = K_1^3 K_2^3 = N_{\mathrm{pack}}(3, K_1)\,N_{\mathrm{pack}}(3, K_2).$$
3. **Размерность Хаусдорфа:** для любого $K > 1$ логарифмическое отношение даёт точную объёмную размерность:
   $$D_H^{(\mathrm{bulk})} = \frac{\ln N_{\mathrm{pack}}(3, K)}{\ln K} = \frac{\ln(K^3)}{\ln K} = \frac{3\ln K}{\ln K} = 3.$$
