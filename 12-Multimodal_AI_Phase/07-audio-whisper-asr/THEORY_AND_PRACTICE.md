# Topic 07: Audio & Whisper ASR

## 1. High-Level Theory: Hearing via Seeing
How does an AI "hear" an audio file?
Audio is stored as a 1D array of numbers representing sound wave amplitudes (e.g., `[0.01, 0.05, -0.02...]`). Transformers are terrible at processing long 1D sequences of raw numbers. 

To solve this, researchers use a mathematical trick called the **Fast Fourier Transform (FFT)**. They convert the 1D audio wave into a 2D image called a **Mel-Spectrogram**. The X-axis is time, the Y-axis is frequency, and the color is volume.
Once the audio is an image, we can just feed it into a standard Transformer (just like a Vision Transformer)!

### OpenAI Whisper
OpenAI released **Whisper**, an Automatic Speech Recognition (ASR) system. It takes the Mel-Spectrogram of a 30-second audio clip, feeds it into an Encoder-Decoder Transformer, and predicts the English text token by token. Because it was trained on 680,000 hours of multilingual audio, it has zero-shot translation capabilities and is highly robust to background noise.

## 2. Industry Frameworks: `WhisperProcessor`
In production, we use HuggingFace's `WhisperProcessor`. The processor handles the complex math of taking a `.wav` or `.mp3` file, sampling it exactly at 16,000 Hz, and converting it into the 2D Mel-Spectrogram tensor required by the model.

## 3. The Worst-Case Scenarios 🚩

> [!CAUTION]
> **The 16kHz Sampling Mismatch**
> Whisper is hardcoded to expect audio sampled at exactly 16,000 Hz. If a user uploads a high-fidelity podcast recorded at 44,100 Hz, and you pass that raw array directly to the Whisper Processor, the model will hallucinate gibberish or output nothing.
> **Production Fix:** You MUST use an audio library like `librosa` or `torchaudio` to strictly resample every incoming audio file to 16,000 Hz before processing.

## 4. Practice Lab
The `production_whisper.py` file demonstrates how to load an audio waveform, extract its features into a Mel-Spectrogram, and use a pre-trained Whisper model to transcribe the speech to text.
