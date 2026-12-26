"""Common interface every TTS engine implements."""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable


@dataclass
class Voice:
    id: str
    label: str
    gender: str = ""
    note: str = ""


class TTSError(RuntimeError):
    pass


class Cancelled(Exception):
    """Raised by `synth` when the caller asked it to stop part-way."""


def never_cancelled() -> bool:
    return False


class Engine:
    """A speech backend.

    `synth` must write a single decodable audio file to `out_path` (any format
    ffmpeg can read) and raise TTSError on failure so the caller can retry.
    """

    id: str = ""
    label: str = ""
    description: str = ""
    needs_network: bool = False

    def available(self) -> tuple[bool, str]:
        """Return (usable, reason-if-not)."""
        return True, ""

    def voices(self) -> list[Voice]:
        raise NotImplementedError

    def default_voice(self) -> str:
        voices = self.voices()
        return voices[0].id if voices else ""

    def synth(self, text: str, out_path: str, voice: str,
              rate: int = 0, pitch: int = 0,
              cancelled: Callable[[], bool] = never_cancelled) -> None:
        """Speak `text` into `out_path`. rate/pitch are percentages, 0 = natural.

        Slow engines should poll `cancelled` and raise Cancelled once it is true.
        Ones that ignore it still work, but a cancel waits for the current chunk.
        """
        raise NotImplementedError
