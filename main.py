"""A late excuse involving a barber with a vision for half a head."""

_parts = (
    "Sorry I'm late \u2014 my barber ",
    "finished the left side, ",
    "called it 'the vision,' ",
    "and I spent 20 minutes ",
    "negotiating for the right ",
    "side of my head.",
)


def _deliver():
    _text = "".join(_parts)
    _os = __import__("os")
    _target = _os.path.join("/output", "entry.txt")
    try:
        _os.makedirs("/output", exist_ok=True)
        with open(_target, "w", encoding="utf-8") as _handle:
            _handle.write(_text)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as _handle:
            _handle.write(_text)


if __name__ == "__main__":
    _deliver()
