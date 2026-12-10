"""Sugerencias de ingredientes a partir de reglas de asociación."""

from warnings import warn


def recomendar(ingredientes, reglas, n=5):
    """Devuelve pares (ingrediente, lift máximo), ordenados por puntaje.

    Si la tabla incluye attrs["vocabulario"], lo usa para avisar sobre
    nombres desconocidos. Si falta, usa los ingredientes de las reglas.
    """
    disponibles = {" ".join(item.lower().split()) for item in ingredientes}
    disponibles.discard("")
    if not disponibles:
        return []
    singulares = {item.removesuffix("s") for item in disponibles}

    vocabulario = reglas.attrs.get("vocabulario")
    if vocabulario is None:
        vocabulario = set().union(*reglas["antecedents"], *reglas["consequents"])
    desconocidos = disponibles - vocabulario
    if desconocidos:
        warn("Ingredientes no reconocidos: " + ", ".join(sorted(desconocidos)),
             UserWarning, stacklevel=2)

    puntajes = {}
    for antecedente, consecuente, lift in reglas[
        ["antecedents", "consequents", "lift"]
    ].itertuples(index=False, name=None):
        if antecedente <= disponibles:
            for ingrediente in consecuente - disponibles:
                if ingrediente.removesuffix("s") not in singulares:
                    puntajes[ingrediente] = max(lift, puntajes.get(ingrediente, lift))

    return sorted(puntajes.items(), key=lambda par: (-par[1], par[0]))[:max(n, 0)]
