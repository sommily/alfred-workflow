# -*- coding: utf-8 -*-
__author__ = "Zhou Jiaji"

import os
import sys
import json

from google.cloud import texttospeech
from google.cloud.texttospeech import SsmlVoiceGender

credential_path = os.getenv("credential_file") or "./credentials.json"
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credential_path
credential_key = json.load(open(credential_path))

speech_client = texttospeech.TextToSpeechClient()


def generate_audio(text, target_source):
    synthesis_input = texttospeech.SynthesisInput(text=text)
    voice = texttospeech.VoiceSelectionParams(language_code=target_source, ssml_gender=SsmlVoiceGender.NEUTRAL)
    audio_config = texttospeech.AudioConfig(audio_encoding=texttospeech.AudioEncoding.MP3)
    response = speech_client.synthesize_speech(input=synthesis_input, voice=voice, audio_config=audio_config)

    audio_filename = f"output_{target_source}.mp3"
    with open(audio_filename, "wb") as out:
        out.write(response.audio_content)

    return audio_filename


if __name__ == "__main__":

    args = sys.argv
    target_title = args.pop(1)

    p = os.path.curdir
    result = []
    with open(os.path.join(p, 'tmp.json'), 'r') as f:
        result = json.load(f)

    for _ in result:
        if target_title == str(_["title"]):
            generate_audio(text=str(_["title"]), target_source=_["target"])
            print(_["target"])
