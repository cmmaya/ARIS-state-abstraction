"""Expression AST for BPMN+OPT readers, and the read-case classifier (PLAN.md Step 2).

Source of the method: docs/outputs/generalized_rules_formulation.tex, Def. 3 (what a reader reads,
f_{rho,a}), the per-attribute-set paragraph (f_{rho,O}), and the indirect-reads remark (fixpoint
through beh).  Every reader is an expression over v_t(o, a); the classifier walks it and decides,
per occurrence of an attribute, which of the five read cases applies:

    1 absent      a does not occur                                   -> one group, Dom(a)
    2 constants   a only compared with constants                     -> regions cut by the constants
    3 table       a indexes a table (ptime per (o, type))            -> values whose cells are equal
    4 opaque      a inside arithmetic / a general function           -> one group per value (KEEP)
    5 time        elapsed t - v_t(o, a) read through a duration law  -> one group iff memoryless

Two further kinds of occurrence are recorded but are not "reads" in the sense of Def. 3:
    naming        an Id used only to name an object (decision variable x(c, r)); the quotient
                  relabels it by g_y (Def. 6), so it splits nothing;
    through       a pointer read through its target's attribute (Def. 6 case 2);
    write edge    a read inside the value of a write  b := expr(a): it matters only if b is kept
                  (indirect read, resolved by the fixpoint in abstraction.py).

Partitions of an attribute's domain are represented as
    ALL                       one group (the attribute is not needed);
    KEEP                      one group per value (also for infinite / continuous domains);
    frozenset of frozensets   an explicit partition of a finite domain.
"""
from dataclasses import dataclass
from itertools import product
from typing import Any, Tuple

# ======================================================================== AST


@dataclass(frozen=True)
class Var:
    name: str
    otype: str


class Expr:
    def children(self):
        return ()


@dataclass(frozen=True)
class Attr(Expr):
    """v_t(o, a)."""
    var: Var
    attr: str


@dataclass(frozen=True)
class Elapsed(Expr):
    """t - v_t(o, a) for a Time attribute a."""
    var: Var
    attr: str


@dataclass(frozen=True)
class Through(Expr):
    """v_t(v_t(o, ptr), attr): the target's attribute, read through the pointer ptr of o."""
    var: Var
    ptr: str
    target_type: str
    attr: str


@dataclass(frozen=True)
class Const(Expr):
    value: Any


@dataclass(frozen=True)
class Now(Expr):
    """The current time t (reads no attribute)."""


@dataclass(frozen=True)
class Ref(Expr):
    """The object bound to var itself (used to set a pointer); reads no attribute value."""
    var: Var


@dataclass(frozen=True)
class Cmp(Expr):
    op: str
    left: Expr
    right: Expr

    def children(self):
        return (self.left, self.right)


@dataclass(frozen=True)
class And(Expr):
    args: Tuple[Expr, ...]

    def children(self):
        return self.args


@dataclass(frozen=True)
class Implies(Expr):
    left: Expr
    right: Expr

    def children(self):
        return (self.left, self.right)


@dataclass(frozen=True)
class Exists(Expr):
    vars: Tuple[Var, ...]
    body: Expr

    def children(self):
        return (self.body,)


@dataclass(frozen=True)
class ForAll(Expr):
    vars: Tuple[Var, ...]
    body: Expr

    def children(self):
        return (self.body,)


@dataclass(frozen=True)
class Count(Expr):
    """sum over objects of var's type of [body]."""
    var: Var
    body: Expr

    def children(self):
        return (self.body,)


@dataclass(frozen=True)
class Sum(Expr):
    vars: Tuple[Var, ...]
    body: Expr

    def children(self):
        return (self.body,)


@dataclass(frozen=True)
class Arith(Expr):
    op: str
    args: Tuple[Expr, ...]

    def children(self):
        return self.args


@dataclass(frozen=True)
class Func(Expr):
    """A general function: opaque, its arguments are read in full."""
    name: str
    args: Tuple[Expr, ...]

    def children(self):
        return self.args


@dataclass(frozen=True)
class Law(Expr):
    """A constant probability law, e.g. {"type": "exponential", "mean": 10}."""
    spec: Tuple[Tuple[str, Any], ...]

    @staticmethod
    def of(d):
        return Law(tuple(sorted((k, tuple(v) if isinstance(v, list) else v) for k, v in d.items())))

    def as_dict(self):
        return dict(self.spec)


