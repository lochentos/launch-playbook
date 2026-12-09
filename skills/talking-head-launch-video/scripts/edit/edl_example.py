# Example EDL for build.py: a presenter-led launch video cut from line-by-line talking-head takes over a clean
# screen recording. Copy it, keep the header, and edit only SCREEN, the geometry, the camera presets and SHOTS.
#
# SHOT keys
#   id      unique name (H = hook, I = intro, C/D = chapters, E = outro, END = end card)
#   face    (clip, in, out) seconds in the take; plays at 1x and sets the shot length. A shot continuing the same take
#           (same clip, in == previous out) shares one bubble crop and one voice span - no cut, no reframe, no fade
#   voice   1 = play the presenter's audio for the span (otherwise they are listening / nodding)
#   size    s = small bubble (default), p = punch-in for reactions and key lines, L = presenter layout (intro / outro)
#   scr     [(src_in, src_out|None, camera, weight), ...] fitted into the shot (None = play 1x); 'cont' = keep playing the previous piece at 1x
#   aud     (src_in|'cont', mode) audio from the screen recording: full 0 / duck -14 / react -4 / bed -16 / bedout (fades) / under -8 dB
#   lab     (text, 'orig'|'res') playback label; carries on through the following react shot
#   badge   1 = product sticker on the window during an action and its result
#   ch      chapter number (header chip "1 of 2" + line from CFG.chapters in make_scene.py)
#   layout  'hook' | 'intro' | 'outro' | 'end' (default: screen)       kind 'pres' = presenter layout, 'end' = end card
#   sub     caption chunks in spoken order, verbatim (aligned to Whisper word starts by build.py)
#   cta     1 = show the outro's last line ("-> link in the comments")    fz  bubble crop zoom (<1 = wider)
SCREEN = "clean recording.mp4"     # the screen recording with the maker's mic muted
TAKE_GLOB = "TAKE_{c}"             # clip id -> file stem (a DJI camera names takes like DJI_*_{c}_D)
FACE_NATIVE_W = 1080               # talking-head native width (9:16 takes)
CROP = (0, 0, 1920, 1080)          # app window inside the recording (x, y, w, h)
PW, PH = 1920, 1080                # screen proxy, same aspect as CROP
FW, FH = 810, 1440                 # face proxy (9:16 takes)
# camera presets (cx, cy, zoom) in screen-proxy px, read off a gridded proxy frame; zoom 1 = whole window
C = dict(
    whole=(960, 540, 1.0), panel=(1400, 500, 1.6), timeline=(900, 860, 1.4), result=(960, 420, 1.3),
)
SHOTS = [
    # HOOK - one continuous run of take 0001
    dict(id='H1', face=('0001', 1.20, 2.20), size='s', scr=[(30.0, None, 'whole')], lab=('Original take', 'orig'), aud=(30.0, 'full'), layout='hook'),
    dict(id='H2', face=('0001', 2.20, 4.10), voice=1, size='s', scr='cont', aud=('cont', 'duck'), layout='hook', sub=["So this is the original take,"]),
    dict(id='H3', face=('0001', 4.10, 5.60), voice=1, size='s', scr=[(60.0, 62.0, 'panel', 0.6), (75.0, 76.5, 'panel', 0.4)], badge=1, aud=('cont', 'duck'), layout='hook', sub=["and I ran it through this,"]),
    dict(id='H4', face=('0001', 5.60, 7.60), voice=1, size='s', scr=[(120.0, None, 'result')], aud=(120.0, 'duck'), layout='hook', sub=["and got a finished clip out of it."]),
    dict(id='H5', face=('0001', 7.60, 9.60), size='s', scr='cont', lab=('Finished clip', 'res'), aud=('cont', 'full'), layout='hook'),
    dict(id='H6', face=('0001', 9.60, 11.20), voice=1, size='p', scr='cont', aud=('cont', 'react'), layout='hook', sub=["Pretty good for one rough take."]),
    # INTRO
    dict(id='I1', face=('0002', 3.00, 7.50), voice=1, size='L', aud=('cont', 'bed'), layout='intro', kind='pres',
         sub=["Hey, I'm [name] from Acme,", "and today we're launching", "Acme Studio, right inside your editor."]),
    # CHAPTER 1
    dict(id='C1', face=('0003', 2.10, 5.00), voice=1, size='s', ch=1, scr=[(10.0, 16.0, 'whole')], sub=["First, here's a clip", "with a problem I want to fix."]),
    dict(id='C2', face=('0003', 6.00, 8.50), size='s', ch=1, scr=[(16.0, None, 'whole')], lab=('The problem', 'orig'), aud=(16.0, 'full')),
    dict(id='C3', face=('0004', 1.50, 5.20), voice=1, size='s', ch=1, scr=[(40.0, 45.0, 'timeline', 0.45), (46.0, 52.0, 'panel', 0.55)], badge=1,
         sub=["I drag it from my timeline", "into the panel", "and then hit Generate."]),
    dict(id='C4', face=('0004', 9.00, 10.80), size='s', ch=1, scr=[(70.0, None, 'result')], lab=('The result', 'res'), badge=1, aud=(70.0, 'full')),
    dict(id='C5', face=('0004', 10.80, 12.20), voice=1, size='p', ch=1, scr='cont', badge=1, aud=('cont', 'react'), sub=["Ooh, that's pretty good."]),
    # OUTRO
    dict(id='E1', face=('0005', 2.00, 5.40), voice=1, size='L', aud=('cont', 'bed'), layout='outro', kind='pres', sub=["Acme Studio,", "for Mac and Windows.", "Out now."]),
    dict(id='E2', face=('0006', 1.80, 3.60), voice=1, size='L', aud=('cont', 'bed'), layout='outro', kind='pres', cta=1, fz=0.88, sub=["To try it out, check the comments."]),
    dict(id='END', dur=2.4, aud=('cont', 'bedout'), layout='end', kind='end'),
]
BEAT_LOOP = (124.0, 128.0)         # whole bars of the result, looped under the intro and outro bed
