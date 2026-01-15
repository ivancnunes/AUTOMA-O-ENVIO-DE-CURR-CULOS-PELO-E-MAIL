import pyautogui #biblioteca de automação
import time #biblioteca de tempo
time.sleep(6) #tempo de 6 segundos para possicionar o mouse no local que deseja saber as coordenadas
print(pyautogui.position()) #método que informa as coordenadas do mouse
