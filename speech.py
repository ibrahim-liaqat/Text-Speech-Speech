import os
import whisper
from TTS.api import TTS

os.environ["COQUI_TOS_AGREED"] = "1"

# 1. Load Whisper ASR
asr_model = whisper.load_model("base")

# 2. Load Coqui TTS with voice cloning
tts_model = TTS("tts_models/multilingual/multi-dataset/xtts_v2", gpu=False)

def speech_to_speech(input_audio, voice_sample, output_audio):
    # Step 1: Speech -> Text
    result = asr_model.transcribe(input_audio)
    text = result["text"]
    print(f"📝 Transcribed text: {text}")

    # Step 2: Text -> Speech (in your cloned voice)
    tts_model.tts_to_file(
        text=text,
        file_path=output_audio,
        speaker_wav=voice_sample,
        language="en"
    )
    print(f"✅ Converted speech saved to {output_audio}")

if __name__ == "__main__":
    input_audio = r"C:\Users\Lenovo\Desktop\FiveAbs\OpenVoice\myvoice.wav"   # 🎤 input speech
    voice_sample = r"C:\Users\Lenovo\Desktop\FiveAbs\OpenVoice\myvoice.wav" # 👤 voice reference
    output_audio = r"C:\Users\Lenovo\Desktop\FiveAbs\OpenVoice\converted.wav"

    speech_to_speech(input_audio, voice_sample, output_audio)
