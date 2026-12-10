# ¿Qué hay en la olla? — Proyecto final de Inteligencia Artificial

Equipo de ciencia de datos de **Olla Inteligente**: clasificador de recetas (árboles de decisión),
perfiles de recetas (K-means) y recomendador de ingredientes (reglas de asociación) sobre el
dataset Food.com Recipes and Interactions.

**Entrega y sustentación: 15 de diciembre de 2026.**

## Equipo
- Pablo Nicolás Marín (@Slylem0)
- Kevin Steven Rico Gonzalez (@Kesrigo01)

## Datos
Descarga desde Kaggle *Food.com Recipes and Interactions* (Shuyang Li) y deja en `data/`:
- `data/RAW_recipes.csv`
- `data/RAW_interactions.csv`

Los CSV **no se suben** al repositorio (están en `.gitignore`).

## Entorno
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```
Librerías permitidas: pandas, numpy, scikit-learn, mlxtend, matplotlib, seaborn. Cualquier otra se consulta antes con el profesor.

## Estructura
```
data/        CSV de Kaggle (no versionados)
notebooks/   un notebook por parte mientras trabajamos en paralelo
src/         código compartido (carga y limpieza)
informe/     informe ejecutivo (PDF, máx. 6 páginas)
```

## Cómo trabajamos
1. La Parte 0 deja `src/prep.py` con `cargar_recetas()` para que todos partan de los mismos datos limpios.
2. Cada parte vive en su notebook (`notebooks/01_arboles.ipynb`, etc.) para no pisarnos.
3. Al final se integran en `proyecto_final.ipynb`, que debe correr de principio a fin (si no, -20 %).
4. Semilla fija en todo: `RANDOM_STATE = 42`.
5. Una rama por issue y Pull Request hacia `main`; el otro revisa antes de mergear.

## Uso de IA
Si usamos herramientas de IA hay que declararlo en el informe (para qué se usaron). Cualquiera de los dos debe poder explicar cualquier parte del código.
