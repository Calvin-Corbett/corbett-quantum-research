#!/usr/bin/env bash
set -euo pipefail

cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
"${PYTHON:-python3}" tidal_bright_loss_code_check.py
"${PYTHON:-python3}" tidal_emission_symmetry_echo_check.py
"${PYTHON:-python3}" first_emission_leakage_calibration_check.py
"${PYTHON:-python3}" redshift_emission_time_choice_check.py
"${PYTHON:-python3}" redshift_release_rate_bound_check.py
"${PYTHON:-python3}" feng_ion_emission_selection_check.py
"${PYTHON:-python3}" gravity_decay_clock_selector_check.py
"${PYTHON:-python3}" finite_clock_reversal_bound_check.py
"${PYTHON:-python3}" swapped_photon_emission_echo_check.py
"${PYTHON:-python3}" mirror_graviton_first_event_check.py
"${PYTHON:-python3}" static_force_optimal_eraser_check.py
"${PYTHON:-python3}" thermal_bath_reference_routing_check.py
"${PYTHON:-python3}" warm_meter_double_echo_check.py
"${PYTHON:-python3}" warm_meter_field_eraser_check.py
"${PYTHON:-python3}" gaussian_field_recovery_limit_check.py
"${PYTHON:-python3}" non_gaussian_field_echo_control_check.py
"${PYTHON:-python3}" mirror_dp_hold_selector_check.py
"${PYTHON:-python3}" three_path_gravity_record_check.py
"${PYTHON:-python3}" gravity_pointer_refinement_check.py
"${PYTHON:-python3}" dp_flash_spectral_limit_check.py
"${PYTHON:-python3}" dp_flash_rate_precision_check.py
"${PYTHON:-python3}" dp_flash_delayed_eraser_check.py
"${PYTHON:-python3}" dp_newtonian_scattering_check.py
"${PYTHON:-python3}" dp_passive_noise_budget_check.py
"${PYTHON:-python3}" dp_lorentz_noise_check.py
"${PYTHON:-python3}" dp_spacelike_tensor_check.py
"${PYTHON:-python3}" dp_spacelike_pair_budget_check.py
"${PYTHON:-python3}" dp_finite_band_event_check.py
"${PYTHON:-python3}" dp_late_control_record_check.py
"${PYTHON:-python3}" dp_white_component_clock_check.py
"${PYTHON:-python3}" dp_damped_meter_record_check.py
"${PYTHON:-python3}" dp_meter_quantum_reference_check.py
