# Точная группа поворотов зависит от записи регистра

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Claim` (`Proposition`) · **Домен:** `foundations` · **Сорт:** `M` · **Статус:** `stable` · **Порядок в DAG:** `159/187` · **Язык:** `ru-RU`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

## Предпосылки

- [Дискретный ротатор на кольце Z_4Q и целочисленные полярные координаты](../definitions/polar-rotator-zq.md)

## Утверждение

1.  **Декартова запись $Z = U + iV \in \mathbb{Z}_{512}[i]$.** Модуль $|z|^2 = U^2 + V^2$ сохраняют только умножения на единицы $\pm 1, \pm i$. Для любого другого множителя $\alpha$ существует $z$ с $|\alpha z|^2 \ne |z|^2$, поэтому там точная группа — $\mathbb{Z}_4$, а произвольный поворот реализуется лишь приближённо.
2.  **Полярная запись $(\mu, \varphi) \in \mathbb{Z}_{256} \times \mathbb{Z}_{512}$** (внутренние координаты регистра, [ротатор на $\mathbb{Z}/4Q\mathbb{Z}$](../definitions/polar-rotator-zq.md)): поворот есть сложение фаз по модулю $512$ и точен для всех $512$ значений — точная группа $\mathbb{Z}_{512}$.

*[DAG]: Ориентированный ациклический граф
*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
