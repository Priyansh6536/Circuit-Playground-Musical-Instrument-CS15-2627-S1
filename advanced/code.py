
from adafruit_circuitplayground.express import cpx
import time


recording_on = False
playing_on = False
user_playing = False
cpx.pixels.brightness = 0.1
last_note = ""
previous_note = ""
recording = []
previous_button_a = False
previous_button_b = False


while True:

    if playing_on:
        cpx.stop_tone()
        cpx.pixels.fill((0, 0, 0))
        cpx.pixel[0] = (0, 255, 0)

        for i in range(len(recording)):
            cpx.pixel[0] = (0, 255, 0)

            if recording[i] == 1:
                cpx.start_tone(523)
                for x in range(9):
                    cpx.pixel[x + 1] = (0, 0, 255)
            elif recording[i] == 2:
                cpx.start_tone(587)
                for x in range(9):
                    cpx.pixel[x + 1] = (255, 255, 0)
            elif recording[i] == 3:
                cpx.start_tone(659)
                for x in range(9):
                    cpx.pixel[x + 1] = (255, 0, 255)
            elif recording[i] == 4:
                cpx.start_tone(699)
                for x in range(9):
                    cpx.pixel[x + 1] = (0, 255, 0)
            elif recording[i] == 5:
                cpx.start_tone(784)
                for x in range(9):
                    cpx.pixel[x + 1] = (255, 0, 0)
            elif recording[i] == 6:
                cpx.start_tone(880)
                for x in range(9):
                    cpx.pixel[x + 1] = (255, 255, 255)
            elif recording[i] == 7:
                cpx.start_tone(988)
                for x in range(9):
                    cpx.pixel[x + 1] = (255, 100, 0)

            time.sleep(0.3)
            cpx.stop_tone()

        cpx.stop_tone()
        cpx.pixels.fill((0, 0, 0))
        playing_on = False
        user_playing = False
        last_note = ""
        previous_note = ""

    else:

        if cpx.touch_A1:
            cpx.start_tone(523)
            cpx.pixels.fill((0, 0, 255))
            last_note = 1
            user_playing = True
        elif cpx.touch_A2:
            cpx.start_tone(587)
            cpx.pixels.fill((255, 255, 0))
            last_note = 2
            user_playing = True
        elif cpx.touch_A3:
            cpx.start_tone(659)
            cpx.pixels.fill((255, 0, 255))
            last_note = 3
            user_playing = True
        elif cpx.touch_A4:
            cpx.start_tone(699)
            cpx.pixels.fill((0, 255, 0))
            last_note = 4
            user_playing = True
        elif cpx.touch_A5:
            cpx.start_tone(784)
            cpx.pixels.fill((255, 0, 0))
            last_note = 5
            user_playing = True
        elif cpx.touch_A6:
            cpx.start_tone(880)
            cpx.pixels.fill((255, 255, 255))
            last_note = 6
            user_playing = True
        elif cpx.touch_A7:
            cpx.start_tone(988)
            cpx.pixels.fill((255, 100, 0))
            last_note = 7
            user_playing = True
        else:
            cpx.stop_tone()
            cpx.pixels.fill((0, 0, 0))
            user_playing = False
            last_note = ""
            previous_note = ""

        if cpx.button_a and not previous_button_a:
            time.sleep(0.05)
            if recording_on:
                recording_on = False
                cpx.red_led = False
                previous_note = ""
            else:
                recording = []
                last_note = ""
                previous_note = ""
                recording_on = True
                cpx.red_led = True

        elif cpx.button_b and not previous_button_b:
            time.sleep(0.05)
            if recording_on:
                pass
            elif len(recording) > 0:
                playing_on = True

        if recording_on:
            cpx.red_led = True
            if user_playing and last_note != previous_note:
                recording.append(last_note)
                previous_note = last_note

        previous_button_a = cpx.button_a
        previous_button_b = cpx.button_b
