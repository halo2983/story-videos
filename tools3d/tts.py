import sherpa_onnx as s,numpy as np,os
D=os.path.dirname(os.path.realpath(__file__))+'/sherpa-onnx-supertonic-3-tts-int8-2026-05-11/'
c=s.OfflineTtsConfig();c.model.supertonic=s.OfflineTtsSupertonicModelConfig(D+'duration_predictor.int8.onnx',D+'text_encoder.int8.onnx',D+'vector_estimator.int8.onnx',D+'vocoder.int8.onnx',D+'tts.json',D+'unicode_indexer.bin',D+'voice.bin');c.model.num_threads=2
T=s.OfflineTts(c)
def say(text,sid,speed=1.05,steps=16):
    g=s.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={'lang':'en'} if hasattr(g,'extra') else None
    a=T.generate(text,g);return np.array(a.samples,dtype=np.float32),a.sample_rate
