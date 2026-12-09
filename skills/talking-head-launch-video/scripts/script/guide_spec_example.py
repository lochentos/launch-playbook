# Timing-guide spec for a presenter-led launch video (one row per scripted line). Row:
# (kind, line, seconds|None, [(src_in, src_out[, weight]), ...], audio, gain_dB[, bed ranges][, card text])
#   kind   VO | REACT | MUSIC (listen, no VO) | CAM (on camera, no footage) | TITLE | END
#   None   = slot length from the word count at WPS;  weight = share of the slot for that source piece (pieces get sped up)
#   audio  full (source audio at gain) | duck (-12 dB under the line) | bed (bed ranges at -12 dB, fades out) | none
# Times are seconds in the clean screen recording. Build: python3 guide_build.py guide_spec_example.py SRC.mp4 guide.mp4
WPS = 4.0
CARDS = {"TITLE": "TITLE CARD\nAcme Studio in your editor", "CAM": "YOU ON CAMERA", "END": "END CARD\nAcme Studio\nacme.example/studio"}
ROWS = [
 # HOOK - original -> tool -> result -> remark
 ("MUSIC", "(listen - the original plays)", 1.0, [(30.0, 31.0)], "full", 0),
 ("VO", "So this is the original take,", 1.5, [(31.0, 32.5)], "duck", 0),
 ("VO", "and I ran it through this,", 1.5, [(60.0, 62.0, 0.6), (75.0, 76.5, 0.4)], "bed", 0, [(32.5, 34.0)]),
 ("VO", "and got a finished clip out of it.", 2.0, [(120.0, 122.0)], "duck", 0),
 ("MUSIC", "(listen - the result plays)", 2.0, [(122.0, 124.0)], "full", 0),
 ("REACT", "Pretty good for one rough take.", 1.6, [(124.0, 125.6)], "full", 0),
 # INTRO
 ("CAM", "Hey, I'm [name] from Acme, and today we're launching Acme Studio, right inside your editor.", 4.5, [], "bed", 0,
  [(124.0, 128.5)], "YOU ON CAMERA\n+ title: Acme Studio in your editor"),
 # 1 OF 2
 ("VO", "First, here's a clip with a problem I want to fix.", None, [(10, 16)], "none", 0),
 ("MUSIC", "(listen - the problem plays)", 2.5, [(16.0, 18.5)], "full", 0),
 ("VO", "I drag it from my timeline into the panel and then hit Generate.", None, [(40, 52)], "none", 0),
 ("MUSIC", "(listen - the result plays)", 1.8, [(70.0, 71.8)], "full", 0),
 ("REACT", "Ooh, that's pretty good.", 1.2, [(71.8, 73.0)], "full", 0),
 # CLOSE
 ("CAM", "Acme Studio, for Mac and Windows. Out now.", 2.4, [], "bed", 0, [(124.0, 126.4)]),
 ("CAM", "To try it out, check the comments.", 2.0, [], "bed", 0, [(126.4, 128.4)]),
 ("END", "(end card)", 2.4, [], "bed", 0, [(128.4, 130.8)]),
]
