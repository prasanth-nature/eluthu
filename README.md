# எழுத்து · Eluthu

**A Tamil keyboard laid out by Tamil phonology, not by the Latin alphabet.**

![tamil keyboard layout](https://github.com/prasanth-nature/eluthu/blob/main/Tamil_Keyboard_Layout_Reference.png?raw=true)
![Tamil_Keyboard_Layout_Color_Reference.png](https://github.com/prasanth-nature/eluthu/blob/main/Tamil_Keyboard_Layout_Color_Reference.png?raw=true)

| | |
| --- | --- |
| Language | Tamil (ta) |
| Type | IBus input method |
| Runs on | AlmaLinux · RHEL · Fedora · Debian · GNOME |
| Licence | MIT |

---

## 1 · The phoneme inventory

Tamil has **31 phonemes**: 12 vowels, 18 consonants, 1 aytham. The layout carries all of them on 26 letter keys.

| Class | Count | Members |
| --- | --- | --- |
| உயிர் (vowels) | 12 | அ ஆ இ ஈ உ ஊ எ ஏ ஐ ஒ ஓ ஔ |
| மெய் (consonants) | 18 | க ங ச ஞ ட ண த ந ப ம ய ர ல வ ழ ள ற ன |
| ஆய்தம் (aytham) | 1 | ஃ |

---

## 2 · Place of articulation is the organising principle

Tamil consonants are described by **where** the sound is made. There are six places, and every place has a stop and a matching nasal.

| # | Place | Stop (வல்) | Nasal (மெல்) | Key |
| --- | --- | --- | --- | --- |
| 1 | வெல்லோல்புழை · velar | க | ங | `a` · `r` |
| 2 | அண்ணம் · palatal | ச | ஞ | `s` · `t` |
| 3 | நுனிநா · retroflex | ட | ண | `d` · `y` |
| 4 | பல்லினம் · dental | த | ந | `f` · `u` |
| 5 | இதழ் · labial | ப | ம | `g` · `i` |
| 6 | நுனிநா-மேல் · alveolar | ற | ன | `h` · `o` |

**The two six-letter rows read in the same place order, left to right.**

| Row | Keys | Order |
| --- | --- | --- |
| வல்லினம் | `a s d f g h` | velar → palatal → retroflex → dental → labial → alveolar |
| மெல்லினம் | `r t y u i o` | the same sequence, one place above |

So the *n*th key of each row is the same place of articulation — க sits with ங, ச with ஞ, ட with ண, த with ந, ப with ம, ற with ன. That is the Tolkāppiyam inam pairing, and it holds physically on the keyboard.

---

## 3 · The three natural classes

| Class | Phonetic character | Letters | Keys |
| --- | --- | --- | --- |
| வல்லினம் | stops and the trill — complete closure, then release | க ச ட த ப ற | `a s d f g h` |
| மெல்லினம் | nasals — closure with air through the nose | ங ஞ ண ந ம ன | `r t y u i o` |
| இடையினம் | approximants, taps and laterals — partial closure | ய ர ல வ ழ ள | `j k l` + `q w e` |

இடையினம் is the class that sits *between* the other two — neither full stop nor full nasal — so on the keyboard it shares a row with each: three keys with வல், three with மெல்.

| Half of இடை | Letters | Sits with |
| --- | --- | --- |
| `j k l` | ய ர ல | வல்லினம், home row |
| `q w e` | வ ழ ள | மெல்லினம், top row |

---

## 4 · Vowel length is phonemic

Length changes the word, so both lengths must be typeable with one key each.

| Pair | Short | Long | Meaning changes |
| --- | --- | --- | --- |
| a | கல் stone | கால் leg | yes |
| i | இல் no | ஈல் no | length alone distinguishes them |

| Vowel | Key | Long form | How |
| --- | --- | --- | --- |
| அ | `z` | ஆ | `z` `z` or Caps+`z` |
| இ | `x` | ஈ | `x` `x` or Caps+`x` |
| உ | `c` | ஊ | `c` `c` or Caps+`c` |
| எ | `v` | ஏ | `v` `v` or Caps+`v` |
| ஒ | `b` | ஓ | `b` `b` or Caps+`b` |
| ஐ | `n` | — | a diphthong already |
| ஔ | `m` | — | a diphthong already |

The doubling is not an invention: Tolkāppiyam, *Nūṉmarabu* 6 says the short vowel is written twice to lengthen it.

---

## 5 · Aytham has a restricted distribution

| Property | Detail |
| --- | --- |
| Sound | voiceless velar fricative, [x]-like |
| Position | only **after a short vowel** and **before a voiceless stop** |
| Examples | எஃகு · அஃது |
| Key | `p` |

It never takes a vowel sign and never begins a word — which is why it sits alone at the end of the top row rather than inside the consonant block.

---

## 6 · உயிர்மெய் is an abugida

A Tamil consonant letter carries the inherent vowel **a**. The vowel is the soul (உயிர்), the consonant the body (மெய்); the sign changes the body, not the letter.

| Input | Output | What happened |
| --- | --- | --- |
| `a` | க | the consonant with its inherent a |
| `a` `x` | கி | the sign for இ replaced the inherent vowel |
| `a` `z` | க் | the virama removed the vowel |
| 18 × 12 | 216 | every உயிர்மெய் the script can write |

The engine holds the consonant for one keystroke so the sign attaches to it — that is the only way an abugida can be typed on a keyboard that sends one character per press.

---

## 7 · The key map

```
q w e r t y u i o p     வ ழ ள ங ஞ ண ந ம ன ஃ
a s d f g h j k l       க ச ட த ப ற ய ர ல
z x c v b n m           அ இ உ எ ஒ ஐ ஔ
```

| Row | What it holds |
| --- | --- |
| Bottom | உயிர் — the vowels, in alphabet order |
| Home, left | வல்லினம் — six stops, in place order |
| Home, right | இடையினம் — ய ர ல |
| Top, left | இடையினம் — வ ழ ள |
| Top, middle | மெல்லினம் — six nasals, in place order |
| Top, last | ஆய்தம் — ஃ |

---

## 8 · Typing rules

| # | Rule | Example |
| --- | --- | --- |
| 1 | a vowel after a consonant becomes its sign | `a` `x` → கி |
| 2 | அ after a consonant gives the virama | `a` `z` → க் |
| 3 | the same short vowel twice gives the long one | `z` `z` → ஆ · `a` `x` `x` → கீ |
| 4 | Caps Lock gives the long vowel directly | `a` Caps+`x` → கீ |
| 5 | Shift gives the grantha letters | Shift+`s` → ஸ · Shift+`a` → க்ஷ |
| 6 | backspace frees the consonant for the next vowel | `a` `z` `⌫` `c` → கு |
| 7 | a vowel compounds with the consonant before the cursor, however it got there | `a` `d` `⌫` `c` → கு |
| 8 | Shift + number gives a symbol | Shift+`3` → ＞ · Shift+`5` → ∧ |
| 9 | AltGr + number gives the ASCII symbol | AltGr+`1` → ! |
| 10 | space, punctuation and Ctrl/Alt pass through | `a` `space` → க |

---

## 9 · Install

```bash
cd /tmp && rm -rf eluthu-src && mkdir eluthu-src
curl -sL https://github.com/prasanth-nature/eluthu/archive/refs/heads/main.tar.gz \
  | tar xz -C eluthu-src --strip-components=1
cd eluthu-src && bash inst* --add-source
rm -rf ~/.cache/ibus/bus/registry && ibus write-cache && ibus restart
```

Then **log out and back in**, and add **Tamil (Eluthu)** in Settings → Keyboard → Input Sources.

| Shortcut | Action |
| --- | --- |
| Super + Space | switch layout |
| `ibus engine eluthu` | switch from a terminal |

---

## 10 · References

| Work | Link |
| --- | --- |
| Tolkāppiyam, Eḻuttatikāram | https://en.wikisource.org/wiki/Translation:Tolkappiyam/Phoneme,_traditional_classifications |
| Naṉṉūl, Eḻuttatikāram | https://www.tamilsurangam.in/literatures/grammars/nannool/index_2.html |
| Tamil grammar overview | https://en.wikipedia.org/wiki/Tamil_grammar |
| Orthography notes in this repo | [ORTHOGRAPHY.md](ORTHOGRAPHY.md) |
