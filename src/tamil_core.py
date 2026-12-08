# -*- coding: utf-8 -*-
"""Pure input logic for the custom Tamil keyboard layout.

No IBus / GTK / X11 dependencies live here, so the whole layout can be
unit-tested (see tests/test_tamil_core.py) on any machine.

Model
-----
* Base layer  : one qwerty key -> one Tamil letter.
* Next key    : a vowel pressed *right after* a consonant becomes that
                consonant's vowel sign (matra).  ச + இ -> சி
                Pressing அ after a consonant gives the virama: ச + அ -> ச்
* Caps Lock   : long vowel (நெடில்).  Caps + அ -> ஆ, and after a
                consonant it becomes the long sign: வ + Caps+அ -> வா
* Shift       : grantha / rare letters (ஸ ஷ ஜ ஹ க்ஷ) and a lone virama.
* Backspace    : deleting a sign leaves the consonant bare again, so the
                next vowel attaches to it:  க அ <bs> அ -> க்,  ச இ <bs> உ -> சு
* Doubling    : the same short vowel twice gives the long one.
                அ + அ -> ஆ, இ + இ -> ஈ, க + இ + இ -> கீ, ள + ஒ + ஒ -> ளோ
                The virama doubles too: க + அ + அ -> கா
"""

VIRAMA = "\u0BCD"          # ்
TAMIL_EE = "\u0BC0"        # ீ
TAMIL_AA = "\u0BBE"        # ா
TAMIL_UU = "\u0BC2"        # ூ
TAMIL_EE_SIGN = TAMIL_EE
TAMIL_AI = "\u0BC8"        # ை
TAMIL_AU = "\u0BCC"        # ௌ
TAMIL_E_LONG = "\u0BC7"    # ே
TAMIL_O_LONG = "\u0BCB"    # ோ

AYTHAM = "\u0B83"          # ஃ

# ------------------------------------------------------------ number row
# Set A — each symbol is the structure of that many nodes.
NUMERALS = {
    "0": "\u2205",  # ∅  empty set / null graph
    "1": "\u2022",  # •  one vertex
    "2": "\u21C4",  # ⇄  two nodes joined
    "3": "\u25B3",  # △  triangle K3
    "4": "\u25A1",  # □  cycle C4
    "5": "\u2B20",  # ⬠  cycle C5
    "6": "\u2B21",  # ⬡  cycle C6
    "7": "\u2466",  # ⑦  Unicode has no heptagon
    "8": "\u2467",  # ⑧  no octagon
    "9": "\u2468",  # ⑨  no nonagon
}

# Other sets, kept so the row can be changed by one assignment:
#   NUMERALS = TAMIL_NUMERALS   -> ௦ ௧ ௨ ௩ ௪ ௫ ௬ ௭ ௮ ௯
#   NUMERALS = CIRCLED_NUMERALS -> ⓪ ① ② ③ ④ ⑤ ⑥ ⑦ ⑧ ⑨
TAMIL_NUMERALS = {
    "0": "\u0BE6", "1": "\u0BE7", "2": "\u0BE8", "3": "\u0BE9", "4": "\u0BEA",
    "5": "\u0BEB", "6": "\u0BEC", "7": "\u0BED", "8": "\u0BEE", "9": "\u0BEF",
}
CIRCLED_NUMERALS = {
    "0": "\u24EA", "1": "\u2460", "2": "\u2461", "3": "\u2462", "4": "\u2463",
    "5": "\u2464", "6": "\u2465", "7": "\u2466", "8": "\u2467", "9": "\u2468",
}

# the ASCII symbols a US keyboard puts on Shift+digit
SYMBOLS = {
    "1": "!", "2": "@", "3": "#", "4": "$", "5": "%",
    "6": "^", "7": "&", "8": "*", "9": "(", "0": ")",
}

# Shift+digit arrives as the symbol, so map that straight to the numeral
SHIFTED_DIGIT = dict((sym, NUMERALS[digit]) for digit, sym in SYMBOLS.items())