@dataclass(frozen=True)
class Table(Expr):
    """cells[(i_1, ..., i_m)] for index expressions index = (e_1, ..., e_m)."""
    name: str
    index: Tuple[Expr, ...]
    cells: Tuple[Tuple[Tuple[Any, ...], Law], ...]

    def children(self):
        return self.index

    def cell_dict(self):
        return dict(self.cells)


@dataclass(frozen=True)
class Residual(Expr):
    """Law of the remaining duration of `law` given that `elapsed` has already passed."""
    law: Expr
    elapsed: Elapsed

    def children(self):
        return (self.law,)


@dataclass(frozen=True)
class Integral(Expr):
    body: Expr

    def children(self):
        return (self.body,)


@dataclass(frozen=True)
class Decision(Expr):
    """Decision-variable instance x(v_1, ..., v_m) (an input of Con / Obj / Mom, not a reader)."""
    name: str
    vars: Tuple[Var, ...]


@dataclass(frozen=True)
class Write(Expr):
    """v(o, attr) := value."""
    var: Var
    attr: str
    value: Expr

    def children(self):
        return (self.value,)


@dataclass(frozen=True)
class WriteThrough(Expr):
    """v(v(o, ptr), attr) := value (write to the pointer's target)."""
    var: Var
    ptr: str
    target_type: str
    attr: str
    value: Expr

    def children(self):
        return (self.value,)


@dataclass(frozen=True)
class Create(Expr):
    """A new object of var's type with the given writes (gen)."""
    var: Var
    writes: Tuple[Write, ...]

    def children(self):
        return self.writes


@dataclass(frozen=True)
class DeleteThrough(Expr):
    var: Var
    ptr: str


@dataclass(frozen=True)
class Event(Expr):
    """An event of beh: when `guard` holds (and the event fires), apply `effects`."""
    name: str
    params: Tuple[Var, ...]
    guard: Expr
    effects: Tuple[Expr, ...]

    def children(self):
        return (self.guard,) + self.effects


@dataclass(frozen=True)
class Group(Expr):
    """A reader whose output is a tuple of outputs (one per part)."""
    parts: Tuple[Expr, ...]

    def children(self):
        return self.parts


# ======================================================================== attribute kinds


@dataclass(frozen=True)
class AttrSpec:
    otype: str
    name: str
    kind: str                 # "Id" | "Ptr" | "Time" | "Val"
    domain: Any               # tuple of values (finite), or "N" / "T" / "ids" (infinite)
    target: str = None        # for Ptr: the target type

    @property
    def finite(self):
        return isinstance(self.domain, tuple)


def kind_from_domain(domain):
    """Kind of an attribute from its declared domain (PLAN Step 1, formulation 'Kinds of attribute')."""
    tag = domain[0]
    return {"id": "Id", "ptr": "Ptr", "time": "Time", "enum": "Val", "nat": "Val"}[tag]


# ======================================================================== partitions

ALL = "ALL"
KEEP = "KEEP"


def n_groups(p, spec):
    if p == ALL:
        return 1
    if p == KEEP:
        return len(spec.domain) if spec.finite else float("inf")
    return len(p)


def normalise(p, spec):
    """Turn a finite partition into ALL / KEEP when it is one of the two extremes."""
    if p in (ALL, KEEP) or not spec.finite:
        return p
    if len(p) == 1:
        return ALL
    if len(p) == len(spec.domain):
        return KEEP
    return p


def combine(p, q, spec):
    """Common refinement: v ~ v' iff v ~_p v' and v ~_q v' (the join f_a = V_rho f_{rho,a})."""
    if p == ALL:
        return q
    if q == ALL:
        return p
    if p == KEEP or q == KEEP:
        return KEEP
    out = set()
    for g in p:
        for h in q:
            gh = g & h
            if gh:
                out.add(frozenset(gh))
    return normalise(frozenset(out), spec)


def partition_by(spec, key):
    """Partition a finite domain by a key function."""
    groups = {}
    for v in spec.domain:
        groups.setdefault(key(v), set()).add(v)
    return normalise(frozenset(frozenset(g) for g in groups.values()), spec)


def show_partition(p, spec):
    if p == ALL:
        return "{Dom}" if not spec.finite else "{" + ", ".join(map(str, spec.domain)) + "}"
    if p == KEEP:
        if spec.finite:
            return " | ".join("{%s}" % v for v in spec.domain)
        return "one group per value"
    order = {v: i for i, v in enumerate(spec.domain)}
    gs = sorted((sorted(g, key=order.get) for g in p), key=lambda g: order[g[0]])
    return " | ".join("{" + ", ".join(map(str, g)) + "}" for g in gs)


