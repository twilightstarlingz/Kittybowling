import sys
import threading
import time

FRAMES = ["( o.o )", "( -.- )", "( o.o )", "( ^.^ )"]

# jumlah baris dari baris kucing sampai baris input
LINES_UP = 6


def animate_cat(stop_event):
    i = 0
    while not stop_event.is_set():
        frame = FRAMES[i % len(FRAMES)]
        sys.stdout.write(
            "\0337"
            f"\033[{LINES_UP}A"
            "\r\033[K"
            f"  {frame}"
            "\0338"
        )
        sys.stdout.flush()
        i += 1
        time.sleep(0.4)


def show_menu():
    stop_event = threading.Event()

    print("=" * 32)
    print("KITTY BOWLING".center(32))
    print("=" * 32)

    print()
    print()

    print("1. PLAY")
    print("2. ABOUT")
    print("3. EXIT")
    print()

    animation = threading.Thread(
        target=animate_cat,
        args=(stop_event,),
        daemon=True
    )
    animation.start()

    choice = input("Choose: ")

    stop_event.set()
    animation.join()

    return choice