# --------------------------------------------------------------- base layer
# qwerty -> Tamil (the mapping the layout was designed around)
BASE = {
    # top row
    "q": "\u0BB5",  # வ
    "w": "\u0BB4",  # ழ
    "e": "\u0BB3",  # ள
    "r": "\u0B99",  # ங
    "t": "\u0B9E",  # ஞ
    "y": "\u0BA3",  # ண
    "u": "\u0BA8",  # ந
    "i": "\u0BAE",  # ம
    "o": "\u0BA9",  # ன
    "p": AYTHAM,    # ஃ
    # home row
    "a": "\u0B95",  # க
    "s": "\u0B9A",  # ச
    "d": "\u0B9F",  # ட
    "f": "\u0BA4",  # த
    "g": "\u0BAA",  # ப
    "h": "\u0BB1",  # ற
    "j": "\u0BAF",  # ய
    "k": "\u0BB0",  # ர
    "l": "\u0BB2",  # ல
    # bottom row
    "z": "\u0B85",  # அ
    "x": "\u0B87",  # இ
    "c": "\u0B89",  # உ
    "v": "\u0B8E",  # எ
    "b": "\u0B92",  # ஒ
    "n": "\u0B90",  # ஐ
    "m": "\u0B94",  # ஔ
}

# Shift layer: grantha letters + a lone virama
SHIFT = {
    "a": "\u0B95\u0BCD\u0BB7",  # க்ஷ
    "s": "\u0BB8",              # ஸ
    "d": "\u0BB7",              # ஷ
    "f": "\u0B9C",              # ஜ
    "g": "\u0BB9",              # ஹ
    "z": VIRAMA,                # ்  (stand-alone pulli)
}

# Short / long independent vowels  (long = Caps Lock on)
INDEPENDENT = {
    "z": ("\u0B85", "\u0B86"),  # அ  ஆ
    "x": ("\u0B87", "\u0B88"),  # இ  ஈ
    "c": ("\u0B89", "\u0B8A"),  # உ  ஊ
    "v": ("\u0B8E", "\u0B8F"),  # எ  ஏ
    "b": ("\u0B92", "\u0B93"),  # ஒ  ஓ
    "n": ("\u0B90", "\u0B90"),  # ஐ  ஐ
    "m": ("\u0B94", "\u0B94"),  # ஔ  ஔ
}

# Vowel sign used after a consonant: (short, long)
SIGNS = {
    "z": (VIRAMA, TAMIL_AA),        # ச + அ -> ச்   |  ச + ஆ -> சா
    "x": ("\u0BBF", TAMIL_EE),      # ச + இ -> சி   |  ச + ஈ -> சீ
    "c": ("\u0BC1", TAMIL_UU),      # ச + உ -> சு   |  ச + ஊ -> சூ
    "v": ("\u0BC6", TAMIL_E_LONG),  # ச + எ -> செ   |  ச + ஏ -> சே
    "b": ("\u0BCA", TAMIL_O_LONG),  # ச + ஒ -> சொ   |  ச + ஓ -> சோ
    "n": (TAMIL_AI, TAMIL_AI),      # ச + ஐ -> சை   |  ச + ஐ -> சை
    "m": (TAMIL_AU, TAMIL_AU),      # ச + ஔ -> சௌ   |  ச + ஔ -> சௌ
}

VOWEL_KEYS = tuple(INDEPENDENT.keys())

# Every letter the layout can emit as a "consonant" (things a vowel sign
# may attach to).
CONSONANTS = tuple(
    value for key, value in BASE.items() if key not in INDEPENDENT and value != AYTHAM
) + ("\u0B95\u0BCD\u0BB7", "\u0BB8", "\u0BB7", "\u0B9C", "\u0BB9")


def is_consonant(text):
    return text in CONSONANTS


class Step(object):
    """What the engine should do for one key press.

    discard  clear the held preedit without committing it (the doubling case)
    flush    commit the held preedit first
    text     the text to output
    preedit  True: hold ``text`` in the preedit; False: commit it
    """

    __slots__ = ("discard", "flush", "text", "preedit")

    def __init__(self, discard, flush, text, preedit):
        self.discard = discard
        self.flush = flush
        self.text = text
        self.preedit = preedit

    def __repr__(self):
        return "Step(discard=%r, flush=%r, text=%r, preedit=%r)" % (
            self.discard, self.flush, self.text, self.preedit)


