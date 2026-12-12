# -*- coding: utf-8 -*-
# Ajustes del complemento guardados en la configuración de NVDA
# Copyright (C) 2024 Jesús Pavón Abián <galorasd@gmail.com>
# This file is covered by the GNU General Public License.

import config

SECCION = "gestorDePomodoros"

# clave: (valor por defecto, mínimo, máximo). Las duraciones van en minutos.
AJUSTES = {
    "duracionCiclo": (25, 1, 180),
    "ciclosParaDescansoLargo": (4, 1, 20),
    "duracionDescansoCorto": (5, 1, 60),
    "duracionDescansoLargo": (15, 1, 120),
}

config.conf.spec[SECCION] = {
    clave: "integer(default={}, min={}, max={})".format(*valores)
    for clave, valores in AJUSTES.items()
}


def obtener(clave):
    return config.conf[SECCION][clave]


def guardar(clave, valor):
    config.conf[SECCION][clave] = valor


def segundos(clave):
    """Devuelve en segundos una duración configurada en minutos."""
    return obtener(clave) * 60
