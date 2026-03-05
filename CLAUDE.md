# CLAUDE.md

This file provides architectural, domain, and behavioral guidance to Claude Code (claude.ai/code) when working in this repository.

## 🤖 AI Agent Workflow & Instructions

1. **Plan Before Coding:** Before implementing new simulation parameters, building new observables, or modifying core logic, draft your approach in a `plan.md` file. Wait for my approval before executing.
2. **Track Progress:** When executing a multi-step refactor or feature addition, use a markdown checkbox list in the chat or `plan.md` and check items off sequentially.
3. **The `dynamite` Migration:** We are actively migrating the core simulation to a new configuration-driven, Object-Oriented wrapper based entirely on the `dynamite` library. **Do not mix** the APIs, state vectors, or matrix formats of `dynamite` with the legacy `scipy`/`numpy` implementations for time evolution or Hamiltonian construction.

## 💻 Coding Standards & The Two Paradigms

1. **The Boundary Rule (Legacy vs. Native):** * From the legacy file `EDevolution_selectedcluster.py`, you are **permitted and encouraged** to reuse the functions responsible for spatial setup, raw physics formulas, and ensemble truncation: `place_points()`, `place_points_M_samples()`, `MakeInteractionMatrices()`, and `PickOutEnsemble()`. Use these to process the arrays *before* passing them to `dynamite`.
    * **EVERYTHING ELSE**—including Hamiltonians, time evolution, and measurements—MUST be completely rewritten natively for the new `dynamite` package. Do not port over the legacy logic for these steps.
2. **`dynamite` (The Standard):** Assume anything written using the `dynamite` package is faster, more memory-efficient, and accurate. 
3. **Typing and Docs:** Add Python type hints (`-> np.ndarray`, etc.) to all new functions. Use NumPy-style docstrings, and explicitly note the expected shape of tensors/arrays in the comments.

## 📓 Reference Implementation: `scratchBoard2.ipynb`

* **Do not search the web for `dynamite` documentation.** I have already implemented the correct `dynamite` API usage, operators, Hamiltonian construction, and time evolution logic in my scratchboard notebooks.
* Treat these notebooks as your absolute source of truth for how to write `dynamite` code in this project. Your goal is to extract, formalize, and build upon the logic established there.

## 🚀 Executable Commands

*(Agent: Use these commands to verify your work)*
* **Run Core Simulation:** `python run_simulation.py` *(Once created)*
* **Run Legacy Simulation:** `python EDevolution_selectedcluster.py` *(Use only for verifying point placement/interaction matrices)*
* **Type Checking:** `mypy .` 
* **Formatting/Linting:** `ruff format .` or `flake8 .` 

---

## 🔬 Domain Knowledge: Project Overview

This repository implements exact diagonalization (ED) simulations for many-body quantum spin dynamics, specifically modeling NV center (nitrogen-vacancy) interactions with P1 centers (substitutional nitrogen defects) in diamond. 

### Key Physics Concepts

- **NV Center**: A single quantum spin (index 0 in all arrays) with an applied x-field (Omega)
- **P1 Centers**: Bath spins that interact via dipolar coupling
- **Inter