class Composer(object):
    """Turns single latin key presses into Tamil text.

    The composer keeps the *text it has produced* in ``tail``. That is what
    decides whether the next vowel compounds: if the character before the
    cursor is a bare consonant, the vowel attaches to it — no matter how many
    backspaces or other letters came in between.

    ``feed()`` returns a :class:`Step`, or ``None`` when the key is not part
    of the layout (space, digits, arrows, ...).
    """

    TAIL = 40

    def __init__(self):
        self.tail = ""          # text this engine produced, most recent last
        self.held = None        # (key, short, long) for the doubling rule
        self.await_long = None  # (key, short, long) after a long sign is deleted
        self.last = None        # (key, short, long, consonant, is_long)

    # -- helpers ---------------------------------------------------------
    def reset(self):
        self.tail = ""
        self.held = None
        self.await_long = None
        self.last = None

    def pending(self):
        """The bare consonant the next vowel may attach to, or ``None``."""
        if self.tail and self.tail[-1] in CONSONANTS:
            return self.tail[-1]
        return None

    def note(self, text):
        """Record text the engine emitted outside the normal key map."""
        self._push(text)
        self.held = None
        self.await_long = None
        self.last = None

    def _push(self, text, replace=0):
        if replace:
            self.tail = self.tail[:-replace]
        self.tail = (self.tail + text)[-self.TAIL:]

    def backspace(self):
        """The application deleted one character.

        The tail follows the document, so whatever is before the cursor now
        is what the next vowel will compound with.
        """
        last, self.last = self.last, None
        self.held = None
        self.tail = self.tail[:-1] if self.tail else ""

        if last is not None and last[4]:        # a long sign was deleted
            self.await_long = (last[0], last[1], last[2])
        else:
            self.await_long = None

    # -- main entry point ---------------------------------------------------
    def feed(self, key, caps=False, shift=False):
        if not key or len(key) != 1:
            return None
        k = key.lower()
        if not ("a" <= k <= "z"):
            # not a layout key: it still becomes part of the text
            self._push(key)
            self.held = None
            self.await_long = None
            self.last = None
            return None

        # 1. a long sign was deleted: the same vowel re-creates it
        if self.await_long is not None and k == self.await_long[0] and not shift:
            _, short_a, long_a = self.await_long
            consonant = self.pending()
            self.await_long = None
            self.last = (k, short_a, long_a, consonant, True)
            self._push(long_a)
            return Step(False, True, long_a, False)

        # 2. the same short vowel again -> the long form
        if self.held is not None and k == self.held[0] and not shift:
            key_h, short_h, long_h = self.held
            consonant = self.last[3] if self.last else None
            self.held = None
            self.await_long = None
            self.last = (key_h, short_h, long_h, consonant, True)
            self._push(long_h, replace=len(short_h))
            return Step(discard=True, flush=False, text=long_h, preedit=False)

        # 3. Shift layer: grantha letters and the lone virama
        if shift and k in SHIFT:
            out = SHIFT[k]
            self.held = None
            self.await_long = None
            self.last = None
            self._push(out)
            return Step(False, True, out, False)

        if k not in BASE:
            return None

        # 4. a vowel key
        if k in INDEPENDENT:
            want_long = bool(caps)
            consonant = self.pending()
            self.await_long = None

            if consonant is not None:
                sign = SIGNS[k][1 if want_long else 0]
                self.last = (k, SIGNS[k][0], SIGNS[k][1], consonant, want_long)
                self._push(sign)
                if want_long:
                    self.held = None
                    return Step(False, True, sign, False)
                self.held = (k, sign, SIGNS[k][1])
                return Step(False, True, sign, True)

            out = INDEPENDENT[k][1 if want_long else 0]
            self.last = (k, INDEPENDENT[k][0], INDEPENDENT[k][1], None, want_long)
            self._push(out)
            if want_long:
                self.held = None
                return Step(False, True, out, False)
            self.held = (k, out, INDEPENDENT[k][1])
            return Step(False, True, out, True)

        # 5. a consonant (or aytham)
        out = BASE[k]
        self.held = None
        self.await_long = None
        self.last = None
        self._push(out)
        return Step(False, True, out, False)


def type_text(keys, caps=False):
    """Helper used by the tests / chart builder.

    ``keys`` is a latin string; ``^`` toggles Caps Lock, ``~`` toggles Shift,
    ``\b`` is BackSpace. Everything else is fed to the composer.
    """
    composer = Composer()
    buf = ""
    cap_state = caps
    shift_state = False
    for ch in keys:
        if ch == "^":
            cap_state = not cap_state
            continue
        if ch == "~":
            shift_state = not shift_state
            continue
        if ch == "\b":
            composer.backspace()
            buf = buf[:-1]
            continue
        step = composer.feed(ch, caps=cap_state, shift=shift_state)
        if step is None:
            buf += ch
        else:
            if step.discard:
                buf = buf[:-1]
            buf += step.text
        shift_state = False
    return buf
