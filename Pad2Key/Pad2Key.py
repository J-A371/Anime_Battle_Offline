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
os.environ["SDL_JOYSTICK_ALLOW_BACKGROUND_EVENTS"] = "1"

import pygame
from pynput.keyboard import Controller as Clavier, Key
from pynput.mouse import Button, Controller as Souris

from pynput.keyboard import Controller as Clavier, Key, KeyCode

NUMPAD = {f"num{i}": KeyCode.from_vk(0x60 + i) for i in range(10)}  # VK_NUMPAD0..9

SEUIL = 0.5 #joystic sensibility
ZONE_MORTE = 0.15 #joystic deadzone
VITESSE = 8 #joystic speed
CLICS = {"clic_gauche": Button.left, "clic_droit": Button.right, "clic_milieu": Button.middle}

conv = lambda p: int(p) if p.lstrip("-").isdigit() else p
with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "mapping.json")) as f:
    MAPPING = {tuple(conv(p) for p in k.split(":")): v
               for k, v in json.load(f).items() if not k.startswith("_")}

clavier, souris = Clavier(), Souris()
actifs = set()
mouv = {"souris_x": 0.0, "souris_y": 0.0}


def maj(entree, on):
    cible = MAPPING.get(entree)
    if not cible or (entree in actifs) == on:
        return
    (actifs.add if on else actifs.discard)(entree)
    if cible in CLICS:
        (souris.press if on else souris.release)(CLICS[cible])
    else:
        touche = NUMPAD.get(cible) or getattr(Key, cible, cible)
        (clavier.press if on else clavier.release)(touche)


pygame.init()
pads = [pygame.joystick.Joystick(i) for i in range(min(2, pygame.joystick.get_count()))]
ids = {p.get_instance_id(): i for i, p in enumerate(pads)}
print(f"{len(pads)} manette(s) détectée(s). Ctrl+C pour quitter.")

try:
    while True:
        for e in pygame.event.get():
            n = ids.get(getattr(e, "instance_id", None))
            if n is None:
                continue
            if e.type in (pygame.JOYBUTTONDOWN, pygame.JOYBUTTONUP):
                maj((n, "btn", e.button), e.type == pygame.JOYBUTTONDOWN)
            elif e.type == pygame.JOYAXISMOTION:
                maj((n, "axis", e.axis, -1), e.value < -SEUIL)
                maj((n, "axis", e.axis, 1), e.value > SEUIL)
                axe = MAPPING.get((n, "axis", e.axis))
                if axe in mouv:
                    mouv[axe] = e.value if abs(e.value) > ZONE_MORTE else 0.0
            elif e.type == pygame.JOYHATMOTION:
                x, y = e.value
                maj((n, "hat", e.hat, "left"), x < 0)
                maj((n, "hat", e.hat, "right"), x > 0)
                maj((n, "hat", e.hat, "up"), y > 0)
                maj((n, "hat", e.hat, "down"), y < 0)
        dx, dy = round(mouv["souris_x"] * VITESSE), round(mouv["souris_y"] * VITESSE)
        if dx or dy:
            souris.move(dx, dy)
        pygame.time.wait(10)
except KeyboardInterrupt:
    for entree in list(actifs):
        maj(entree, False)
