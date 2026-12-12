# VANGUARD Phase 7.1 — NASA C-MAPSS Sensor Mapping Audit & Correction
**Project**: VANGUARD — Intelligent Predictive Maintenance and Early Failure Detection  
**Dataset**: NASA C-MAPSS FD001  
**Stage**: Stage 7.1.5 — Sensor Mapping Verification  
**Date**: November 5, 2026  
**Auditor**: Senior Machine Learning Research Auditor & Statistical Validation Engineer  

---

## 1. Executive Summary

This report documents the verification and physical correction of sensor variable interpretations across all Phase 7 documentation and artifacts. The standard definitions were verified against the authoritative NASA C-MAPSS documentation (*Saxena et al., "Damage Propagation Modeling for Aircraft Engine Run-to-Failure Simulation", PHM 2008*).

### Correction Target Identified
In the Phase 7 technical report, `sensor_21` was repeatedly referred to as:
> *"High Pressure Turbine (HPT) coolant bleed (`sensor_21`)"*

This interpretation is **incorrect**. In standard NASA C-MAPSS nomenclature:
- **`sensor_20`** corresponds to variable **W31**: **High Pressure Turbine (HPT) coolant bleed** (lbm/s).
- **`sensor_21`** corresponds to variable **W32**: **Low Pressure Turbine (LPT) coolant bleed** (lbm/s).

### Scope of Correction
This discrepancy was strictly a **descriptive and interpretive error** in report text.
- **No data was corrupted**: The underlying feature column names (`sensor_21`, `sensor_21__rolling_mean__w10`, etc.), raw numbers, numerical transformations, and model weights remain 100% correct and untouched.
- The descriptive metadata and physical narrative are formally corrected in this audit and in the revised Phase 7 report.

---

## 2. Authoritative NASA C-MAPSS 21-Sensor Specification Table

The complete, verified sensor mapping is saved to `results/phase7_1/sensor_mapping_reference.csv`:

| Channel | Variable Symbol | Description | Engineering Units | Phase 7 Report Description | Phase 7.1 Audit Status |
|---|---|---|---|---|:---:|
| `sensor_1` | T2 | Total temperature at fan inlet | °R | Total temperature at fan inlet | Verified Correct |
| `sensor_2` | T24 | Total temperature at LPC outlet | °R | Total temperature at LPC outlet | Verified Correct |
| `sensor_3` | T30 | Total temperature at HPC outlet | °R | Total temperature at HPC outlet | Verified Correct |
| `sensor_4` | T50 | Total temperature at LPT outlet | °R | LPT exit temperature | Verified Correct |
| `sensor_5` | P2 | Pressure at fan inlet | psia | Pressure at fan inlet | Verified Correct |
| `sensor_6` | P15 | Total pressure in bypass duct | psia | Total pressure in bypass duct | Verified Correct |
| `sensor_7` | P30 | Total pressure at HPC outlet | psia | Total pressure at HPC outlet | Verified Correct |
| `sensor_8` | Nf | Physical fan speed | rpm | Physical fan speed | Verified Correct |
| `sensor_9` | Nc | Physical core speed | rpm | Physical core speed | Verified Correct |
| `sensor_10` | epr | Engine pressure ratio ($P_{50}/P_2$) | -- | Engine pressure ratio | Verified Correct |
| `sensor_11` | Ps30 | Static pressure at HPC outlet | psia | Static pressure at HPC outlet | Verified Correct |
| `sensor_12` | $\phi$ | Ratio of fuel flow to Ps30 | pps/psi | Ratio of fuel flow to Ps30 | Verified Correct |
| `sensor_13` | NRf | Corrected fan speed | rpm | Corrected fan speed | Verified Correct |
| `sensor_14` | NRc | Corrected core speed | rpm | Corrected core speed | Verified Correct |
| `sensor_15` | BPR | Bypass ratio | -- | Bypass ratio | Verified Correct |
| `sensor_16` | farB | Burner fuel-air ratio | -- | Burner fuel-air ratio | Verified Correct |
| `sensor_17` | htBleed | Bleed Enthalpy | -- | Bleed Enthalpy | Verified Correct |
| `sensor_18` | Nf_dmd | Demanded fan speed | rpm | Demanded fan speed | Verified Correct |
| `sensor_19` | PCNfR_dmd | Demanded corrected fan speed | rpm | Demanded corrected fan speed | Verified Correct |
| `sensor_20` | W31 | High Pressure Turbine (HPT) coolant bleed | lbm/s | HPT coolant bleed | Verified Correct |
| `sensor_21` | W32 | Low Pressure Turbine (LPT) coolant bleed | lbm/s | Erroneously labeled as "HPT coolant bleed" | **CORRECTED to LPT Coolant Bleed (W32)** |

---

## 3. Physical Degradation Implications

In high-bypass turbofan engines:
1. **`sensor_4` (T50 — LPT exit temperature)**: As high-pressure compressor and turbine components degrade, thermal efficiency decreases. More fuel must be burned to maintain desired thrust, driving exhaust gas temperatures at the low-pressure turbine exit upward.
2. **`sensor_21` (W32 — LPT coolant bleed flow)**: Air is bled from the compressor stages to cool the turbine stages. Degradation of turbine seals and blade aerodynamics alters the downstream backpressure and reduces effective bleed flow, making `sensor_21` a highly sensitive indicator of turbine section degradation.
3. **`sensor_15` (BPR — Bypass ratio)**: As the core engine degrades and flow resistance increases, a higher proportion of air bypasses the core, increasing bypass ratio.

The physical interpretation in Phase 7.1 is now fully aligned with aeronautical turbofan thermodynamics.
