"""Find where the presenter is nodding (to pick listen spans that are already moving when the music starts).
usage: python3 nod.py SRC_DIR YUNET_ONNX CLIP_ID START END
Face centre y at 10 fps on a 432 px wide copy; bob = std of the frame-to-frame change over a 1 s window.
Typical readings: strong nods 18-28, sitting still 3-5."""
import cv2, numpy as np, subprocess, glob, os, sys
D, M, c, a, b = sys.argv[1], sys.argv[2], sys.argv[3], float(sys.argv[4]), float(sys.argv[5]); G = os.environ.get('TAKE_GLOB', 'DJI_*_{c}_D')
f = (glob.glob(f"{D}/{G.format(c=c)}.[mM][pP]4") + glob.glob(f"{D}/{G.format(c=c)}.[mM][oO][vV]"))[0]
nw, nh = map(int, subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', f], capture_output=True, text=True).stdout.strip().split(','))
W = 432; H = round(W * nh / nw / 2) * 2; k = nw / W
det = cv2.FaceDetectorYN.create(M, "", (W, H), 0.6, 0.3, 5000)
p = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{a:.2f}", "-t", f"{b - a:.2f}", "-i", f, "-map", "0:v:0", "-vf", f"fps=10,scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
fr = np.frombuffer(p.stdout, np.uint8).reshape(-1, H, W, 3); cy = []
for im in fr:
    _, fs = det.detect(im); cy.append(float(fs[0][1] + fs[0][3] / 2) if fs is not None and len(fs) else np.nan)
cy = np.array(cy); d = np.diff(cy)
for i in range(0, len(d) - 9, 5):
    w = d[i:i + 10]; bob = float(np.nanstd(w)) if np.isfinite(w).sum() > 5 else float('nan')
    print(f"{a + i / 10:7.1f}-{a + i / 10 + 1:6.1f} s  bob {bob:5.1f}  {'#' * int(min(40, 1.5 * (bob if bob == bob else 0)))}")
