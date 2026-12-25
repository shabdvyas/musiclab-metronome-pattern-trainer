"""Polyrhythm and accent-pattern practice schedules."""
from math import gcd

def polyrhythm(a, b, bpm, bars=1):
    """Events for a-against-b in one bar; returns sorted (time_s, hand)."""
    bar_seconds = 60 / bpm * 4  # 4/4 bar
    events = []
    for bar in range(bars):
        offset = bar * bar_seconds
        for i in range(a):
            events.append((offset + i * bar_seconds / a, "R"))
        for j in range(b):
            events.append((offset + j * bar_seconds / b, "L"))
    return sorted(events), bar_seconds

def accent_grid(bpm, beats=4, subdivisions=4, accents=(0,)):
    beat_s = 60 / bpm
    rows = []
    for beat in range(beats):
        for sub in range(subdivisions):
            t = (beat + sub / subdivisions) * beat_s
            mark = "ACCENT" if sub in accents and beat % 2 == 0 else \
                   "accent" if sub in accents else "."
            rows.append((t, beat + 1, sub + 1, mark))
    return rows

if __name__ == "__main__":
    for a, b in [(3, 2), (4, 3), (5, 4)]:
        events, bar_s = polyrhythm(a, b, bpm=90)
        together = sum(1 for t, _ in events
                       if sum(1 for t2, _ in events if abs(t - t2) < 1e-9) > 1)
        line = " ".join(f"{h}@{t*1000:.0f}ms" for t, h in events)
        print(f"{a}:{b} at 90 BPM (bar {bar_s:.2f}s, cycle lcm {a*b//gcd(a,b)}): {line}")
        print(f"  hands coincide on {together // 2} point(s) per bar")
    print("\n16th-note accent drill at 100 BPM (accent 1st 16th):")
    for t, beat, sub, mark in accent_grid(100, accents=(0,)):
        if sub == 1:
            print(f"  beat {beat} at {t:.2f}s  {mark}")
