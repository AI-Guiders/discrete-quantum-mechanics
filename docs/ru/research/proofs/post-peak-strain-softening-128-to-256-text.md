# Вывод пост-пикового разупрочнения на участке 128 < dphi < 256

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `condensed-matter` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Пост-пиковое разупрочнение на участке 128 < dphi < 256](../claims/post-peak-strain-softening-128-to-256.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`lean/MtCarrier/MechanicsElasticity.lean`](https://github.com/AI-Guiders/dqm-lean/blob/main/MtCarrier/MechanicsElasticity.lean)

На втором квадранте кольца $\mathbb{Z}/512\mathbb{Z}$ ($128 < d\varphi < 256$) кусочно-линейный ротатор с четвертью $Q_\square = 128$ задаёт $C(d\varphi) = 128 - d\varphi < 0$ и $S(d\varphi) = 256 - d\varphi$, что даёт убывание восстанавливающей силы с единичным отрицательным наклоном от $127$ (при $d\varphi = 129$) до $1$ (при $d\varphi = 255$).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
