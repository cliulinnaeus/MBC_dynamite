# Plan: Organize notebooks into subdirectories

## Proposed directory structure

```
notebooks/
├── scratch/          # Exploratory / development notebooks
│   ├── scratchBoard.ipynb
│   ├── scratchBoard2.ipynb
│   ├── scratchBoard3.ipynb
│   ├── scratchBoard4.ipynb
│   ├── tutorial.ipynb
│   ├── EDevolutionRunning.ipynb
│   └── manyBodySpectrum.ipynb
├── convergence/      # Convergence tests
│   ├── convergenceTest.ipynb
│   ├── convergenceTest_L9.ipynb
│   ├── convergenceTest_L17.ipynb
│   ├── HaarConvergenceTest_L17.ipynb
│   ├── convergenceTest_initstates_L17_pairwise.ipynb
│   └── convergenceTest_initstates_L17_pairwise_longt.ipynb
├── analysis/         # Production analysis & export
│   ├── pairwiseAnalysis_L17.ipynb
│   ├── pairwiseAnalysis_L17_initseed64.ipynb
│   ├── pairwiseAnalysis_L17_longt.ipynb
│   └── Jzz_vs_pairwise_correlation.ipynb
└── visualization/    # 3D plotly visualizations (already exists, just move)
    └── ed_vis_2_periodic_slider copy *.ipynb
```

## Path fixes needed

All notebooks currently assume they run from the project root. Moving them one level deeper means:
- Local module imports (`from process_results import ...`) need `sys.path.insert(0, "..")` or `os.path.join("..", ...)`
- Data paths like `results/...`, `processed_results/...`, `exported_data/...` need `../` prefix
- The visualization notebooks already have `..` in their DATA_DIR since they're already in a subdirectory

## Steps

### Step 1: Create directories and move files
- [ ] Create `notebooks/scratch/`, `notebooks/convergence/`, `notebooks/analysis/`
- [ ] Move notebooks into their directories
- [ ] Move `visualization/` into `notebooks/visualization/`

### Step 2: Fix paths in each notebook
- [ ] Add `sys.path.insert(0, os.path.join(os.path.dirname(os.getcwd()), ".."))` or equivalent
- [ ] Update all `results/`, `processed_results/`, `exported_data/`, `sim_configs/` paths
- [ ] Fix visualization notebooks (they'll be one level deeper now)

### Step 3: Verify no broken imports