# ======================================================================== occurrences

@dataclass
class Occ:
    case: str                 # "2" | "3" | "4" | "5" | "naming" | "through"
    detail: Any = None
    edge_to: Tuple[str, str] = None   # set if the occurrence is inside a write's value


def _matches(e, otype, attr):
    if isinstance(e, (Attr, Elapsed)):
        return e.var.otype == otype and e.attr == attr
    if isinstance(e, Through):
        return (e.target_type == otype and e.attr == attr) or (e.var.otype == otype and e.ptr == attr)
    return False


def occurrences(expr, otype, attr):
    """All occurrences of (otype, attr) in expr, each classified (cases 2-5, naming, through)."""
    out = []

    def leaf(e, ctx, edge):
        """e is an attribute leaf matching (otype, attr); ctx says where it sits."""
        if isinstance(e, Through) and e.var.otype == otype and e.ptr == attr:
            out.append(Occ("through", (e.target_type, e.attr), edge))
            if not (e.target_type == otype and e.attr == attr):
                return
        if isinstance(e, Elapsed):
            out.append(Occ("5" if ctx == "residual" else "4", ctx if ctx != "residual" else None, edge))
            return
        out.append(Occ("4", ctx, edge))

    def walk(e, ctx, edge):
        if _matches(e, otype, attr):
            leaf(e, ctx, edge)
            return
        if isinstance(e, Cmp):
            for side, other in ((e.left, e.right), (e.right, e.left)):
                if _matches(side, otype, attr) and isinstance(other, Const):
                    if isinstance(side, Through) and side.var.otype == otype and side.ptr == attr:
                        out.append(Occ("through", (side.target_type, side.attr), edge))
                    else:
                        out.append(Occ("2", (e.op, other.value), edge))
                    return
            walk(e.left, "cmp-attr", edge)
            walk(e.right, "cmp-attr", edge)
            return
        if isinstance(e, Table):
            for i, ix in enumerate(e.index):
                if _matches(ix, otype, attr):
                    if isinstance(ix, Through) and ix.var.otype == otype and ix.ptr == attr:
                        out.append(Occ("through", (ix.target_type, ix.attr), edge))
                    else:
                        out.append(Occ("3", (e, i), edge))
                else:
                    walk(ix, "arith", edge)
            return
        if isinstance(e, Residual):
            walk(e.law, ctx, edge)
            if _matches(e.elapsed, otype, attr):
                out.append(Occ("5", e.law, edge))
            return
        if isinstance(e, Decision):
            for v in e.vars:
                if v.otype == otype and attr == "id":
                    out.append(Occ("naming", e.name, edge))
            return
        if isinstance(e, (Write, WriteThrough)):
            dst_type = e.var.otype if isinstance(e, Write) else e.target_type
            walk(e.value, "arith", (dst_type, e.attr))
            return
        if isinstance(e, Create):
            for w in e.writes:
                walk(w, ctx, edge)
            return
        if isinstance(e, (Arith, Func)):
            for c in e.children():
                walk(c, "arith", edge)
            return
        for c in e.children():
            walk(c, ctx, edge)

    walk(expr, "top", None)
    return out


def is_memoryless(law_expr):
    """A duration law is memoryless iff every law it can select is exponential."""
    if isinstance(law_expr, Law):
        return law_expr.as_dict().get("type") == "exponential" or law_expr.as_dict().get("distribution") == "exponential"
    if isinstance(law_expr, Table):
        return all(is_memoryless(c) for _, c in law_expr.cells)
    return False


def _table_partition(table, pos, spec):
    """Case 3: v ~ v' iff the cells agree for every value of the other index positions."""
    cells = table.cell_dict()
    others = sorted({k[:pos] + k[pos + 1:] for k in cells})

    def row(v):
        return tuple(cells.get(o[:pos] + (v,) + o[pos:]) for o in others)
    return partition_by(spec, row)


def _constants_partition(cmps, spec):
    """Case 2: the regions cut by the constants (truth vector of every comparison)."""
    ops = {"==": lambda x, c: x == c, "!=": lambda x, c: x != c, "<": lambda x, c: x < c,
           "<=": lambda x, c: x <= c, ">": lambda x, c: x > c, ">=": lambda x, c: x >= c}
    if not spec.finite:
        return KEEP          # numeric regions are not needed on Fig. 2; be conservative
    return partition_by(spec, lambda v: tuple(ops[op](v, c) for op, c in cmps))


