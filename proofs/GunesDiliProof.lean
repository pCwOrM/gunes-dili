import SunLanguage

/-!
# GunesDiliProof (v2.0 Compatibility Facade)
Re-exports the complete zero-dependency, zero-sorry Sun Language (Gunes Dili) v2.0
Lean 4 proof suite (`SunLanguage.Morphology`, `SunLanguage.Holder53Field`,
`SunLanguage.SunLangSemantics`, `SunLanguage.EcosystemBridge`).

All v1.0 placeholder theorems (`True := by trivial`) have been permanently replaced
by constructive machine-checked theorems including:
  - `SunLanguage.Morphology.suffixed_word_exact_one_cc`
  - `SunLanguage.Morphology.decode_encode_roundtrip`
  - `SunLanguage.Morphology.encodeWord_injective`
  - `SunLanguage.Morphology.dfa_run_deterministic`
  - `SunLanguage.Holder53Field.fifth_generates_all_53`
  - `SunLanguage.Holder53Field.phi_generates_all_53`
  - `SunLanguage.EcosystemBridge.legal_morph_token_unambiguous`

Build & audit:
  cd proofs && lake build
  python scripts/audit_lean_axioms.py
-/
