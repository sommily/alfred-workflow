# -*- coding: utf-8 -*-
__author__ = "Zhou Jiaji"

import os
import sys
import json

from google.cloud import translate_v2 as translate

credential_path = os.getenv("credential_file") or "./credentials.json"
os.environ['GOOGLE_APPLICATION_CREDENTIALS'] = credential_path
credential_key = json.load(open(credential_path))

translate_client = translate.Client()

ERROR_MSG = json.dumps({"items": [{"title": "不支持输入的语言"}]})
SUPPORTED_LANGUAGES = ['en', 'zh-CN', 'th']


def translate(text=None, target=None):
    translated_result = translate_client.translate(text, target_language=target)
    translated_text = translated_result['translatedText']
    return translated_text


def generate_result(original_text="", target_source=None):
    if target_source is None:
        target_source = []

    res = []
    for _target in target_source:
        _text = translate(text=original_text, target=_target)

        res.append({
            "title": _text,
            "target": _target
        })

    return res


def detect_language(text):
    if text is None:
        return None

    _ = translate_client.detect_language(values=text)
    source = _.get("language", None)
    return source


def save_tmp_file(result):
    p = os.path.curdir
    with open(os.path.join(p, 'tmp.json'), 'w') as f:
        json.dump(result, f)


if __name__ == "__main__":
    args = sys.argv
    origin_text = args.pop(1)

    origin_source = str(detect_language(text=origin_text))
    if origin_source is None or origin_source not in SUPPORTED_LANGUAGES:
        print(ERROR_MSG)
        sys.exit(0)

    SUPPORTED_LANGUAGES.remove(origin_source)
    target_language = SUPPORTED_LANGUAGES

    result = generate_result(original_text=origin_text, target_source=target_language)

    alfred_result = {"items": []}
    for _ in result:
        alfred_result["items"].append({
            "title": f'{_["target"]}: {_["title"]}',
            "arg": _["title"],
            "mods": {
                "alt":
                    {
                        "subtitle": f'📣 {_["title"]}',
                        "arg": _["title"],
                        "valid": True
                    }
            }
        })

    save_tmp_file(result=result)
    print(json.dumps(alfred_result, indent=4))
