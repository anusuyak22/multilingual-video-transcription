# Technical notes and troubleshooting

## Faster-Whisper

Faster-Whisper is an implementation of Whisper using CTranslate2. It performs automatic speech recognition and returns timestamped segments. The script uses `task="transcribe"` so the output remains in the spoken language rather than being translated to English.

## Model size

Larger models generally require more memory and processing time and may improve recognition quality. They do not guarantee a correct transcript. Choose the smallest model that meets the quality requirement on a manually checked sample.

## GPU configuration

The project was demonstrated in Google Colab with an NVIDIA T4 GPU. The successful setup used Faster-Whisper 1.2.1, PyAV 18.1.1 and NVIDIA CUDA pip libraries.

Colab setup:

```python
!pip install -q "faster-whisper==1.2.1" "av==18.1.1" nvidia-cublas-cu12 "nvidia-cudnn-cu12==9.*"
```

If the runtime reports `libcublas.so.12` or `libcudnn.so` missing, first confirm that the Colab runtime is actually using a GPU:

```bash
!nvidia-smi
```

Then configure the dynamic linker paths for the pip-installed NVIDIA libraries and refresh the linker cache:

```python
import os
import site
import subprocess
import ctypes

site_packages = site.getsitepackages()[0]
libdirs = [
    os.path.join(site_packages, "nvidia", "cublas", "lib"),
    os.path.join(site_packages, "nvidia", "cudnn", "lib"),
]

with open("/etc/ld.so.conf.d/nvidia-pip.conf", "w") as f:
    f.write("\\n".join(libdirs))

subprocess.run(["ldconfig"], check=True)
ctypes.CDLL("libcublas.so.12")
ctypes.CDLL("libcudnn.so.9")
```

Restart the runtime if package versions or shared-library configuration have changed, then recreate the model:

```python
from faster_whisper import WhisperModel
model = WhisperModel("medium", device="cuda", compute_type="float16")
```

The exact CUDA/cuDNN requirements depend on the installed CTranslate2 build and runtime. If the above versions no longer match the environment, consult the Faster-Whisper/CTranslate2 installation documentation and use a compatible combination.

## PyAV compatibility

A prior environment produced:

`TypeError: open() got an unexpected keyword argument 'metadata_errors'`

This was resolved in the demonstration environment by pinning `av==18.1.1` with Faster-Whisper 1.2.1. Dependency compatibility can change; keep a tested environment record rather than assuming every future release needs the same pin.

## Common issues

| Symptom | Likely cause | Response |
|---|---|---|
| `nvidia-smi` not found | No GPU runtime selected | Enable GPU runtime or use CPU |
| CUDA library not found | CUDA/cuDNN shared libraries unavailable to loader | Check compatible runtime and linker paths; restart |
| `metadata_errors` TypeError | PyAV/Faster-Whisper version mismatch | Use a compatible PyAV version |
| Slow processing | CPU execution, large model or long video | Confirm device; use smaller model for testing |
| Wrong language | Short/noisy clip or code-switching | Set `--language` explicitly and review |
| Medical terms misheard | Specialist vocabulary or poor audio | Human review against source; maintain terminology list |

## Why materialise segments?

Faster-Whisper returns a lazy segment generator. Calling `list(segments_iter)` forces decoding to complete and makes it possible to write the transcript and subtitle files consistently.
