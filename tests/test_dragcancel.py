import pytest
import desktop.dragcancel as mod

CASES = [
    ("dgc_window_hit", (1,)),
    ("dgc_drop_validate", (1,)),
    ("dgc_esc_reset", (1,)),
    ("dgc_directory_recursive", (1,)),
    ("dgc_task_count", (1,)),
    ("dgc_summary", (1,)),
    ("load_dragcancel", (1,)),
    ("build_dragcancel", (1,)),
    ("render_dragcancel", (1,)),
    ("validate_dragcancel", (1,)),
    ("metrics_dragcancel", (1,)),
    ("audit_dragcancel", (1,)),
    ("fallback_dragcancel", (1,)),
    ("determinism_dragcancel", (1,)),
    ("replay_dragcancel", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
