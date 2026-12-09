"""Example job: a 20 s use-case video with a before/after wipe hook, three numbered steps and an end card.
Copy it next to your recordings, rename it (e.g. autosync_v1.py), change the paths, times, camera boxes and copy,
then run:  python3 <kit>/build.py autosync_v1

Times are seconds. Camera boxes are [x, y, w] in native recording px (height follows 16:9).
Measure positions on a grid sheet first:  python3 tools/sheet.py rec/demo.mp4 grid.jpg --grid 1 5 9 13"""
import os
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = ROOT + '/rec/demo.mp4'              # the screen recording
SRC48 = ROOT + '/rec/demo48.wav'          # ffmpeg -i rec/demo.mp4 -vn -ac 2 -ar 48000 rec/demo48.wav
OUTNAME = 'Feature how-to XXs v1.mp4'
LUFS = -16.0; REF = (12.0, 16.0)          # a span of the recording used as the loudness reference

FULL = [0, 0, 1920]                       # whole recording (set to its native width)
PANEL = [960, 120, 900]                   # zoom on the product panel
H = 6.0                                   # hook length: 2 s before, line sweeps 2.0-3.1, result plays to 6.0
SW0, SWD = 2.0, 1.1
REMAPS = {
    'after':  dict(knots=[[0, 12.0], [H, 12.0 + H]], cam=[[0, FULL], [H, FULL]]),   # the result, with sound
    'before': dict(knots=[[0, 1.0], [H, 1.0 + H]], cam=[[0, FULL], [H, FULL]]),     # the same shot before the product
    'steps':  dict(knots=[[0, 4.0], [1.5, 5.5], [3.0, 9.0], [6.0, 12.0]],           # a 2.3x ramp through the waiting part
                   cam=[[0, FULL], [0.5, PANEL], [4.5, PANEL], [5.2, FULL], [6.0, FULL]]),
}
ORDER = [('sweep', 'after', 'before', SW0, SWD), ('remap', 'steps'), ('end', 2.4)]
OFFS = {'after': 0, 'steps': H}
ENDT = H + 6.0; DUR = round(ENDT + 2.4, 3)
OUTNAME = OUTNAME.replace('XX', str(int(round(DUR))))
END = ['Acme Studio', 'Now on Mac and Windows', 'acme.example']    # label, line, url (optional 4th: light|dark|white)
MUSIC = None                              # ROOT + '/music.wav' (a supplied, cleared track); MUSIC_AT = offset in s
AUDIO = [dict(src=[12.0, 12.0 + H - 2.05], at=2.05, fi=0.45, fo=0.3, lufs=-16),
         dict(src=[9.0, 12.0], at='seg:steps', fi=0.1, fo=0.3, lufs=-17)]
METER_ACTIVE = [(2.05, H), (H + 3.0, H + 6.0)]
METER_SILENT = [(0, 2.05), (H, H + 3.0), (H + 6.0, DUR)]


def events():
    return [
        # hook: from this (before) -> line sweep -> to this (after)
        dict(type='spot', t0=-0.6, t1=SW0 + 0.05, rect=[560, 260, 800, 560], opacity=0.45, fi=0.25, fo=0.2),
        dict(type='sweep', tin=-0.6, tout=H - 0.1, t0=SW0, dur=SWD, at=[600, 300], before='Before', after='Acme Studio', big=True, icon='mute'),
        dict(type='bigtext', t0=0.1, t1=SW0 + 0.15, text='From this.', y=880, size=132, top=True),
        dict(type='bigtext', t0=SW0 + 0.95, t1=H - 0.1, text='To this, in seconds.', y=880, size=132, top=True),
        dict(type='callout', t0=SW0 + 1.15, t1=H - 0.1, at=[960, 540], text='Fixed.', side='right', dx=120, dy=110),
        # steps
        dict(type='wipe', t0=H - 0.3, t1=H, t2=H + 0.3, color='#BFE3FF', from_='right'),
        dict(type='caption', t0=H + 0.3, t1=H + 1.9, num='1', text='Open the panel.', pos='top'),
        dict(type='spot', t0=H + 0.6, t1=H + 1.8, rect=[1100, 400, 600, 120], opacity=0.5, radius=12, ring=True, fi=0.2, fo=0.15),
        dict(type='caption', t0=H + 2.0, t1=H + 3.4, num='2', text='Click Generate.', pos='top'),
        dict(type='pulse', t0=H + 2.4, t1=H + 2.9, at=[1400, 640], size=110),
        dict(type='caption', t0=H + 3.5, t1=H + 5.9, num='3', text='Drop it on the timeline.', pos='top'),
        dict(type='callout', t0=H + 3.7, t1=H + 5.8, at=[700, 860], text='Synced.', side='right', dx=120, dy=-110),
        dict(type='wipe', t0=H + 5.7, t1=H + 6.0, t2=H + 6.0, color='#FFFFFF', from_='right'),
    ]
