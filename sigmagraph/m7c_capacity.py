"""M7c.3 exact checks. No search range is a hypothesis of the theorem."""
import json
from fractions import Fraction as R

from .relaxation import ConstraintRow, Scope
from .restricted import RestrainedModel


def cut(model):
    if not isinstance(model, RestrainedModel) or model.normalization != "affine":
        raise ValueError("requires the affine M7a slice")
    return ConstraintRow("m7c:composite-image", "M7c.3", Scope.RESTRICTED,
                         model.assumptions, "At least one composite reduced image",
                         len(model.variables),
                         tuple((model.index[k],1) for k in ("ch:C1","ch:D1")),
                         ">=",1)


def T(p):
    if type(p) is not int or p < 7 or p%3 != 1:
        raise ValueError("expected split integer at least seven")
    return (p*p+p+1)//3


def record():
    first = 13
    second = T(first)
    third = T(second)
    # The second target has roots p and -p-1, with p >= 13.
    second_parent = second-first-1
    head = [3,first,11,23,second,second_parent]
    product = R(1)
    for p in head:
        product *= R(p,p-1)
    loss = R(8,third-1)
    bound = product/(1-loss)
    if not (loss < 1 and bound < 2):
        raise ArithmeticError("failed abundancy comparison")
    return {"head":head, "tail_start":third, "tail_loss":str(loss),
            "upper":str(bound), "gap":str(2-bound),
            "scope":"H=1, high 3, U=0"}


if __name__ == "__main__":
    print(json.dumps(record(),sort_keys=True,indent=2))
