"""
🎵 MP3 Volume Normalizer
優雅的音頻正規化工具
"""

__version__ = "1.0.0"
__author__ = "MP3 Volume Normalizer Team"

from .normalizer import AudioNormalizer, AudioProcessingError, FFmpegNotFoundError
from .gui import NormalizerGUI

__all__ = [
    "AudioNormalizer",
    "AudioProcessingError", 
    "FFmpegNotFoundError",
    "NormalizerGUI",
]
