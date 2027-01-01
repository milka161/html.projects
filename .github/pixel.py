"""The letters, colors and frames that all pictures of the profile share"""
import base64, io, os
here = os.path.dirname(os.path.abspath(__file__))

# 9 rows per letter: 7 above the line, 2 below
G = {
 'a': "|| ##|   #| ###|#  #| ###", 'b': "#|#|###|#  #|#  #|#  #|###", 'c': "|| ###|#|#|#| ###", 'd': "   #|   #| ###|#  #|#  #|#  #| ###", 'e': "|| ##|#  #|####|#| ###",
 'f': " ##|#|###|#|#|#|#", 'g': "|| ###|#  #|#  #|#  #| ###|   #|###", 'h': "#|#|###|#  #|#  #|#  #|#  #", 'i': "#||#|#|#|#|#", 'j': "  #||  #|  #|  #|  #|  #|# #| #",
 'k': "#|#|#  #|# #|##|# #|#  #", 'l': "#|#|#|#|#|#|#", 'm': "||####|# # #|# # #|# # #|# # #", 'n': "||###|#  #|#  #|#  #|#  #", 'o': "|| ##|#  #|#  #|#  #| ##",
 'p': "||###|#  #|#  #|#  #|###|#|#", 'q': "|| ###|#  #|#  #|#  #| ###|   #|   #", 'r': "||# ##|##|#|#|#", 's': "|| ###|#| ##|   #|###", 't': " #| #|###| #| #| #|  #",
 'u': "||#  #|#  #|#  #|#  #| ###", 'v': "||#   #|#   #| # #| # #|  #", 'w': "||# # #|# # #|# # #|# # #| # #", 'x': "||#   #| # #|  #| # #|#   #", 'y': "||#  #|#  #|#  #|#  #| ###|   #|###",
 'z': "||####|   #| ##|#|####", '-': "||||###", '.': "||||||#", ',': "|||||| #| #|#", ' ': "  ",
 '0': " ##|#  #|#  #|#  #|#  #|#  #| ##", '1': " #|##| #| #| #| #|###", '2': " ##|#  #|   #|  #| #|#|####", '3': "###|   #|   #| ##|   #|   #|###", '6': " ##|#|#|###|#  #|#  #| ##",
 '4': "#  #|#  #|#  #|####|   #|   #|   #", '5': "####|#|###|   #|   #|   #|###", '7': "####|   #|   #|  #|  #| #| #", '8': " ##|#  #|#  #| ##|#  #|#  #| ##", '9': " ##|#  #|#  #| ###|   #|   #| ##",
 '+': "||  #|  #|#####|  #|  #", ':': "|||#|||#", "'": "#|#", '_': "||||||####", '/': "    #|   #|   #|  #| #| #|#", '!': "#|#|#|#|#||#",}
G = {c: [r.ljust(max(map(len, g.split('|')))) for r in (g.split('|') + [''] * 9)[:9]] for c, g in G.items()}

THEMES = {
 'day': dict(frame="#c98a3c", edge="#8a5a2b", panel="#f8ecc9", low="#eddcae", letter="#c9403c", light="#e8695c", shade="#8e2830", text="#4a3a30"),
 'night': dict(frame="#254a57", edge="#17303f", panel="#0f1c30", low="#0b1424", letter="#ffd27a", light="#fff0bf", shade="#c98a3c", text="#cfe0ea")}
C = 4                           # size of one cell of the frame

def width(s): return sum(len(G[c][0]) + 1 for c in s) - 1

def letters(s, x, y, u, cols):
    """Text in cells of size u. With three colours it gets a lit and a shaded edge like the header."""
    runs = {}
    for ch in s:
        g = G[ch]; w = len(g[0])
        for j in range(9):
            for i in range(w):
                if g[j][i] != '#': continue
                X, Y = x + i * u, y + j * u; runs.setdefault(cols[0], []).append(f"M{X} {Y}h{u}v{u}h-{u}z")
                if len(cols) == 3:
                    if j == 0 or g[j - 1][i] != '#': runs.setdefault(cols[1], []).append(f"M{X} {Y}h{u}v1.5h-{u}z")
                    if j == 8 or g[j + 1][i] != '#': runs.setdefault(cols[2], []).append(f"M{X} {Y + u - 1.5}h{u}v1.5h-{u}z")
        x += (w + 1) * u
    return "".join(f'<path fill="{c}" d="{"".join(runs[c])}"/>' for c in cols if c in runs)

def notched(x, y, w, h, n, col):
    """A box whose corners are cut in n steps."""
    p = [f"M{x + n * C} {y}H{x + w - n * C}"] + [f"v{C}h{C}"] * n + [f"V{y + h - n * C}"] + [f"h-{C}v{C}"] * n + [f"H{x + n * C}"] + [f"v-{C}h-{C}"] * n + [f"V{y + n * C}"] + [f"h{C}v-{C}"] * n
    return f'<path fill="{col}" d="{"".join(p)}z"/>'

def box(W, H, t):
    """The frame every card has."""
    return [notched(0, 0, W, H, 2, t['edge']), notched(C, C, W - 2 * C, H - 2 * C, 1, t['frame']), notched(2 * C, 2 * C, W - 4 * C, H - 4 * C, 0, t['panel']),
            f'<path fill="{t["low"]}" d="M{2 * C} {H - 4 * C}h{W - 4 * C}v{2 * C}h-{W - 4 * C}z"/>']

def jpeg(pic, x, y, w, h):
    buf = io.BytesIO(); pic.save(buf, "JPEG", quality=88, subsampling=0); data = base64.b64encode(buf.getvalue()).decode()
    return f'<image x="{x}" y="{y}" width="{w}" height="{h}" preserveAspectRatio="none" href="data:image/jpeg;base64,{data}"/>'

def title(t): return [t['letter'], t['light'], t['shade']]

def save(name, theme, W, H, label, out, folder=os.path.join(here, "cards")):
    os.makedirs(folder, exist_ok=True)
    svg = f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-label="{label}">{"".join(out)}</svg>'
    open(os.path.join(folder, f"{name}-{theme}.svg"), "w", encoding="utf-8", newline="\n").write(svg); print(name, theme, W, H, len(svg) // 1024, "KB")
