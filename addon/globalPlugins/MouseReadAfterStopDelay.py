import globalPluginHandler
import mouseHandler
import wx
import config
import gui
from gui.settingsDialogs import SettingsPanel
import os
import json
import globalVars

# --- CONFIGURATION ---
CONFIG_FILE = os.path.join(globalVars.appArgs.configPath, "MouseReadAfterStopDelay.json")
addon_config = {"delay": 0.25}

def load_config():
    global addon_config
    try:
        if os.path.exists(CONFIG_FILE):
            with open(CONFIG_FILE, "r") as f:
                addon_config.update(json.load(f))
    except Exception:
        pass

def save_config():
    try:
        with open(CONFIG_FILE, "w") as f:
            json.dump(addon_config, f)
    except Exception:
        pass

load_config()

# --- PANNEAU DE PRÉFÉRENCES ---
class MouseReadAfterStopDelaySettingsPanel(SettingsPanel):
    title = "Lecture du contenu sous le pointeur après un arrêt"

    def makeSettings(self, settingsSizer):
        sHelper = gui.guiHelper.BoxSizerHelper(self, sizer=settingsSizer)
        self.delayCtrl = sHelper.addLabeledControl(
            "Délai d'arrêt avant lecture (en secondes) :",
            wx.TextCtrl,
            value=str(addon_config["delay"])
        )

    def onSave(self):
        try:
            val = float(self.delayCtrl.GetValue().replace(',', '.'))
            addon_config["delay"] = val
            save_config()
        except ValueError:
            pass 

# --- LOGIQUE PRINCIPALE DE L'ADD-ON ---
class GlobalPlugin(globalPluginHandler.GlobalPlugin):
    def __init__(self):
        super(GlobalPlugin, self).__init__()
        
        self.lastX = 0
        self.lastY = 0
        self.timer = None 
        
        self.original_executeMouseMoveEvent = mouseHandler.executeMouseMoveEvent
        mouseHandler.executeMouseMoveEvent = self.delayedMouseMoveEvent
        
        gui.settingsDialogs.NVDASettingsDialog.categoryClasses.append(MouseReadAfterStopDelaySettingsPanel)

    def terminate(self):
        mouseHandler.executeMouseMoveEvent = self.original_executeMouseMoveEvent
        
        if self.timer and self.timer.IsRunning():
            self.timer.Stop()
            
        if MouseReadAfterStopDelaySettingsPanel in gui.settingsDialogs.NVDASettingsDialog.categoryClasses:
            gui.settingsDialogs.NVDASettingsDialog.categoryClasses.remove(MouseReadAfterStopDelaySettingsPanel)
            
        super(GlobalPlugin, self).terminate()

    def delayedMouseMoveEvent(self, x, y):
        self.lastX = x
        self.lastY = y
        
        if not config.conf["mouse"]["enableMouseTracking"]:
            self.original_executeMouseMoveEvent(x, y)
            return
            
        delay_ms = int(addon_config["delay"] * 1000)
        
        if delay_ms <= 0:
            self.original_executeMouseMoveEvent(x, y)
            return

        if self.timer is None:
            self.timer = wx.CallLater(delay_ms, self.onMouseStop)
        else:
            self.timer.Restart(delay_ms)

    def onMouseStop(self):
        if config.conf["mouse"]["enableMouseTracking"]:
            self.original_executeMouseMoveEvent(self.lastX, self.lastY)