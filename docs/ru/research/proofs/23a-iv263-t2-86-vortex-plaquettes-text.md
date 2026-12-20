# Подсчёт 86 вихревых плакетов из IV(3) = 263 на такте t = 2

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `cosmology` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Следствие: рождение 86 вихревых плакетов из сида IV(3) = 263 на такте t = 2](../claims/23a-iv263-t2-86-vortex-plaquettes.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`book/sources/chapters/08-invariant.tex`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/book/sources/chapters/08-invariant.tex)

При старте от единственного начального слова $\mathrm{IV}(3) = 263$ ([08c](../claims/08c-a15-iv263-seed.md "")) на тактах $t = 0, 1, 2$ детерминированного 3D-шага по [12a](../claims/12a-a10-flux-quantization.md "") на каждом плакете вычисляется целое число намотки $n_f = -(d_1 k)_f \in \mathbb{Z}$.


Прямой подсчёт ненулевых плакетов ($n_f \ne 0$) на такте $t = 2$ по трём координатным плоскостям даёт $26 = 2 N_\varphi$ в $xy$, $26 = 2 N_\varphi$ в $yz$ и $34 = 2 N_\varphi + |\triangle|$ в $xz$:


$$
26 + 26 + 34 = 86 = 6 \cdot 13 + 8 = |\square|\,N_\varphi + |\triangle|.
$$


В силу точной нильпотентности $d_2 d_1 = 0$ ([12a](../claims/12a-a10-flux-quantization.md "")) дивергенция $n_f$ на каждом элементарном кубе равна нулю.

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
