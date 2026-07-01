# AI Movie Automation

A **modular, local, free/open-source** pipeline that turns a story brief into a
cinematic movie on Windows. Run it with a single `run_movie.bat`.

> **Status:** Working skeleton. The orchestration, workspace, logging, resume,
> GPU detection, story/screenplay/storyboard planning, and FFmpeg
> edit/export stages run today. Heavy AI backends (ComfyUI, SadTalker, XTTS,
> etc.) are integrated as **optional plug-ins** that each stage detects and uses
> when installed, and skips gracefully when not. This keeps the pipeline
> runnable on any machine while you add capabilities incrementally.

## Why not one giant .bat?

Installing ComfyUI + SDXL/Flux + AnimateDiff + SadTalker + XTTS + RVC + Ollama
in a single batch file is not reliable: each has conflicting CUDA/PyTorch
requirements, multi-GB model downloads, and different licenses (some models are
**non-commercial**). Instead this project uses a thin launcher plus Python
modules per stage, driven by `config.yaml`.

## Requirements

- Windows 10/11
- Python 3.10+ (on PATH)
- FFmpeg (on PATH) for clip/edit/export stages
- Optional NVIDIA GPU + CUDA for acceleration (CPU fallback supported)
- Optional: [Ollama](https://ollama.com) for local LLM story generation
- Optional: [ComfyUI](https://github.com/comfyanonymous/ComfyUI) for images

## Quick start

1. Install Python 3.10+ and FFmpeg, add both to PATH.
2. Edit `config.yaml` (movie name, genre, duration, resolution, ...).
3. Double-click `run_movie.bat`.

The launcher creates a virtual environment, installs base dependencies, then
runs the pipeline. Output lands in `Projects/<name>/` and logs in `Logs/`.

### Optional local backends

| Capability            | Tool                | Enable by |
|-----------------------|---------------------|-----------|
| Story / screenplay    | Ollama              | `ollama serve` + `ollama pull llama3` |
| Image generation      | ComfyUI (SDXL/Flux) | run ComfyUI on port 8188 |
| Face identity         | InsightFace/ReActor | `pip install insightface` |
| Voice                 | Piper / XTTS        | install Piper or `pip install coqui-tts` |
| Lip sync              | SadTalker / MuseTalk| install per their repos |
| Upscale / interpolate | Real-ESRGAN / RIFE  | `pip install realesrgan` |

Each stage logs a clear warning and continues when its backend is missing.

## Pipeline stages

1. Prompt engineering  2. Screenplay  3. Characters  4. Storyboard
5. Sub-scenes  6. Image generation  7. Face sync  8. Voice  9. Lip sync
10. Gestures  11. Background animation  12. Clip generation
13. Enhancement  14. Editing  15. Export

## Useful commands

```bat
run_movie.bat                      REM full run (resumes automatically)
run_movie.bat --reset              REM clear resume state and rerun
run_movie.bat --only storyboard    REM run a single stage
```

## Directory structure

```
Projects/<name>/
  Stories/ Characters/ Storyboard/ Images/ SubScenes/
  Voices/ Audio/ Music/ SFX/ Videos/ Exports/ Cache/
Models/   Logs/
```

## License

Use only open-source models compatible with your intended use. Some face/voice
models are non-commercial; verify each model's license before publishing.
