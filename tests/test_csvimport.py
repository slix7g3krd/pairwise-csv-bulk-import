import pytest
import fullstack.csvimport as mod

CASES = [
    ("cbi_unique_skip", (1,)),
    ("cbi_batch_tx", (1,)),
    ("cbi_date_multi_format", (1,)),
    ("cbi_cancel_abort", (1,)),
    ("cbi_real_count", (1,)),
    ("cbi_error_report", (1,)),
    ("load_csvimport", (1,)),
    ("build_csvimport", (1,)),
    ("render_csvimport", (1,)),
    ("validate_csvimport", (1,)),
    ("metrics_csvimport", (1,)),
    ("audit_csvimport", (1,)),
    ("fallback_csvimport", (1,)),
    ("determinism_csvimport", (1,)),
    ("replay_csvimport", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