def occ_partition(occ, spec):
    """f contributed by one occurrence (direct reads only; naming / through handled by the caller)."""
    if occ.case == "2":
        return _constants_partition([occ.detail], spec)
    if occ.case == "3":
        table, pos = occ.detail
        if not spec.finite:
            spec = AttrSpec(spec.otype, spec.name, spec.kind, tuple(sorted({k[pos] for k, _ in table.cells})))
        return _table_partition(table, pos, spec)
    if occ.case == "4":
        return KEEP
    if occ.case == "5":
        return ALL if is_memoryless(occ.detail) else KEEP
    return ALL               # naming, through: they split nothing of this attribute's own domain


@dataclass
class ReadResult:
    reader: str
    otype: str
    attr: str
    cases: Tuple[str, ...]    # sorted set of cases found ("1" if none)
    partition: Any            # f_{rho,a} from direct reads
    through: Tuple = ()       # targets read through the pointer
    naming: bool = False
    edges: Tuple = ()         # (dst_type, dst_attr, partition the read would contribute)
    detail: str = ""


def classify(reader_name, expr, spec):
    """f_{rho,a} and the read cases for reader rho and attribute a (Def. 3)."""
    occs = occurrences(expr, spec.otype, spec.name)
    direct = [o for o in occs if o.edge_to is None]
    edges = [o for o in occs if o.edge_to is not None]
    part = ALL
    details = []
    part_spec = spec
    for o in direct:
        if o.case in ("naming", "through"):
            continue
        part = combine(part, occ_partition(o, part_spec), part_spec)
        if o.case == "2":
            details.append("%s %s" % o.detail)
        elif o.case == "3":
            details.append("index %d of %s" % (o.detail[1], o.detail[0].name))
        elif o.case == "5":
            details.append("law %s" % ("memoryless" if is_memoryless(o.detail) else "not memoryless"))
        elif o.case == "4":
            details.append("opaque (%s)" % o.detail)
    cases = sorted({o.case for o in direct if o.case not in ("naming", "through")}) or ["1"]
    edge_list = tuple((o.edge_to[0], o.edge_to[1], occ_partition(o, part_spec)) for o in edges)
    return ReadResult(
        reader=reader_name, otype=spec.otype, attr=spec.name, cases=tuple(cases),
        partition=part,
        through=tuple(sorted({o.detail for o in direct if o.case == "through"})),
        naming=any(o.case == "naming" for o in direct),
        edges=edge_list, detail="; ".join(details))


# ======================================================================== attribute sets

def attribute_set_groups(readers, specs, otype):
    """f_O over the finite non-Id, non-Time, non-Ptr attributes of otype, jointly (attribute-set version).

    Two attribute sets are equivalent for rho iff no occurrence in rho tells them apart; for a table
    indexed by several attributes of the same object, the cells are compared jointly over those
    positions.  Returns (number of joint groups, number of grid cells = product of per-attribute groups,
    the joint groups).
    """
    attrs = [s for s in specs if s.otype == otype and s.kind == "Val" and s.finite]
    combos = list(product(*[s.domain for s in attrs]))
    names = [s.name for s in attrs]

    def key(combo):
        val = dict(zip(names, combo))
        k = []
        for rname, expr in readers.items():
            tables = {}
            for s in attrs:
                for o in occurrences(expr, otype, s.name):
                    if o.edge_to is not None or o.case in ("naming", "through"):
                        continue
                    if o.case == "3":
                        tables.setdefault(id(o.detail[0]), [o.detail[0], {}])[1][o.detail[1]] = s.name
                    else:
                        p = occ_partition(o, s)
                        k.append((rname, s.name, o.case, _group_of(p, val[s.name])))
            for table, posmap in tables.values():
                cells = table.cell_dict()
                pos = sorted(posmap)
                others = sorted({tuple(x for i, x in enumerate(kk) if i not in posmap) for kk in cells})
                row = []
                for oth in others:
                    it = iter(oth)
                    full = tuple(val[posmap[i]] if i in posmap else next(it) for i in range(len(table.index)))
                    row.append(cells.get(full))
                k.append((rname, table.name, tuple(pos), tuple(row)))
        return tuple(k)

    groups = {}
    for c in combos:
        groups.setdefault(key(c), []).append(dict(zip(names, c)))
    return list(groups.values()), names


def _group_of(p, v):
    if p == ALL:
        return "ALL"
    if p == KEEP:
        return v
    for g in p:
        if v in g:
            return tuple(sorted(map(str, g)))
    raise KeyError(v)
