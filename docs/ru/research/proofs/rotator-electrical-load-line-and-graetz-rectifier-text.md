# Вывод нагрузочной параболы 64^2 - (64 - k)^2, сумм выпрямителей и компенсации 12 катушек

!!! info "Паспорт OKF / OSN"
    - **Тип:** `Proof` (`Proof`) · **Домен:** `electrodynamics` · **Сорт:** `M` · **Статус:** `stable` · **Язык:** `ru-RU`
    - **Доказывает:** [Нагрузочная прямая, реактивная ортогональность, выпрямитель Гретца и диагонализация 12 катушек на Z/512Z](../claims/rotator-electrical-load-line-and-graetz-rectifier.md)
    - **Вид доказательства:** `Text`
    - **Файл:** [`docs/ru/books/book3-engineering/ch02.md`](https://github.com/AI-Guiders/discrete-quantum-mechanics/blob/main/docs/ru/books/book3-engineering/ch02.md)

1.  При $0 \le k \le 128$ имеем $\mathcal{C}_3(k) = 128 - k$ и $\mathcal{S}_3(k) = k$, откуда $(128 - k)k = 128k - k^2 = 64^2 - (64 - k)^2 \le 4096$ с равенством при $k = 64$.
2.  При замене $\varphi \mapsto -\varphi \pmod{512}$ функция $\mathcal{C}_3$ чётна, а $\mathcal{S}_3$ нечётна, поэтому $\sum_{\varphi=0}^{511} \mathcal{C}_3(\varphi)\mathcal{S}_3(\varphi) = 0$; сдвиг на полупериод $256 = 384 - 128$ меняет знак $\mathcal{C}_3(\psi + 256) = -\mathcal{C}_3(\psi)$.
3.  На положительном полупериоде $\varphi \in [0, 256]$ треугольная волна $\mathcal{S}_3(\varphi) = 128 - |\varphi - 128|$ имеет сумму $128 + 2\sum_{m=1}^{127} m = 128 + 127 \cdot 128 = 128^2 = 16\,384$ ($16\,384 / 512 = 32$); учёт обоих полупериодов удваивает сумму до $32\,768$ ($32\,768 / 512 = 64$).
4.  Относительно выбранной пары антиподов $\pm v_0 \in O_2(3)$ остальные $10$ вершин разбиваются на $4$ ближайших соседа ($\cos\theta = +1/2$), $2$ экваториальных ($\cos\theta = 0$) и $4$ антисоседа ($\cos\theta = -1/2$), что зануляет перекрёстную индуктивность (`book3-engineering/ch02.md` и `HardwarePhotovoltaics.lean`).

*[OKF]: Open Knowledge Format
*[OSN]: Open Science Network
