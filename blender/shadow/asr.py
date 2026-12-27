import sherpa_onnx as s,numpy as np,soundfile as sf,sys,glob
D='/home/claude/asr/sherpa-onnx-whisper-base.en/';f=lambda p:sorted(glob.glob(D+p))[0]
r=s.OfflineRecognizer.from_whisper(encoder=f('*encoder.int8.onnx'),decoder=f('*decoder.int8.onnx'),tokens=f('*tokens.txt'),num_threads=2)
a,sr=sf.read(sys.argv[1]);a=a.mean(1) if a.ndim>1 else a
n=int(sr*24)
for i in range(0,len(a),n):
    q=r.create_stream();q.accept_waveform(sr,a[i:i+n].astype('float32'));r.decode_stream(q);print(q.result.text)
