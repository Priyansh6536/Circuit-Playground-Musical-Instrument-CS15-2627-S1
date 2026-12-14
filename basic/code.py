from adafruit_circuitplayground.express import cpx

cpx.pixels.brightness = 0.1

while True:


    if cpx.touch_A1:
        cpx.start_tone(523)
        cpx.pixels.fill((0, 0, 255))

    elif cpx.touch_A2:
        cpx.start_tone(587)
        cpx.pixels.fill((255, 255, 0))

    elif cpx.touch_A3:
        cpx.start_tone(659)
        cpx.pixels.fill((255, 0, 255))

    elif cpx.touch_A4:
        cpx.start_tone(699)
        cpx.pixels.fill((0, 255, 0))
    elif cpx.touch_A5:
        cpx.start_tone(784)
        cpx.pixels.fill((255, 0, 0))

    elif cpx.touch_A6:
        cpx.start_tone(880)
        cpx.pixels.fill((255, 255, 255))

    elif cpx.touch_A7:
        cpx.start_tone(988)
        cpx.pixels.fill((255, 100, 0))

    else:
        cpx.stop_tone()
        cpx.pixels.fill((0, 0, 0))
