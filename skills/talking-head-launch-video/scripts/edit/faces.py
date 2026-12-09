"""Face track per talking-head clip (YuNet, 2 fps) -> TAKES_DIR/faces.json {clip: [[t, cx, cy, w], ...]} in native px.
usage: python3 faces.py SRC_DIR TAKES_DIR YUNET_ONNX CLIP_ID [CLIP_ID ...]
  YUNET_ONNX  face_detection_yunet_2023mar.onnx from github.com/opencv/opencv_zoo (models/face_detection_yunet)
  needs:      pip install opencv-python-headless
build.py turns the median face of each continuous run into one bubble crop."""
import cv2, numpy as np, subprocess, glob, json, os, sys
D, T, M = sys.argv[1], sys.argv[2], sys.argv[3]; G = os.environ.get('TAKE_GLOB', 'DJI_*_{c}_D')
P = f"{T}/faces.json"; out = json.load(open(P)) if os.path.exists(P) else {}
for c in sys.argv[4:]:
    f = (glob.glob(f"{D}/{G.format(c=c)}.[mM][pP]4") + glob.glob(f"{D}/{G.format(c=c)}.[mM][oO][vV]"))[0]
    nw, nh = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().split(','))
    W = 432; H = round(W * nh / nw / 2) * 2; k = nw / W
    det = cv2.FaceDetectorYN.create(M, "", (W, H), 0.6, 0.3, 5000)
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", f, "-map", "0:v:0", "-vf", f"fps=2,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3); rows = []
    for i, im in enumerate(fr):
        _, fs = det.detect(im)
        if fs is not None and len(fs): x, y, w, h = fs[0][:4]; rows.append([i / 2, float(x + w / 2) * k, float(y + h / 2) * k, float(w) * k])
        else: rows.append([i / 2, None, None, None])
    out[c] = rows; a = np.array([r[1:] for r in rows if r[1] is not None])
    print(c, len(rows), 'frames', len(a), 'faces', 'cx %.0f cy %.0f w %.0f (medians, native px)' % tuple(np.median(a, 0)) if len(a) else '')
json.dump(out, open(P, 'w'))
