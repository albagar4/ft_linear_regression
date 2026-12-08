# ft_linear_regression

El primer proyecto de la rama de IA en 42: un programa que **predice el precio de un coche a partir de sus kilómetros**. Por debajo es una regresión lineal entrenada con descenso de gradiente, hecha a mano en Python, sin librerías que hagan los cálculos por mí (matplotlib solo se usa para dibujar).

<p align="center">
  <img src="assets/plot.png" alt="Datos de los coches y la recta del modelo" width="600">
</p>

---

## 🚗 La idea

Tenemos 24 coches con sus kilómetros y su precio (`data/data.csv`). Si los pintas se ve enseguida: **cuantos más km, más barato**. El objetivo es encontrar la recta que mejor resume esa tendencia para poder estimar el precio de coches que no están en los datos.

Esa recta es:

$$\text{precio} = \theta_0 + \theta_1 \cdot \text{km}$$

- **θ0** → el precio de un coche con 0 km (donde la recta corta el eje vertical).
- **θ1** → cuánto cambia el precio por cada km. Sale negativo, porque los coches pierden valor.

> Todo el proyecto se reduce a encontrar esos dos números.

---

## 🧠 Los conceptos, explicados fácil

### Descenso de gradiente

Empezamos con θ0 = θ1 = 0, que es una recta plana que no acierta nada. Y en cada vuelta:

1. Predecimos el precio de todos los coches con la recta que tenemos.
2. Miramos cuánto nos equivocamos y **hacia qué lado**.
3. Movemos θ0 y θ1 un poquito en la dirección que reduce el error.

Es como bajar una montaña con niebla: no ves dónde está el valle, pero notas hacia dónde baja el suelo y das un paso hacia allí. Repites hasta llegar abajo.

Las fórmulas del subject para cada paso son:

$$tmp\theta_0 = lr \cdot \frac{1}{m} \sum (estimado - real)$$

$$tmp\theta_1 = lr \cdot \frac{1}{m} \sum (estimado - real) \cdot km$$

- **learning rate (`lr`)** → el tamaño del paso. Si es muy pequeño tarda una eternidad; si es demasiado grande te pasas del valle y el error crece en vez de bajar.
- Las dos thetas se actualizan **a la vez**, usando las mismas predicciones.

### Estandarización

Los km van por los 100.000 y los precios por los 1.000. Con escalas tan distintas el gradiente se vuelve loco y no converge. La solución es transformar los datos antes de entrenar:

$$x' = \frac{x - \text{media}}{\text{desviación}}$$

Así todo queda alrededor de 0 y en la misma escala, y el entrenamiento es rápido y estable.

**La trampa:** las thetas que salen están en "unidades estandarizadas", así que hay que devolverlas a km y euros. Las fórmulas que usamos para revertir la estandarización son:

$$\theta_1 = b \cdot \frac{\sigma_{precio}}{\sigma_{km}} \qquad \theta_0 = \mu_{precio} + a \cdot \sigma_{precio} - \theta_1 \cdot \mu_{km}$$

donde `a` y `b` son las thetas estandarizadas, `μ` la media y `σ` la desviación.

### ¿Cómo de bueno es el modelo? (bonus)

- **MAE** → el error medio en euros. Se lee tal cual: "de media me equivoco en X€".
- **R²** → compara mi recta con el modelo más tonto posible: el que siempre predice el precio medio. Un 1 es perfecto, un 0 es igual de malo que la media y un negativo es todavía peor.

---

## 📁 Estructura

```
├── train.py              # entrena y guarda las thetas en data/results.csv
├── predict.py            # pide unos km y estima el precio
├── plot.py               # bonus: los datos y la recta en un gráfico
├── precision.py          # bonus: R² y MAE
├── linear_regression/
│   ├── formulas.py       # las matemáticas: media, estandarizar, gradiente, métricas
│   ├── parsing.py        # leer y escribir los CSV
│   └── tools.py          # comprobaciones pequeñas
├── data/data.csv         # el dataset del subject
└── tests/                # mis tests
```

---

## ▶️ Cómo usarlo

Necesitas **Python 3.13**. Si tienes otra versión, cambia `PYTHON` al principio del `Makefile`.

```bash
make              # crea el entorno, instala matplotlib y entrena
make predict      # estima el precio de un coche
make plot         # bonus: gráfico con los datos y la recta
make precision    # bonus: R² y MAE
make clean        # borra las thetas guardadas
make fclean       # además borra el entorno virtual
```

También puedes entrenar con tus propios valores:

```bash
env/bin/python train.py <learning_rate> <iteraciones> <archivo.csv>
env/bin/python train.py 0.5 200 data/data.csv
```

Así se ve en la terminal:

```
$ make predict
Enter the car's mileage (km): 100000
Estimated price for 100000km: 6354.70€

$ make precision
R²: 0.73 (the model explains 73.30% of the price variation)
MAE: 557.84€ (average error per car)
```

---

## 🧪 Tests

Para el repo de GitHub he añadido una batería de 37 pruebas, por si te apetece trastear o te toca corregirlo:

```bash
make -C tests
```

- `tests/data/ok_*.csv` → archivos que tienen que entrenar bien (rectas perfectas, decimales, líneas vacías, saltos de línea de Windows...).
- `tests/data/err_*.csv` → archivos rotos que tienen que dar un error claro (header incorrecto, texto, `NaN`, negativos, columnas de más...).
- Además prueba `predict.py` con el modelo entrenado, sin entrenar, con entradas raras y con `results.csv` roto.
