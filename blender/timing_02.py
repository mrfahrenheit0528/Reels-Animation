"""
Voiceover timing for reel 02 "Last Christmas", measured from audio/02_voiceover.mp3 (56.69 s)
with ffmpeg silencedetect (noise -35 dB, d=0.18). Each phrase = (start_s, end_s, text).
Word times inside a phrase are estimated by letter count.
"""
FPS = 30
AUDIO_LEN = 56.69
SEGMENTS = [
    (0.00, 2.44, "This Christmas song lost the race to number one..."),
    (3.04, 4.96, "to a song its own singer was on."),
    (5.74, 6.70, "1984."),
    (7.15, 9.62, "George Michael of Wham! is visiting his parents."),
    (10.15, 12.04, "While Andrew watches TV downstairs,"),
    (12.40, 14.08, "George goes up to his childhood bedroom..."),
    (14.54, 16.67, "...and comes back down with \"Last Christmas.\""),
    (17.23, 17.77, "He writes it,"),
    (18.05, 18.67, "produces it,"),
    (18.97, 21.16, "and Wham! goes for the Christmas number one."),
    (21.94, 22.90, "But that same month,"),
    (23.19, 25.51, "Band Aid releases \"Do They Know It's Christmas?\""),
    (25.77, 27.30, "for famine relief in Ethiopia."),
    (27.79, 28.75, "And one of its singers..."),
    (29.12, 29.88, "is George."),
    (30.50, 32.58, "\"Last Christmas\" gets stuck at number two."),
    (33.22, 35.71, "So George gives his royalties to the same cause."),
    (36.46, 39.10, "George passed away on Christmas Day, 2016."),
    (39.72, 40.10, "Then,"),
    (40.35, 42.12, "on New Year's Day 2021,"),
    (42.63, 43.86, "thirty-six years later,"),
    (44.28, 45.16, "\"Last Christmas\""),
    (45.37, 46.52, "finally hit number one."),
    (47.28, 49.48, "Andrew called it a fitting tribute to George."),
    (50.02, 51.14, "And in 2023..."),
    (51.54, 52.84, "Christmas number one."),
    (53.38, 53.96, "Not bad,"),
    (54.26, 56.45, "for a song that once lost the race to number one..."),
]
SPOKEN = {"1984.": "nineteeneightyfour", "2016.": "twentysixteen", "2021,": "twentytwentyone", "2023...": "twentytwentythree",
          "TV": "teevee", "Wham!": "wham"}

def _weight(w):
    core = SPOKEN.get(w, w)
    n = sum(ch.isalnum() for ch in core) + 1
    if w.endswith(","): n += 3
    return n

def words():
    """[(start_s, end_s, word, segment_index)]"""
    out = []
    for si, (a, b, text) in enumerate(SEGMENTS):
        toks = text.split()
        ws = [_weight(t) for t in toks]; tot = sum(ws); t = a
        for tok, w in zip(toks, ws):
            d = (b - a) * w / tot
            out.append((t, t + d, tok, si)); t += d
    return out

def f(t):
    """seconds -> frame (frame 1 = t 0)"""
    return int(round(t * FPS)) + 1

def _clean(w):
    return w.strip(".,!?\"'").lower()

def word_time(word, nth=1, after=0.0):
    k = 0
    for (a, b, w, si) in words():
        if a >= after - 1e-6 and _clean(w) == word.lower():
            k += 1
            if k == nth: return a, b
    raise KeyError(word)

def seg(i):
    """(start_frame, end_frame) of phrase i"""
    return f(SEGMENTS[i][0]), f(SEGMENTS[i][1])

HIGHLIGHT = {"CHRISTMAS", "NUMBER", "ONE", "SINGER", "1984", "GEORGE", "MICHAEL", "WHAM", "ANDREW", "TV", "BEDROOM",
             "LAST", "WRITES", "PRODUCES", "BAND", "AID", "ETHIOPIA", "FAMINE", "TWO", "ROYALTIES", "2016",
             "2021", "THIRTY-SIX", "FINALLY", "TRIBUTE", "2023", "BAD"}

def caption_chunks(max_words=2, max_chars=14):
    """Group words into 1-2 word captions; never across phrases. -> [(f_in, f_out, text, [highlights], seg)]"""
    W = words(); chunks = []; cur = []
    def flush():
        if not cur: return
        a = cur[0][0]; txt = " ".join(x[2] for x in cur)
        hl = [x[2] for x in cur if x[2].strip(".,!?\"'").upper() in HIGHLIGHT]
        chunks.append([a, cur[-1][1], txt, hl, cur[-1][3]]); cur.clear()
    for wd in W:
        if cur and (cur[-1][3] != wd[3] or len(cur) >= max_words or len(" ".join(x[2] for x in cur + [wd])) > max_chars):
            flush()
        cur.append(wd)
    flush()
    out = []
    for i, (a, b, txt, hl, si) in enumerate(chunks):
        nxt = chunks[i + 1][0] if i + 1 < len(chunks) else b + 0.3
        end = min(nxt, b + 0.35) if chunks[i + 1:] and chunks[i + 1][4] != si else nxt
        out.append((f(a), f(end), txt.replace("...", "…").replace('"', ""), hl, si))
    return out
