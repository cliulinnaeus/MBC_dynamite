# Plan: L=17 pairwise runs for seeds 312-314, t=200

## Context

Run L=17 pairwise simulations with 3 new point seeds (312, 313, 314), extended to `total_time=200` with `dt=2.0` (keeping 100 time steps as before). Use 150 Haar initial states per realization, with `--batch-init-states` flag.

## Steps

### Step 1: Create configs
- [ ] Test config: `sim_configs/test_L17_pairwise_longt_Omega2.828.yaml` (1 realization, 5 init states)
- [ ] `sim_configs/prod_L17_pairwise_longt_Omega2.828_seed312.yaml`
- [ ] `sim_configs/prod_L17_pairwise_longt_Omega2.828_seed313.yaml`
- [ ] `sim_configs/prod_L17_pairwise_longt_Omega2.828_seed314.yaml`

### Step 2: Push to GitHub, pull on cluster

### Step 3: Submit test config on cluster to measure runtime
- [ ] Submit test job
- [ ] Check runtime after completion → estimate production allocation

### Step 4: Update production config HPC settings based on test

### Step 5: Push updated configs, pull on cluster, submit production jobs

### Step 6: Monitor
