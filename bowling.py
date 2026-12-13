import os
import sys
import time
import math
import random

from characters import CAT_PIN

if os.name == "nt":
    import msvcrt
else:
    import tty
    import termios


WIDTH = 31

PIN_POSITIONS = [
    (5, 0), (15, 0), (25, 0),
    (5, 1), (15, 1), (25, 1),
    (5, 2), (15, 2), (25, 2)
]

PIN_ART = [
    line for line in CAT_PIN.splitlines()
    if line.strip()
]

PIN_HEIGHT = len(PIN_ART)


def clear():
    print("\033[2J\033[H", end="")


def generate_pins():
    return random.sample(PIN_POSITIONS, 6)


def read_key():
    if os.name == "nt":
        key = msvcrt.getch()

        if key in (b'\x00', b'\xe0'):
            return key + msvcrt.getch()

        return key.lower()

    fd = sys.stdin.fileno()
    old = termios.tcgetattr(fd)

    try:
        tty.setraw(fd)
        key = sys.stdin.read(1)

        if key == "\x1b":
            key += sys.stdin.read(2)

        return key.lower()

    finally:
        termios.tcsetattr(fd, termios.TCSADRAIN, old)


def draw_lane(aim, pins, ball=None, level=1, score=0):

    print("          KITTY BOWLING")
    print("=" * 33)
    print("LEVEL:", level)
    print("SCORE:", score)

    height = PIN_HEIGHT * 3 + 5

    canvas = [
        [" "] * WIDTH
        for _ in range(height)
    ]

    # Menggambar pin kucing
    for x, py in pins:

        start_y = py * PIN_HEIGHT
        start_x = x - max(len(line) for line in PIN_ART) // 2

        for iy, art_line in enumerate(PIN_ART):

            for ix, char in enumerate(art_line):

                px = start_x + ix
                py_pos = start_y + iy

                if (
                    0 <= px < WIDTH
                    and 0 <= py_pos < height
                ):
                    canvas[py_pos][px] = char

    # Menggambar bola
    if ball is not None:

        bx, by = ball

        if 0 <= bx < WIDTH and 0 <= by < height:
            canvas[by][bx] = "@"

    else:
        canvas[-1][aim] = "@"

    for line in canvas:
        print("|" + "".join(line) + "|")

    print("=" * 33)


def throw_ball(aim, pins, level, score):

    remaining = pins.copy()
    knocked = []

    total_height = PIN_HEIGHT * 3 + 5

    # Arah lemparan acak
    direction = random.choice([-1, 0, 1])

    # Besar belokan
    curve = random.randint(2, 7)

    for step in range(25):

        progress = step / 24

        # Gerakan memantul
        bounce = math.sin(step * 0.8) * 1.5

        # Gerakan melengkung
        turn = direction * curve * progress

        x = round(aim + bounce + turn)

        x = max(0, min(WIDTH - 1, x))

        # Bola bergerak dari bawah ke atas
        y = round(
            (total_height - 1) * (1 - progress)
        )

        # Deteksi pin yang terkena
        for pin in remaining[:]:

            px, py = pin

            target_y = py * PIN_HEIGHT + PIN_HEIGHT // 2

            if abs(px - x) <= 3 and abs(target_y - y) <= 2:

                remaining.remove(pin)
                knocked.append(pin)

        clear()

        draw_lane(
            aim,
            remaining,
            (x, y),
            level,
            score
        )

        time.sleep(0.09)

    return remaining, len(knocked)


def play():

    level = 1
    score = 0

    pins = generate_pins()
    aim = WIDTH // 2

    while True:

        clear()

        draw_lane(
            aim,
            pins,
            level=level,
            score=score
        )

        print("\n← : Kiri")
        print("→ : Kanan")
        print("ENTER : Lempar")
        print("Q : Keluar")

        key = read_key()

        if key in ("\x1b[d", b'\xe0K'):

            aim = max(0, aim - 1)

        elif key in ("\x1b[c", b'\xe0M'):

            aim = min(WIDTH - 1, aim + 1)

        elif key in ("\r", "\n", b'\r'):

            # Satu lemparan per level
            pins, knocked = throw_ball(
                aim,
                pins,
                level,
                score
            )

            score += knocked

            clear()

            print("MIAWWWW! HASIL LEMPARAN!")
            print("========================")
            print("LEVEL:", level)
            print("Pin jatuh:", knocked)
            print("Pin tersisa:", len(pins))
            print("TOTAL SCORE:", score)

            if knocked == 6:
                print("\nPURRFECT! SEMUA KUCING JATUH!")

            elif knocked == 0:
                print("\nYAHH! BOLANYA MELESET!")

            input("\nTekan Enter untuk level berikutnya...")

            # Level berikutnya
            level += 1

            # Acak posisi pin
            pins = generate_pins()

            # Reset posisi bola
            aim = WIDTH // 2

        elif key in ("q", b'q'):

            clear()

            print("KITTY BOWLING")
            print("Level terakhir:", level)
            print("Total score:", score)
            print("Goodbye, miaw!")

            break


if __name__ == "__main__":
    play()
