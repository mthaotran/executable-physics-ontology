# Ontology Validation Report

Generated deterministically by `ontology_executor.py`.

## Scope

- RDF/Turtle statements structurally checked: 76
- Catalogued constants: 5
- Executable axioms tested: 28
- Passed: 28
- Failed/errors: 0
- Dataset records mined: 1,356 without images + 3,605 with images = 4,961
- Specification note: `TASK_SPECIFICATION_EXECUTABLE_ONTOLOGY.md` was not present; repository documentation and guidelines were used.

## Results

| Axiom | Knowledge rule | Calculated | Expected | Unit | Status |
|---|---|---:|---:|---|---|
| AX_001 | `dinh_luat_coulomb` | 21.6 | 21.6 | N | PASSED |
| AX_002 | `cuong_do_dien_truong_dien_tich_diem` | 4500000 | 4500000 | V/m | PASSED |
| AX_003 | `lien_he_luc_dien_va_cuong_do_dien_truong` | 0.1 | 0.1 | N | PASSED |
| AX_004 | `dien_truong_truc_dia_tron` | 29289.3218813 | 29289.3218813 | V/m | PASSED |
| AX_005 | `dinh_nghia_dien_dung` | 2.4e-05 | 2.4e-05 | C | PASSED |
| AX_006 | `dien_dung_tu_dien_phang` | 3.54e-11 | 3.54e-11 | F | PASSED |
| AX_007 | `nang_luong_dien_truong_tu_dien` | 0.05 | 0.05 | J | PASSED |
| AX_008 | `lien_he_hieu_dien_the_va_dien_truong_deu` | 100 | 100 | V | PASSED |
| AX_009 | `cam_ung_tu_ong_day` | 0.00502654824574 | 0.00502654824574 | T | PASSED |
| AX_010 | `do_tu_cam_ong_day` | 0.00157079632679 | 0.00157079632679 | H | PASSED |
| AX_011 | `nang_luong_tu_truong_cuon_cam` | 0.4 | 0.4 | J | PASSED |
| AX_012 | `mat_do_nang_luong_tu_truong` | 3978.8735773 | 3978.8735773 | J/m^3 | PASSED |
| AX_013 | `dieu_kien_cong_huong_dien_rlc` | 503.292121045 | 503.292121045 | Hz | PASSED |
| AX_014 | `sai_so_dung_cu_do` | 1 | 1 | same-as-input | PASSED |
| AX_015 | `sai_so_tuong_doi` | 2 | 2 | % | PASSED |
| AX_016 | `lan_truyen_sai_so_nhan_chia` | 0.02 | 0.02 | 1 | PASSED |
| AX_017 | `lan_truyen_sai_so_cong_tru` | 0.3 | 0.3 | same-as-input | PASSED |
| AX_018 | `gia_tri_trung_binh_so_hoc` | 4 | 4 | same-as-input | PASSED |
| AX_019 | `gia_toc_dien_tich_trong_dien_truong` | 3 | 3 | m/s^2 | PASSED |
| AX_020 | `phuong_trinh_chuyen_dong_bien_doi_deu` | 14 | 14 | m/s | PASSED |
| AX_021 | `can_bang_dien_tich_trong_dien_truong_va_trong_truong` | 1e-05 | 1e-05 | C | PASSED |
| AX_022 | `lech_con_lac_tich_dien_trong_dien_truong` | 0.785398163397 | 0.785398163397 | rad | PASSED |
| AX_023 | `dinh_luat_ohm` | 0.12 | 0.12 | A | PASSED |
| AX_024 | `cong_suat_dien` | 1100 | 1100 | W | PASSED |
| AX_025 | `nguyen_ly_chong_chat` | 7 | 7 | N | PASSED |
| AX_026 | `doi_don_vi` | 0.05 | 0.05 | SI | PASSED |
| AX_027 | `vi_tri_cac_dien_tich_thang_hang` | 0.5 | 0.5 | m | PASSED |
| AX_028 | `chong_chat_vecto_cung_phuong` | 5 | 5 | same-as-input | PASSED |

## Determinism and safety

Equations are selected by stable knowledge IDs, inputs are normalized through an explicit unit allowlist, domain preconditions reject invalid states, and no dynamic `eval`, network call, or probabilistic model participates in calculation.

Overall result: **PASS**.
