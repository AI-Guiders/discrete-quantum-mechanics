# Доказательство вакуумного пола A5 (mu >= 1)

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `quantum-dynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Теорема A5: вакуумный пол mu >= 1 и невырожденность кольца](../claims/09a-a5-vacuum-floor.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

1.  Для произвольной фазы $\varphi \in \mathbb{Z}_{512}$ и целочисленной амплитуды $\mu \in \mathbb{Z}_{\ge 0}$ вектор проекций состояния на квадратной грани $O_2(3)$ равен $\bigl(\mu\,C(\varphi),\; \mu\,S(\varphi)\bigr)$.
2.  По лемме [04c](../claims/04c-square-face-l1-identity.md "") выполняется точное $\ell_1$-тождество $|C(\varphi)| + |S(\varphi)| = 128$, поэтому $\ell_1$-норма вектора грани не зависит от фазы $\varphi$ и равна:
   
       $$
       \bigl\|\bigl(\mu\,C(\varphi),\; \mu\,S(\varphi)\bigr)\bigr\|_1 = \mu\,\bigl(|C(\varphi)| + |S(\varphi)|\bigr) = 128\,\mu.
       $$
3.  При $\mu \in \mathbb{Z}_{\ge 0}$ величина $128\,\mu$ отлична от нуля тогда и только тогда, когда $\mu \ge 1$. Тем самым ни одна из $512$ фаз кольца не схлопывается в ноль именно при условии вакуумного пола $\mu \ge 1$.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
