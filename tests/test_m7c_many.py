import json
import unittest
from fractions import Fraction as R
from sympy import factorint, primerange
from sigmagraph import m7c_many as m


class ManyTest(unittest.TestCase):
    def test_small(self):
        a = [p for p in primerange(5,m.L+1) if m.possible(p)]
        self.assertEqual(len(a),74)
        self.assertEqual(min(a),4297)
        self.assertEqual(a,json.loads((m.NOTES/"m7c-5.json").read_text())["alive"])

    def test_mutations(self):
        for proof,edges in [({"100001":[1,[]]},{}),({},{"100":[7]}),
                            ({},{"121":[121]}),({},{"49":[7,7]})]:
            with self.assertRaises(ValueError):
                m.validate(dict(proof=proof,edges=edges))

    def test_interval(self):
        alive = json.loads((m.NOTES/"m7c-5.json").read_text())["alive"]
        absent = set(primerange(5,m.L+1))-set(alive)
        ref = m.middle(absent,2100003,137521)
        self.assertEqual(m.interval(alive,2100003),ref)

    def test_squarefree(self):
        sums = m.sums(500)
        for n in range(1,501):
            factors = factorint(n)
            v = R(1)
            for p,a in factors.items():
                rho = 3 if p%3==1 else 1
                v *= R(rho,p-rho) if a==1 else 0
            self.assertTrue(0<=m.S*v-(sums[n]-sums[n-1])<10)

    def test_final(self):
        r = json.loads((m.NOTES/"m7c-5.json").read_text())
        self.assertEqual(m.conclusion({k:r[k] for k in
            ("alive","small_units","middle_units","middle_count")},r["cap"]),r)
        self.assertLess(r["log_upper_units"],r["log_lower_units"])
        self.assertFalse(m.conclusion(r,10**15)["contradiction"])

    def test_high_window(self):
        # Start a temporary copy of the C++ sieve close to the last block
        # with all *prime* strikes offset directly. Compare with direct
        # arithmetic there, including the p^2 threshold for large p.
        import tempfile, subprocess
        from pathlib import Path
        data = json.loads((m.NOTES/"m7c-5.json").read_text())
        alive = set(data["alive"])
        absent = set(primerange(5,m.L+1))-alive
        src = Path(m.__file__).with_name("m7c_interval.cpp").read_text()
        B = 1<<19
        offset = ((m.Y-m.L)//(2*B))*B
        start = m.L+1+2*offset
        replacement = """
    for(auto &h:hits) {
        if(h.next<OFFSET) h.next+=((OFFSET-h.next+h.step-1)/h.step)*h.step;
        h.next-=OFFSET;
    }
    for(I lo=OFFSET;""".replace("OFFSET",str(offset)+"LL")
        src = src.replace("for(I lo=0;",replacement)
        with tempfile.TemporaryDirectory() as folder:
            prog = Path(folder)/"check.cpp"
            prog.write_text(src)
            exe = str(Path(folder)/"check")
            subprocess.run(["g++","-O3",str(prog),"-o",exe],check=True)
            inp = " ".join(map(str,[m.Y]+sorted(alive)))
            actual = subprocess.check_output([exe],input=inp,text=True).split()
        # Direct integer positions, no C++ block index transformations.
        mask = bytearray([1])*(m.Y+1-start)
        for p in primerange(2,m.isqrt(m.Y)+1):
            j = (-start)%p
            mask[j::p] = bytes(1+(len(mask)-1-j)//p)
        for p in absent:
            if p%3==1:
                for a in m.roots(p):
                    j = (a-start)%p
                    mask[j::p] = bytes(1+(len(mask)-1-j)//p)
        labels = [start+i for i,hit in enumerate(mask) if hit]
        self.assertEqual(list(map(int,actual)),[len(labels),
                         sum((m.S+p-1)//p for p in labels)])

    def test_row(self):
        from sigmagraph.restricted import build_restrained_model
        model = build_restrained_model()
        row = m.cut(model)
        self.assertEqual(row.rhs,650000000001)
        self.assertEqual({model.variables[i]:a for i,a in row.coefficients},
                         {"ch:C1":1,"ch:D1":1})
