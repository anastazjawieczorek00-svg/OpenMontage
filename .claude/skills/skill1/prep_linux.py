#!/usr/bin/env python3
"""
prep_linux.py - linuksowy odpowiednik macOS-owych `seg.swift` i `face.swift`.
Bez zaleznosci Apple: faster-whisper (transkrypcja), rembg (maski), mediapipe/OpenCV (twarz), ffmpeg.

usage:
  python prep_linux.py words SRC.mov OUT/words.json [model=large-v3]
  python prep_linux.py masks SRC.mov OUT/masks
  python prep_linux.py faces SRC.mov OUT/faces.json [OUT/masks]
"""
import sys, os, json, subprocess, urllib.request

def probe_size(video):
    j = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0",
                                            "-show_entries", "stream=width,height", "-of", "json", video]))
    v = j["streams"][0]
    return int(v["width"]), int(v["height"])

def words(src, out, model="large-v3"):
    from faster_whisper import WhisperModel
    wav = out + ".16k.wav"
    subprocess.run(["ffmpeg", "-nostdin", "-y", "-loglevel", "error", "-i", src, "-vn",
                    "-ac", "1", "-ar", "16000", wav], check=True)
    m = WhisperModel(model, device="auto", compute_type="int8")
    segs, _ = m.transcribe(wav, language="pl", beam_size=5, word_timestamps=True)
    res = []
    for s in segs:
        print(f"[{s.start:6.2f}-{s.end:6.2f}] {s.text.strip()}")
        for w in s.words:
            res.append([round(w.start, 3), round(w.end, 3), w.word.strip()])
    json.dump(res, open(out, "w"), ensure_ascii=False); os.remove(wav)
    print("slow:", len(res))

def frames(video):
    import numpy as np
    W, H = probe_size(video)
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-i", video,
                          "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    n = W * H * 3
    while True:
        b = p.stdout.read(n)
        if len(b) < n: break
        yield np.frombuffer(b, dtype=np.uint8).reshape(H, W, 3)
    p.wait()

def masks(video, outdir):
    from rembg import new_session, remove
    from PIL import Image
    os.makedirs(outdir, exist_ok=True)
    sess = new_session("u2net_human_seg")
    i = 0
    for fr in frames(video):
        fn = f"{outdir}/m_{i:05d}.png"
        if not os.path.exists(fn):
            m = remove(Image.fromarray(fr), session=sess, only_mask=True, post_process_mask=True)
            m.convert("L").save(fn)
        i += 1
        if i % 100 == 0: print("maski:", i)
    print("maski gotowe:", i)

def faces(video, out, maskdir=None):
    import numpy as np
    W, H = probe_size(video)
    det = None
    try:
        import mediapipe as mp
        fd = mp.solutions.face_detection.FaceDetection(model_selection=1, min_detection_confidence=0.5)
        def det(fr, i):
            r = fd.process(fr)
            if not r.detections: return None
            b = max(r.detections, key=lambda d: d.location_data.relative_bounding_box.width).location_data.relative_bounding_box
            return [round(b.xmin * W), round(b.ymin * H), round(b.width * W), round(b.height * H)]
        print("detektor: mediapipe solutions")
    except Exception:
        det = None
    if det is None:
        try:
            import mediapipe as mp
            mpath = os.path.join(os.path.dirname(os.path.abspath(out)), "blaze_face_short_range.tflite")
            if not os.path.exists(mpath):
                urllib.request.urlretrieve("https://storage.googleapis.com/mediapipe-models/face_detector/blaze_face_short_range/float16/1/blaze_face_short_range.tflite", mpath)
            from mediapipe.tasks.python import vision, BaseOptions
            fdt = vision.FaceDetector.create_from_options(vision.FaceDetectorOptions(base_options=BaseOptions(model_asset_path=mpath), min_detection_confidence=0.5))
            def det(fr, i):
                r = fdt.detect(mp.Image(image_format=mp.ImageFormat.SRGB, data=np.ascontiguousarray(fr)))
                if not r.detections: return None
                b = max(r.detections, key=lambda d: d.bounding_box.width).bounding_box
                return [b.origin_x, b.origin_y, b.width, b.height]
            print("detektor: mediapipe tasks")
        except Exception:
            det = None
    if det is None:
        try:
            import cv2
            cc = cv2.CascadeClassifier(os.path.join(cv2.data.haarcascades, "haarcascade_frontalface_default.xml"))
            if cc.empty(): raise RuntimeError
            def det(fr, i):
                f = cc.detectMultiScale(cv2.resize(cv2.cvtColor(fr, cv2.COLOR_RGB2GRAY), (W // 2, H // 2)), 1.1, 5, minSize=(60, 60))
                if len(f) == 0: return None
                x, y, w, h = max(f, key=lambda r: r[2]); return [int(x * 2), int(y * 2), int(w * 2), int(h * 2)]
            print("detektor: opencv haar")
        except Exception:
            det = None
    if det is None:
        from PIL import Image
        md = maskdir or os.path.join(os.path.dirname(os.path.abspath(out)), "masks")
        if not os.path.isdir(md): sys.exit("Brak detektora twarzy i brak masek - najpierw uruchom: masks")
        def det(fr, i):
            fn = f"{md}/m_{i:05d}.png"
            if not os.path.exists(fn): return None
            m = np.array(Image.open(fn)) > 128
            rows = np.where(m.any(1))[0]
            if len(rows) == 0: return None
            top = rows[0]; r = min(H - 1, top + 160); cols = np.where(m[r])[0]
            if len(cols) == 0: return None
            w = int(cols[-1] - cols[0]); return [int(cols[0]), int(top), w, int(w * 1.3)]
        print("detektor: z masek postaci (glowa = gora maski)")
    res, last = [], None
    for i, fr in enumerate(frames(video)):
        b = det(fr, i); res.append(b if b else last); last = b or last
    first = next((r for r in res if r), [round(W * .31), round(H * .22), round(W * .37), round(H * .27)])
    res = [r or first for r in res]
    json.dump(res, open(out, "w")); print("twarze:", len(res), "klatek")

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit(__doc__)
    cmd = sys.argv[1]
    if cmd == "words": words(*sys.argv[2:])
    elif cmd == "masks": masks(sys.argv[2], sys.argv[3])
    elif cmd == "faces": faces(sys.argv[2], sys.argv[3], sys.argv[4] if len(sys.argv) > 4 else None)
    else: sys.exit(__doc__)
