# -*- coding: utf-8 -*-
# Panel del complemento dentro de las opciones de NVDA
# Copyright (C) 2024 Jesús Pavón Abián <galorasd@gmail.com>
# This file is covered by the GNU General Public License.

import addonHandler
import ui
import wx
from gui import guiHelper, nvdaControls
from gui.settingsDialogs import SettingsPanel

from . import configuracion

addonHandler.initTranslation()


class PanelPomodoro(SettingsPanel):
    # Translators: Title of the add-on category in the NVDA settings dialog.
    title = _("Gestor de pomodoros")

    def makeSettings(self, settingsSizer):
        helper = guiHelper.BoxSizerHelper(self, sizer=settingsSizer)
        etiquetas = {
            # Translators: Label of a setting in the add-on settings panel.
            "duracionCiclo": _("Duración del ciclo (minutos):"),
            # Translators: Label of a setting in the add-on settings panel.
            "ciclosParaDescansoLargo": _("Ciclos antes del descanso largo:"),
            # Translators: Label of a setting in the add-on settings panel.
            "duracionDescansoCorto": _("Duración del descanso corto (minutos):"),
            # Translators: Label of a setting in the add-on settings panel.
            "duracionDescansoLargo": _("Duración del descanso largo (minutos):"),
        }
        self.controles = {}
        for clave, etiqueta in etiquetas.items():
            _defecto, minimo, maximo = configuracion.AJUSTES[clave]
            self.controles[clave] = helper.addLabeledControl(
                etiqueta,
                nvdaControls.SelectOnFocusSpinCtrl,
                min=minimo,
                max=maximo,
                initial=configuracion.obtener(clave),
            )
        # Translators: Label of the button that restores the default settings.
        boton = helper.addItem(wx.Button(self, label=_("&Restablecer valores por defecto")))
        boton.Bind(wx.EVT_BUTTON, self.onRestablecer)

    def onRestablecer(self, event):
        # Solo cambia los campos: se guardan al pulsar Aceptar o Aplicar.
        for clave, control in self.controles.items():
            control.SetValue(configuracion.AJUSTES[clave][0])
        # Translators: Reported after pressing the restore defaults button.
        ui.message(_("Valores por defecto restablecidos."))

    def onSave(self):
        for clave, control in self.controles.items():
            configuracion.guardar(clave, control.GetValue())
