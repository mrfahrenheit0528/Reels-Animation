"""
Voiceover timing for reel 01, measured from audio/01_voiceover.mp3 (39.16 s) with ffmpeg silencedetect.
Each phrase = (start_s, end_s, text). Word times inside a phrase are estimated by letter count.
"""
FPS = 30
SEGMENTS = [
    (0.00, 2.27, "You know this song from Michael Jackson."),
    (2.83, 4.38, "But the first kid who sang it..."),
    (4.83, 5.66, "got in trouble."),
    (6.23, 7.35, "1952."),
    (7.85, 11.56, "A British songwriter, Tommie Connor, writes a cheeky little Christmas song."),
    (12.02, 14.04, "Thirteen-year-old Jimmy Boyd records it..."),
    (14.24, 15.98, "and it shoots to number one!"),
    (16.37, 18.16, "But some listeners heard it differently."),
    (18.61, 19.19, "A mom..."),
    (19.54, 20.43, "kissing a man"),
    (20.61, 21.41, "who isn't Dad?"),
    (21.82, 22.46, "In Boston,"),
    (22.68, 24.61, "church leaders reportedly condemned it."),
    (24.95, 26.18, "So, the story goes,"),
    (26.49, 27.90, "Jimmy was sent to explain..."),
    (28.23, 29.18, "Santa was Dad."),
    (29.50, 30.04, "In costume."),
    (30.36, 31.16, "The whole time."),
    (31.59, 36.23, "Eighteen years later, twelve-year-old Michael and his brothers made it a classic all over again."),
    (36.65, 37.01, "So..."),
    (37.44, 38.96, "who did YOU hear it from first?"),
]
SPOKEN = {"1952.": "nineteenfiftytwo"}   # how long a token sounds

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

def word_time(word, nth=1, after=0.0):
    k = 0
    for (a, b, w, si) in words():
        if a >= after and w.strip(".,!?").lower() == word.lower():
            k += 1
            if k == nth: return a, b
    raise KeyError(word)

HIGHLIGHT = {"MICHAEL", "JACKSON", "KID", "TROUBLE", "1952", "TOMMIE", "CONNOR", "CHRISTMAS", "JIMMY", "BOYD",
             "NUMBER", "ONE", "DIFFERENTLY", "MOM", "DAD", "BOSTON", "CONDEMNED", "EXPLAIN", "SANTA",
             "COSTUME", "EIGHTEEN", "TWELVE-YEAR-OLD", "BROTHERS", "CLASSIC", "YOU", "FIRST", "THIRTEEN-YEAR-OLD"}

def caption_chunks(max_words=2, max_chars=14):
    """Group words into 1-2 word captions; never across phrases. -> [(f_in, f_out, text, [highlights])]"""
    W = words(); chunks = []; cur = []
    def flush():
        if not cur: return
        a = cur[0][0]; txt = " ".join(x[2] for x in cur)
        hl = [x[2] for x in cur if x[2].strip(".,!?").upper() in HIGHLIGHT]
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
        out.append((f(a), f(end), txt.replace("...", "…"), hl))
    return out
