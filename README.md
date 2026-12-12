![Build](https://github.com/jpavonabian/Gestor-de-Pomodoros/actions/workflows/upload-on-tag.yml/badge.svg)
![Release](https://img.shields.io/github/v/release/jpavonabian/Gestor-de-Pomodoros)
![License](https://img.shields.io/github/license/jpavonabian/Gestor-de-Pomodoros)
![Downloads](https://img.shields.io/github/downloads/jpavonabian/Gestor-de-Pomodoros/total)
![Top language](https://img.shields.io/github/languages/top/jpavonabian/Gestor-de-Pomodoros)

# Gestor de Pomodoros para NVDA

## Descripción

**Gestor de Pomodoros** es un complemento para el lector de pantalla NVDA que implementa la técnica Pomodoro, ayudando a los usuarios a gestionar su tiempo de trabajo y descanso de forma efectiva. La técnica Pomodoro consiste en dividir el tiempo de trabajo en bloques (tradicionalmente de 25 minutos), separados por breves descansos. Este complemento es ideal para usuarios que buscan mejorar su productividad y manejar mejor su tiempo mientras utilizan NVDA.

## Cómo Funciona

Una vez activado, el complemento permite al usuario iniciar, pausar, reanudar o detener el temporizador Pomodoro mediante atajos de teclado específicos. Además, proporciona retroalimentación auditiva y verbal al inicio y al final de cada sesión de trabajo o descanso. El complemento administra automáticamente los ciclos de trabajo y descanso, incluyendo un descanso largo cada cierto número de ciclos completados (cuatro por defecto).

### Ajustes
En el menú de NVDA, Preferencias, Opciones, categoría Gestor de pomodoros, se puede configurar:

- Duración del ciclo (25 minutos por defecto).
- Ciclos antes del descanso largo (4 por defecto).
- Duración del descanso corto (5 minutos por defecto).
- Duración del descanso largo (15 minutos por defecto).

El botón "Restablecer valores por defecto" recupera estos valores; se guardan al pulsar Aceptar o Aplicar. Si cambias los ajustes con un pomodoro en marcha, el ciclo o descanso actual no cambia: los nuevos valores se usan a partir del siguiente.

**Importante:** para que los ajustes se conserven al reiniciar NVDA, hay que guardar la configuración de NVDA. Pulsa NVDA+control+c, o activa la opción "Guardar la configuración al salir" en las opciones generales de NVDA.

### Atajos de teclado
Los atajos de teclado deben asignarse desde la opción gestos de entrada del menú Preferencias de NVDA. Las opciones se pueden encontrar bajo la categoría Gestor de pomodoros.

## Registro de cambios
### 2.0
- Nuevo panel de ajustes en las opciones de NVDA: duración del ciclo, ciclos antes del descanso largo y duración de los descansos, con botón para restablecer los valores por defecto.
- Corregido: al pausar y reanudar durante un descanso, el descanso volvía a empezar.

## Agradecimientos especiales
- A Sukil Etxenike <sukiletxe@yahoo.es> por ponerme en el camino correcto cuando por falta de experiencia en el desarrollo de complementos no sabía por dónde tirar.
- A Ángel Alcántar <rayoalcantar@gmail.com> por echarle un ojo al código.
- A Noelia Ruiz Martínez <nrm1977@gmail.com> por el Feedback que está dando con respecto al código y por aguantar tantísima duda de novato.

