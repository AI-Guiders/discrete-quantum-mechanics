# Доказательство квантования потока и дискретного закона Гаусса A10

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Теорема A10: целочисленное квантование потока и заряда](../claims/12a-a10-flux-quantization.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  **Расщепление кограницы $(d_0\varphi)_e$:** для каждого ориентированного ребра $e = (x \to y)$ сдвинутое евклидово деление $(d_0\varphi)_e = \varphi(y) - \varphi(x)$ на $512$ даёт:
   
       $$
       (d_0\varphi)_e = 512\,k_e + A_e, \qquad k_e = \left\lfloor \frac{(d_0\varphi)_e + 255}{512} \right\rfloor \in \mathbb{Z}, \qquad A_e \in (-256, +256],
       $$
   
       где при обратном обходе ребра полагаются $k_{-e} := -k_e$ и $A_{-e} := -A_e$ ([связность](../definitions/gauge-connection-m.md "")).
2.  **Точность $d_1 \circ d_0 = 0$ и квантование потока:** для любого ориентированного $4$-рёберного плакета $f$ с вершинами $(v_0, v_1, v_2, v_3)$ сумма разностей фаз телескопически сокращается:
   
       $$
       \bigl(d_1(d_0\varphi)\bigr)_f = (\varphi(v_1) - \varphi(v_0)) + (\varphi(v_2) - \varphi(v_1)) + (\varphi(v_3) - \varphi(v_2)) + (\varphi(v_0) - \varphi(v_3)) = 0.
       $$
   
       Подставляя $A_e = (d_0\varphi)_e - 512\,k_e$ в $(d_1 A)_f = \sum_{e \in \partial f} A_e$, получаем:
   
       $$
       B_f := (d_1 A)_f = \bigl(d_1(d_0\varphi)\bigr)_f - 512\,(d_1 k)_f = 512\,n_f, \qquad n_f := -(d_1 k)_f \in \mathbb{Z}.
       $$
   
       Поскольку $k_e \in \mathbb{Z}$, [число намотки](../definitions/winding-number-m.md "") $n_f$ принимает строго целые значения.
3.  **Дискретный закон Гаусса $d_2 B \equiv 0$:** на границе любого элементарного $3$-клеточного объёма (куба или $14$-гранной оболочки кубооктаэдра $8\triangle \cup 6\square$) каждое ребро $e$ инцидентно ровно двум смежным граням $f_+, f_-$ с противоположными ориентациями обхода ($+e$ и $-e$). В сумме $(d_2 B)_{\mathrm{cube}} = \sum_{f \in \partial\mathrm{cube}} (d_1 A)_f$ вклады каждого ребра $A_e + A_{-e} = A_e - A_e = 0$ попарно сокращаются, откуда $(d_2 B)_{\mathrm{cube}} = 512\operatorname{div}_{\mathrm{cube}} n_f \equiv 0$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
