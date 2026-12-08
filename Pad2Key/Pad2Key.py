#Dependencies : pip install pygame pynput

"""
* player 1 :

        game keybind             controler keybind                    utility
     ________________________________________________________________________________________
   * | z, q, s, d       | left joystic up,left,down,right | up, left, down (& defend), right |
   * | mouse movement   | right joystic                   | menu select control              |
   * | k                | A                               | jump                             |
   * | u                | X                               | First special attack             |
   * | i                | Y                               | Second special attack            |
   * | o                | B                               | Ultimate                         |
   * | l                | LB                              | dodge                            |
   * | j                | RB                              | normal attack                    |
   * | P                | RT                              | transformation                   |
   * | enter            | LT                              | techniques                       |
   * | left mouse clic  | d-pad up                        | menu select                      |
   * | echap            | d-pad down                      | menu back                        |
   * | N                | d-pad right                     | menu choice                      |
   
* player 2 :

   * |up,left,down,right| left joystic up,left,down,right | up, left, down (& defend), right |
   * | 2                | A                               | jump                             |
   * | 4                | X                               | First special attack             |
   * | 5                | Y                               | Second special attack            |
   * | 6                | B                               | Ultimate                         |
   * | 3                | LB                              | dodge                            |
   * | 1                | RB                              | normal attack                    |
   * | 9                | RT                              | transformation                   |
   * | 8                | LT                              | techniques                       |
"""

import json
import os
from pathlib import Path

DOSSIER = Path(__file__).resolve().parent
os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"
if (DOSSIER / "gamecontrollerdb.txt").exists():
    os.environ["SDL_GAMECONTROLLERCONFIG_FILE"] = str(DOSSIER / "gamecontrollerdb.txt")

import pygame
from pygame._sdl2 import controller
from pynput.keyboard import Controller as Clavier, Key
from pynput.mouse import Button, Controller as Souris

SEUIL = 0.5 #joystic sensivity
ZONE_MORTE = 0.15 # joystic deadzone
VITESSE = 8 #joystic speed
CLICS = {"clic_gauche": Button.left, "clic_droit": Button.right, "clic_milieu": Button.middle}

BOUTONS = {
    pygame.CONTROLLER_BUTTON_A: "A", pygame.CONTROLLER_BUTTON_B: "B",
    pygame.CONTROLLER_BUTTON_X: "X", pygame.CONTROLLER_BUTTON_Y: "Y",
    pygame.CONTROLLER_BUTTON_LEFTSHOULDER: "LB", pygame.CONTROLLER_BUTTON_RIGHTSHOULDER: "RB",
    pygame.CONTROLLER_BUTTON_BACK: "BACK", pygame.CONTROLLER_BUTTON_START: "START",
    pygame.CONTROLLER_BUTTON_GUIDE: "GUIDE",
    pygame.CONTROLLER_BUTTON_LEFTSTICK: "L3", pygame.CONTROLLER_BUTTON_RIGHTSTICK: "R3",
    pygame.CONTROLLER_BUTTON_DPAD_UP: "CROIX_HAUT", pygame.CONTROLLER_BUTTON_DPAD_DOWN: "CROIX_BAS",
    pygame.CONTROLLER_BUTTON_DPAD_LEFT: "CROIX_GAUCHE", pygame.CONTROLLER_BUTTON_DPAD_RIGHT: "CROIX_DROITE",
}
AXES = {
    pygame.CONTROLLER_AXIS_LEFTX: ("STICK_G_GAUCHE", "STICK_G_DROITE"),
    pygame.CONTROLLER_AXIS_LEFTY: ("STICK_G_HAUT", "STICK_G_BAS"),
    pygame.CONTROLLER_AXIS_RIGHTX: ("STICK_D_GAUCHE", "STICK_D_DROITE"),
    pygame.CONTROLLER_AXIS_RIGHTY: ("STICK_D_HAUT", "STICK_D_BAS"),
}
GACHETTES = {pygame.CONTROLLER_AXIS_TRIGGERLEFT: "LT", pygame.CONTROLLER_AXIS_TRIGGERRIGHT: "RT"}

MAPPING = {}
with open(DOSSIER / "mapping.json", encoding="utf-8") as f:
    for cle, valeur in json.load(f).items():
        if not cle.startswith("_"):
            n, nom = cle.split(":")
            MAPPING[(int(n), nom.upper())] = valeur

clavier, souris = Clavier(), Souris()
actifs = set()
mouv = {}
slots = {}
pads = {}


def maj(n, nom, on):
    cible = MAPPING.get((n, nom))
    if not cible or ((n, nom) in actifs) == on:
        return
    (actifs.add if on else actifs.discard)((n, nom))
    if cible in CLICS:
        (souris.press if on else souris.release)(CLICS[cible])
    else:
        (clavier.press if on else clavier.release)(getattr(Key, cible, cible))


def ouvrir(i):
    if not controller.is_controller(i):
        print(f"Périphérique {i} non reconnu comme manette (voir gamecontrollerdb.txt).")
        return
    c = controller.Controller(i)
    iid = c.as_joystick().get_instance_id()
    libres = [s for s in (0, 1) if s not in slots.values()]
    if iid in slots or not libres:
        return
    slots[iid], pads[iid] = libres[0], c
    print(f"Manette {libres[0] + 1} : {controller.name_forindex(i)}")


def retirer(iid):
    n = slots.pop(iid, None)
    pads.pop(iid, None)
    if n is None:
        return
    for m, nom in [x for x in actifs if x[0] == n]:
        maj(m, nom, False)
    for k in [k for k in mouv if k[0] == n]:
        del mouv[k]


pygame.init()
controller.init()
for i in range(controller.get_count()):
    ouvrir(i)
print("Ctrl+C pour quitter.")

try:
    while True:
        for e in pygame.event.get():
            t = e.type
            if t == pygame.CONTROLLERDEVICEADDED:
                ouvrir(e.device_index)
            elif t == pygame.CONTROLLERDEVICEREMOVED:
                retirer(e.instance_id)
            n = slots.get(getattr(e, "instance_id", None))
            if n is None:
                continue
            if t in (pygame.CONTROLLERBUTTONDOWN, pygame.CONTROLLERBUTTONUP):
                nom = BOUTONS.get(e.button)
                if nom:
                    maj(n, nom, t == pygame.CONTROLLERBUTTONDOWN)
            elif t == pygame.CONTROLLERAXISMOTION:
                v = e.value / 32768 if isinstance(e.value, int) else e.value
                if e.axis in AXES:
                    moins, plus = AXES[e.axis]
                    maj(n, moins, v < -SEUIL)
                    maj(n, plus, v > SEUIL)
                    stick = "STICK_G" if e.axis < 2 else "STICK_D"
                    if MAPPING.get((n, stick)) == "souris":
                        mouv[(n, e.axis)] = v if abs(v) > ZONE_MORTE else 0.0
                elif e.axis in GACHETTES:
                    maj(n, GACHETTES[e.axis], v > SEUIL)
        dx = round(sum(v for (_, a), v in mouv.items() if a % 2 == 0) * VITESSE)
        dy = round(sum(v for (_, a), v in mouv.items() if a % 2 == 1) * VITESSE)
        if dx or dy:
            souris.move(dx, dy)
        pygame.time.wait(10)
except KeyboardInterrupt:
    for n, nom in list(actifs):
        maj(n, nom, False)
