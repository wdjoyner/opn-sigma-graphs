"""M7a scope gates: exact arithmetic alone does not authorize a premise."""
from dataclasses import replace
import pytest

from sigmagraph.certificates import (
    RESTRAINED_ASSUMPTION as R, OZ_ASSUMPTION as O,
    verify_certificate_record, verify_sparse_certificate,
)
from sigmagraph.relaxation import Scope
from sigmagraph.petrosian import petrosian_problem
from sigmagraph.restricted import (
    TARGET_ROW, BOUND_ROW, restrained_capacity_problem, build_restrained_model,
)


@pytest.mark.parametrize("published", [False, True])
def test_scope_metadata_and_record_opt_in(published):
    m,c,b,w = restrained_capacity_problem(published_bound=published)
    assert m.row_index[TARGET_ROW].scope == Scope.RESTRICTED
    assert O not in m.row_index[TARGET_ROW].hypotheses
    if published:
        assert m.row_index[BOUND_ROW].scope == Scope.IMPORTED
    assert m.verify(c,b,w)
    rec = m.certificate_record(c,b,w)
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(rec)
    assert verify_certificate_record(rec, accepted_assumptions=(R,))
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(rec, accepted_assumptions=(O,))
    rec["assumptions"].remove(R)
    with pytest.raises(ValueError, match="declared assumptions"):
        verify_certificate_record(rec, accepted_assumptions=(R,O))


def test_imported_bound_requires_both_assumptions():
    m = build_restrained_model(published_bound=True)
    row = m.row_index[BOUND_ROW]
    rec = m.certificate_record(row.dense(), row.rhs, {BOUND_ROW:1})
    for accepted in ((), (R,), (O,)):
        with pytest.raises(ValueError, match="acceptance"):
            verify_certificate_record(rec, accepted_assumptions=accepted)
    assert verify_certificate_record(rec, accepted_assumptions=(R,O))
    rec["assumptions"].remove(O)
    with pytest.raises(ValueError, match="declared assumptions"):
        verify_certificate_record(rec, accepted_assumptions=(R,O))


def test_scope_metadata_cannot_be_omitted():
    m,c,b,w = restrained_capacity_problem()
    rec = m.certificate_record(c,b,w)
    row = next(r for r in rec["rows"] if r["identifier"] == TARGET_ROW)
    row["hypotheses"].remove(R)
    with pytest.raises(ValueError, match="declared assumptions"):
        verify_certificate_record(rec, accepted_assumptions=(R,))


def test_unsigned_and_signed_slice_rows_need_acceptance():
    # The equality is usable with a negative multiplier too.
    m = build_restrained_model()
    row = m.row_index["m7a:high-three-count"]
    obj = [-a for a in row.dense()]
    rec = m.certificate_record(obj, -row.rhs, {row.identifier:-1})
    with pytest.raises(ValueError, match="acceptance"):
        verify_certificate_record(rec)
    assert verify_certificate_record(rec, accepted_assumptions=(R,))


def test_unused_scoped_rows_do_not_change_old_certificate():
    m = build_restrained_model(published_bound=True)
    base,c,b,w = petrosian_problem()
    rec = m.certificate_record(c,b,w)
    rec["multipliers"][TARGET_ROW] = "0"
    rec["multipliers"][BOUND_ROW] = "0"
    assert verify_certificate_record(rec)


def test_scoped_rows_cannot_be_used_in_unrestricted_model():
    m,c,b,w = restrained_capacity_problem()
    base,_,_,_ = petrosian_problem()
    # Deliberately transplant a scoped row without the subclass's assumptions.
    bad = replace(base, rows=base.rows + (m.row_index[TARGET_ROW],))
    with pytest.raises(ValueError, match="declared assumptions"):
        bad.verify(c,b,w)
