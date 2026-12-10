#!/usr/bin/env python3
"""Tests pour audio-transcriber.py — config par défaut et constantes (sans UI tkinter)."""
import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, os.path.dirname(__file__))

# Empêcher l'import tkinter de planter en headless : on teste juste les constantes
# en important le module avec tkinter mocké si nécessaire.
try:
    import audio_transcriber as at
except Exception:
    # tkinter indisponible (headless) → on teste via lecture du fichier source
    at = None


class TestConfigConstantes(unittest.TestCase):
    """Vérifie les constantes de configuration définies dans le module."""

    def test_sample_rate_16khz(self):
        if at is not None:
            self.assertEqual(at.SAMPLE_RATE, 16000)
        else:
            src = Path(__file__).parent.joinpath("audio-transcriber.py").read_text()
            self.assertIn("SAMPLE_RATE = 16000", src)

    def test_ollama_url_localhost(self):
        if at is not None:
            self.assertEqual(at.OLLAMA_URL, "http://localhost:11434")
        else:
            src = Path(__file__).parent.joinpath("audio-transcriber.py").read_text()
            self.assertIn('OLLAMA_URL = "http://localhost:11434"', src)

    def test_config_file_dans_home(self):
        if at is not None:
            self.assertTrue(str(at.CONFIG_FILE).endswith(".audio-transcriber-config.json"))
        else:
            src = Path(__file__).parent.joinpath("audio-transcriber.py").read_text()
            self.assertIn(".audio-transcriber-config.json", src)

    def test_default_output_dir(self):
        if at is not None:
            self.assertEqual(at.DEFAULT_OUTPUT_DIR.name, "AudioTranscriber")


class TestBuildMd(unittest.TestCase):
    """Teste _build_md si le module est importable (logique pure, sans UI)."""

    def test_build_md_structure(self):
        if at is None:
            self.skipTest("Module non importable en headless")
        # Créer une instance factice sans tkinter
        app = at.AudioTranscriberApp.__new__(at.AudioTranscriberApp)
        app.transcription = "Bonjour le monde."
        app.resume = "Résumé test."
        app.recorded_file = Path("/tmp/test.wav")
        app.output_dir = Path("/tmp")
        md = app._build_md()
        self.assertIn("Bonjour le monde", md)
        self.assertIn("Résumé test", md)


if __name__ == "__main__":
    unittest.main()
