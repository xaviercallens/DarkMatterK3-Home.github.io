# DarkMatterK3@Home
## Distributed Topological Analysis of the Cosmic Web via K3 Moduli Spaces

DarkMatterK3@Home is a planetary-scale distributed computing project aiming to prove that the macroscopic large-scale structure of the universe (the Cosmic Web) is homologically equivalent to the microscopic algebraic geometry of K3 surface moduli spaces (specifically the $S_{1,2}$ Picard-Fuchs integration path).

By crowdsourcing dormant compute power across standard web browsers and high-performance native computers, we are building a decentralized, elastic supercomputer to hunt for the topological signatures of Dark Energy and Chameleon Gravitino knots.

> 📖 **Guide de vulgarisation (FR / grand public) :** [`VULGARISATION.md`](VULGARISATION.md) · **Version web illustrée :** [https://darkmatter.socrate-ai-lab.com/vulgarisation.html](https://darkmatter.socrate-ai-lab.com/vulgarisation.html)

---

## ⚠️ Scientific status — read before citing any result (updated 2026-07-25)

The mathematical and the physical halves of this project are at very different evidence
levels, and the gap widened in a documented way on 2026-07-25.

**What is established (Tier A/B).** The symmetric-square operator identity L₃ = Sym²(L₂) for
cooper_s7 / cooper_s10 is kernel-verified in Lean 4 with no `sorry` and no custom axiom. This stands
on its own merits.

**Retracted (not established).** The Kodaira fibre classification and the Shioda–Tate lattice
result (ρ=4, T=18), previously listed here as established, are **retracted** in the source
repository: see `PREDICTION.md` of
[SocrateAI-Scientific-Agora-K3-DarkMatter](https://github.com/xaviercallens/SocrateAI-Scientific-Agora-K3-DarkMatter/blob/main/PREDICTION.md)
(`FALSE, RETRACTED`; ρ=4/T=18 traced to a hard-coded `components=2`; E-007 retracted all Kodaira
classification). Do not cite it.

**What is not established (Tier C).** No physical prediction currently follows from that
geometry. Work package S3-00b attempted the F-theory flux/tadpole construction needed to turn
the certified geometry into observable quantities (m_φ, α_D, Λ_D) and was **blocked at three
independent points** — falsification branch **F5b** fired as pre-committed. The full record is
in [`NO_PREDICTION_BRANCH.md`](NO_PREDICTION_BRANCH.md) §8. Consequently: no dark-matter or
dark-energy observable has been predicted, no comparison against survey data has been run, and
the Sym² geometry should not be described as linking or coupling a bulk vacuum to a brane EFT
(`VISION.md` §1.3 is the binding ruling on that point).

**F6 disclosure — error found in a previously claimed algebraic result.** Machine verification
of the `PREDICTION_APPENDIX_A.md` §A.4 elimination algebra
([`scripts/verify_appendix_A4.py`](scripts/verify_appendix_A4.py)) found two errors in §A.4.2 as
it had stood since 2026-07-18: the sign of the a₃ exponent in the invariant coefficient
(`a₃^{+1/9}` → `a₃^{−1/9}`, a factor of ≈21–167× in m_φ across that parameter's stated range)
and the left-hand-side quantity (a dark-matter mass had been substituted for the confinement
scale Λ_D). Neither error propagated into any published number, because F5b had already blocked
every path to computing one. Both are disclosed in full at §A.4.2 and logged in
[`DERIVATION_DISPUTES.md`](DERIVATION_DISPUTES.md). The relation had been carried as settled
algebra for a week before it was executed rather than asserted.

Terms such as "Chameleon Gravitino knots" above are project-internal naming for the
distributed-computing workloads, not established physics nomenclature.

---

## 🗺️ Multi-Phase Project Architecture

This project is structured in five progressive phases to establish our baseline theoretical verification and scale out to global citizen-science execution:

### 1. **Phase 1: Streamlit PoC & Baseline (Fully Deployed)**
- **Dashboard**: Live interactive portal hosted on [Streamlit Cloud](https://darkmatterk3athome.streamlit.app/) delivering telemetry views, 3D Plotly space visualizations, and global node analytics.
- **Infrastructure**: Powered by an auto-scaling **FastAPI Dispatcher** on GCP Cloud Run, a relational PostgreSQL ledger on **Cloud SQL**, a high-speed telemetry feed on **Memorystore Redis**, and an optional PyTorch background VM node (Tesla T4 GPU).
- **Static Dataset Baking**: Pre-baked simulations are compiled directly inside the git repo (`pipeline_runs.json`, `discoveries.json`) so the dashboard displays all 29-sector cosmological telemetry offline with zero VM dependencies.

### 2. **Phase 2 & 3: Web-Based Federated Computing (WASM & WebGPU)**
- **WASM Engine Core (`core_wasm/`)**: Packages our core physics equations and SDSS comoving calculations into an optimized Rust crate compiled directly to WebAssembly (`wasm-pack`) to enable CPU multithreading inside user browser sandboxes.
- **Web Frontend Migration (`ui_loom/`)**: Launches a premium, cyberpunk-stylized SPA (using Vite, React, or Next.js and Three.js/WebGL for 3D mapping).
- **Netrunner Console**: Direct WebGPU context pipelines that execute weak lensing cosmic shear tensor contractions and stellarator loss calculations directly in the viewer's browser VRAM.
- **Federated Orchestration**: Clients request 500KB JSON shards via Cloud Run, compute locally, and return cryptographic receipts to GCS/SQL.

### 3. **Phase 4: Gamification & The Legacy Chain**
- **Community Engagement**: Leaderboards mapping contributions (Bounty Boards) and Cyber-Guilds (e.g. *Squad Zebroloss* vs. *Squad Lisoir*).
- **Legacy Chain Appendix**: Cryptographically links completed task receipts to user profiles, compiling contributor credentials directly into LaTeX templates for research publication appendices.

### 4. **Phase 5: Advanced Observational Platform (BOINC Integration)**
- **Native Compute Client (`core_boinc/`)**: Build an installable, native C++/CUDA daemon for Windows, Linux, and macOS supporting extreme-precision math and high-performance GPU tensor cores.
- **BOINC Project Server**: Host a dedicated node registered on the **Berkeley Open Infrastructure for Network Computing (BOINC)** platform ([boinc.berkeley.edu](https://boinc.berkeley.edu/)) to let advanced scientists allocate dedicated hardware blocks.

---

## 📂 Repository Layout

```
agora2home/
├── api/                 # Phase 1: FastAPI Cloud Run dispatcher microservice
├── frontend/            # Phase 1: Streamlit dashboard and localized UI elements
├── core/                # Phase 1: Native VM worker services and legacy submodules
│   ├── t4_worker.py     # Background PyTorch computation daemon
│   └── lean4_anchor/    # Lean 4 mathematically verified theoretical baselines
├── core_wasm/           # Phase 2/3: Rust-to-WebAssembly browser-side CPU engine
├── core_boinc/          # Phase 5: Native C++/CUDA compute client and BOINC config files
├── ui_loom/             # Phase 2/3: High-fidelity Vite + Three.js + WebGPU SPA frontend
└── gcp_infrastructure/  # Terraform configurations for serverless elastic deployment
```

---

## 🛠️ General Development Guidelines

To contribute to this codebase, developers must adhere to the following principles:

### 1. **Sandbox Performance & Memory Constraints (WASM/WebGPU)**
- Web Workers must keep their memory footprint strictly **under 64MB** to prevent browser crashes on smartphones.
- Check and handle adapter capabilities gracefully; browser clients must fall back immediately to the multi-threaded CPU-WASM solver if WebGPU is unavailable or VRAM bounds are exceeded.

### 2. **Verification Integrity & Anti-Spoofing**
- Every computation result submitted to the Dispatcher must include a cryptographically signed task receipt.
- The Dispatcher uses spot-checking (assigning identical shards to random nodes and matching outputs) to verify result integrity before logging anomalies.

### 3. **Documentation & Quality Standards**
- Keep markdown documents (`TODO.md`, `ROADMAP.md`, `README.md`) in perfect alignment across phases.
- Retain all scientific docstrings, LaTeX formulas, and math references intact. Avoid code simplifications that could degrade mathematical precision.

---

## 🚀 Local Development Setup (Phase 1)

### 1. Clone with Submodules
To pull the core bound submodules (bindings, solvers):
```bash
git clone --recurse-submodules https://github.com/xaviercallens/DarkMatterK3-Home.github.io.git
```

### 2. Environment Configuration
Create a `.env` file in the root directory based on `.env.example`:
```env
API_URL=http://localhost:8000
DB_HOST=34.79.45.15
DB_NAME=darkmatter
DB_USER=postgres
DB_PASSWORD=YOUR_PASSWORD
DB_PORT=5432
```

### 3. Running the API Dispatcher (Local)
```bash
cd api
pip install -r requirements.txt
python api_dispatcher.py
```

### 4. Running the Streamlit Frontend (Local)
```bash
cd frontend
pip install -r requirements.txt
streamlit run app_darkmatter.py
```
