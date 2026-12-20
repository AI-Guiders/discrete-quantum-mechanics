# Вычисление R_in, R_out, kappa = 1/sqrt(2) и eta_surf для O_2(3)

!!! info "OKF / OSN Passport"
    - **Type:** `Proof` (`Proof`) · **Domain:** `foundations` · **Sort:** `M` · **Status:** `stable` · **Language:** `ru-RU`
    - **Proves:** [Лемма: вписанная сфера, отношение kappa = 1/sqrt(2) и фактор поверхности O_2(3)](../claims/07b-cuboctahedron-spheres-and-surface.md)
    - **Proof kind:** `Text`
    - **File:** [`book/sources/chapters/06-si-sm.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/06-si-sm.tex)

1.  **Описанная сфера $R_{\mathrm{out}}$ и длина ребра $a$:** каждая из $12$ вершин $v \in O_2(3)$ является перестановкой координат $(\pm 1, \pm 1, 0)$, поэтому расстояние от центра $(0,0,0)$ до любой вершины равно $R_{\mathrm{out}} = \sqrt{1^2 + 1^2 + 0^2} = \sqrt{2}$. Расстояние между ближайшими вершинами, например $(1, 1, 0)$ и $(1, 0, 1)$, равно $a = \sqrt{0^2 + 1^2 + 1^2} = \sqrt{2}$.
2.  **Вписанная сфера $R_{\mathrm{in}}$ и отношение $\kappa$:**
   
   -  Каждая из $6$ квадратных граней лежит в одной из плоскостей $x_k = \pm 1$ ($k = 1, 2, 3$), поэтому расстояние от центра до квадратной грани равно $d_\square = 1$.
   -  Каждая из $8$ треугольных граней лежит в плоскости $\pm x_1 \pm x_2 \pm x_3 = 2$, поэтому расстояние от центра до треугольной грани равно $d_\triangle = 2/\sqrt{3} > 1$.
         Следовательно, максимальная сфера, вписанная в многогранник $O_2(3)$, касается квадратных граней и имеет радиус $R_{\mathrm{in}} = \min(d_\square, d_\triangle) = 1$, откуда $\kappa = R_{\mathrm{in}} / R_{\mathrm{out}} = 1/\sqrt{2}$.
3.  **Фактор поверхности $\eta_{\mathrm{surf}}$:** площадь вписанной сферы радиуса $R_{\mathrm{in}} = 1$ равна $4\pi R_{\mathrm{in}}^2 = 4\pi$. Полная площадь $6$ квадратов со стороной $a = \sqrt{2}$ и $8$ равносторонних треугольников со стороной $a = \sqrt{2}$ равна:
   
       $$
       A_{\mathrm{cuboct}} = 6\,a^2 + 8\,\frac{\sqrt{3}}{4}\,a^2 = 6 \cdot 2 + 2\sqrt{3} \cdot 2 = 4\,(3 + \sqrt{3}).
       $$
   
       Деление даёт:
   
       $$
       \eta_{\mathrm{surf}} = \frac{4\pi}{4\,(3 + \sqrt{3})} = \frac{\pi}{3 + \sqrt{3}} = \frac{(3 - \sqrt{3})\,\pi}{6}.
       $$

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
