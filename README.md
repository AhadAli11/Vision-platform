# AI316 Lab 02 — Vision Platform

A modular system-design and Python interface-skeleton project for **AI Project Design and Development (AI-316)** at Air University Islamabad.

## Project purpose

This repository documents the design of an edge-oriented computer-vision platform. It includes:
- Functional and non-functional requirements for a Smart Automated Attendance System.
- System actors, boundary, inputs, outputs, and operational constraints for AI surveillance/object-detection analytics.
- Level 0 and Level 1 data-flow diagrams.
- Python module interfaces and shared data contracts.
- A consolidated `ARCHITECTURE.md` specification.

> **Implementation status:** This is an architecture/interface skeleton for Lab 02, not a finished real-time surveillance product. Methods marked `NotImplementedError` require backend implementation and testing.

## Repository structure

```text
AI316-Lab02-Vision-Platform/
├── README.md
├── ARCHITECTURE.md
├── requirements.txt
├── .gitignore
├── diagrams/
│   ├── level0_dfd.mmd
│   └── level1_dfd.mmd
├── src/
│   └── vision/
│       ├── __init__.py
│       ├── contracts.py
│       ├── data_ingestion.py
│       ├── image_preprocessor.py
│       ├── model_inference_engine.py
│       ├── alert_logger.py
│       └── pipeline.py
└── tests/
```

## Architecture flow

`IP Camera / RTSP → DataIngestion → ImagePreprocessor → ModelInferenceEngine → Post-processing → AlertLogger → Local/Central Storage and Notification`

See [ARCHITECTURE.md](ARCHITECTURE.md) for the complete requirements, I/O mapping, constraints, DFDs, class design, and traceability.

## Setup

Python 3.10 or newer is recommended.

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

If PowerShell blocks activation in the current terminal:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

### Linux / macOS

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

## Syntax validation

From the repository root:

```bash
python -m compileall -q src
```

This checks Python syntax and import-file compilation only. It does not prove runtime integration, camera performance, detection accuracy, storage reliability, or alert delivery.

## Main modules

| Module | Responsibility |
|---|---|
| `DataIngestion` | Camera/stream acquisition, timestamps, buffering, reconnect |
| `ImagePreprocessor` | Resize/letterbox, colour conversion, normalization, coordinate mapping |
| `ModelInferenceEngine` | Model lifecycle, inference, confidence filtering, NMS |
| `AlertLogger` | Rule evaluation, cooldown, dispatch, event logging and synchronization |
| `VisionPipeline` | Orchestrates the modules |

## Academic context

- **Course:** AI Project Design and Development (AI-316)
- **Lab:** 02 — System Requirements & Software Architecture for AI Projects
- **University:** Air University Islamabad
- **Faculty:** Faculty of Computing & AI
- **Department:** Department of Creative Technologies
- **Lab Instructor:** Farhan Zafar Kayani

Update the author/student details in your submission copy if your instructor requires them.
