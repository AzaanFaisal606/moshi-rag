# Copyright (c) Kyutai, all rights reserved.
# This source code is licensed under the license found in the
# LICENSE file in the root directory of this source tree.

from .stt import SpeechToText, STTWordMessage
from .local_stt import LocalSpeechToText

__all__ = ["GradiumSpeechToText", "LocalSpeechToText", "SpeechToText", "STTWordMessage"]


def __getattr__(name: str):
    # `gradium` is the paid-API client and is not installed; importing it
    # eagerly would make the local model unusable without a package it never
    # calls.
    if name == "GradiumSpeechToText":
        from .gradium_stt import GradiumSpeechToText
        return GradiumSpeechToText
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
