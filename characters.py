CAT_BALL = r"""
 /\_/\
( o.o )
 \___/
"""

CAT_PIN = r"""
 /\_/\
( o.o )
( . . )
 `---'
"""


def show_ball():
    print(CAT_BALL)


def show_pin():
    print(CAT_PIN)


def show_pins():
    print("   KITTIES BOWLING")
    print()
    print("  ".join([" /\_/\ "] * 4))
    print("  ".join(["( o.o )"] * 4))
    print("  ".join(["( . . )"] * 4))
    print("  ".join([" `---' "] * 4))
