# HLTH-20092: Pure Lean 4 Formal Resolution of HLTH-20092: New Technologies to Improve Healthcare in Low- and Middle-Income Countries

[![Verify Lean 4](https://github.com/sntntHb/hlth-20092-lmic-healthcare-technologies-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20092-lmic-healthcare-technologies-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20092** (Minh Ngoc Dinh, Joseph Nygate, Van Hoang Minh Tu, C. Louise Thwaites, and Global Grand Challenges Event Vietnam Group, *"New technologies to improve healthcare in low- and middle-income countries: Global Grand Challenges satellite event, Oxford University Clinical Research Unit, Ho Chi Minh City"*, *Wellcome Open Research*, 2020, `doi:10.12688/wellcomeopenres.16008.2`).

## Verification
```bash
lean -o LMICHealthcareTechnologiesResolution.olean LMICHealthcareTechnologiesResolution.lean
python3 verify_all.py
```
