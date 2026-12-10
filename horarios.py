"""Detección de cruces en bloques de un mismo día, en formato HH:MM."""
import re
import argparse


def minutos(hora):
    if not re.fullmatch(r"(?:[01][0-9]|2[0-3]):[0-5][0-9]", hora):
        raise ValueError("Usa una hora válida en formato HH:MM.")
    horas, minutos_restantes = map(int, hora.split(":"))
    return 60 * horas + minutos_restantes


def hay_cruce(inicio_a, fin_a, inicio_b, fin_b):
    a, b, c, d = map(minutos, (inicio_a, fin_a, inicio_b, fin_b))
    if a >= b or c >= d:
        raise ValueError("Cada bloque debe terminar después de empezar.")
    return a < d and c < b


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("horas", nargs=4, metavar="HH:MM")
    try:
        print("Hay cruce" if hay_cruce(*parser.parse_args().horas) else "Sin cruce")
    except ValueError as error:
        parser.error(str(error))
