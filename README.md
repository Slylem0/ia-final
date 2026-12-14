# ¿Qué hay en la olla?

Proyecto final de Inteligencia Artificial, Universidad del Valle, 2026-2.

Somos el equipo de datos de Olla Inteligente, una app que ayuda a decidir qué cocinar. Con 229.265
recetas de Food.com construimos tres funcionalidades, una por técnica del curso:

| Funcionalidad | Técnica | Resultado |
|---|---|---|
| Clasificador automático: ¿es postre? | Árbol de decisión | Encuentra 78 de cada 100 postres solo con nutrición, complejidad e ingredientes |
| Perfiles de recetas | K-means | Seis familias para la sección «Explorar», de *Guarniciones al Vuelo* a *Banquete Contundente* |
| Recomendador «¿te falta algo?» | Reglas de asociación | Sugiere ingredientes que aparecen juntos más de lo normal, por ejemplo aceite de sésamo → salsa de soya (14,6 veces) |

También están los dos retos: el clasificador de cocina (italiana, mexicana, asiática, india y griega) y la
comparación de reglas entre la cocina italiana y la mexicana.

## Equipo

- Pablo Nicolás Marín González (2459440)
- Kevin Steven Rico González (2411024)

## Entregables

- [`proyecto_final.ipynb`](proyecto_final.ipynb): el notebook completo, de la limpieza a la demo.
- [`informe/informe.pdf`](informe/informe.pdf): informe ejecutivo para el equipo de producto (5 páginas).

## Cómo correrlo

1. Descarga [Food.com Recipes and Interactions](https://www.kaggle.com/datasets/shuyangli94/food-com-recipes-and-user-interactions)
   y deja estos dos archivos en `data/`:
   - `data/RAW_recipes.csv`
   - `data/RAW_interactions.csv`

   Los CSV no están en el repositorio.
2. Instala el entorno (Python 3.12):
   ```bash
   python -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   ```
3. Abre `proyecto_final.ipynb` desde la raíz del repositorio y ejecuta todo. Tarda unos 12 minutos, la
   mayor parte en la búsqueda de hiperparámetros del árbol. La primera carga guarda los datos limpios en
   `data/recetas_limpias.pkl` y las siguientes tardan menos.

Todo lo aleatorio usa `random_state=42`.

## Demo del recomendador

Al final del notebook está la celda **Demo**. Cambia la lista y ejecuta solo esa celda:

```python
ingredientes_demo = ["sesame oil", "fresh ginger"]
```

Devuelve hasta cinco ingredientes con su puntaje (el lift más alto entre las reglas que se activan).
No sugiere lo que ya está en la lista, ni su singular o plural, y avisa si algún ingrediente no aparece
en las reglas. Los nombres van en inglés, como en Food.com.

## Estructura

```
proyecto_final.ipynb   notebook de entrega
notebooks/             un notebook por parte, tal como se desarrolló
  00_exploracion       Parte 0: limpieza y exploración
  01_arboles           Parte 1: ¿es postre?
  01b_cocinas          Parte 1, reto: cocina de la receta
  02_kmeans            Parte 2: familias de recetas
  03_reglas            Parte 3: reglas, recomendador y reto por cocina
src/
  prep.py              carga y limpieza: cargar_recetas(), cargar_ratings()
  recomendador.py      recomendar(ingredientes, reglas, n=5)
informe/               informe en LaTeX (se compila con: tectonic informe.tex)
data/                  CSV de Kaggle, sin versionar
```

## Datos

Shuyang Li, *Food.com Recipes and Interactions*, Kaggle. Recolectado para Majumder et al., «Generating
Personalized Recipes from Historical User Preferences», EMNLP 2019.
