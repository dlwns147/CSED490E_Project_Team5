#!/usr/bin/env python3
"""Infrastructure regression checks; not a benchmark of an LLM."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"scripts"))
import judge

class MatchingHarnessTests(unittest.TestCase):
    def grade(self, graph, output, optimum):
        with tempfile.TemporaryDirectory() as folder:
            p=Path(folder)
            (p/"input").write_text(graph)
            (p/"output").write_text(output)
            (p/"answer").write_text(str(optimum)+"\n")
            return judge.check_output(p/"input",p/"output",p/"answer")["status"]

    def test_alternative_maxima(self):
        graph="2 2 4\n0 0\n0 1\n1 0\n1 1\n"
        self.assertEqual(self.grade(graph,"2\n0 0\n1 1\n",2),"ACCEPTED")
        self.assertEqual(self.grade(graph,"2\n0 1\n1 0\n",2),"ACCEPTED")

    def test_greedy_suboptimal(self):
        self.assertEqual(self.grade("2 2 3\n0 0\n0 1\n1 0\n","1\n0 0\n",2),"WRONG_ANSWER")

    def test_malformed_outputs(self):
        graph="2 2 2\n0 0\n1 1\n"
        for output in ["2\n0 0\n0 0\n","2\n0 1\n1 0\n","2\n0 0\n",
                       "2\n0 0\n1 1\n999\n","garbage\n","-1\n"]:
            with self.subTest(output=output):
                self.assertEqual(self.grade(graph,output,2),"WRONG_ANSWER")

    def probe(self, code, **limits):
        with tempfile.TemporaryDirectory() as work:
            return judge.sandbox(work,["/usr/bin/python3","-c",code],**limits)

    def test_gold_and_home_not_mounted(self):
        code="from pathlib import Path; assert not Path('/home/maz2r').exists(); assert not Path('/work/data').exists(); print('isolated')"
        result=self.probe(code)
        self.assertEqual(result["status"],"OK")
        self.assertEqual(result["stdout"],b"isolated\n")

    def test_work_symlink_cannot_replace_parent_output(self):
        with tempfile.NamedTemporaryFile() as secret:
            secret.write(b"PRIVATE-ANSWER"); secret.flush()
            code="import os; os.symlink("+repr(secret.name)+",'/work/execute.stdout'); print('real output')"
            result=self.probe(code)
            self.assertEqual(result["status"],"OK")
            self.assertEqual(result["stdout"],b"real output\n")

    def test_network_namespace(self):
        result=self.probe("import socket; s=socket.socket(); s.settimeout(.2); r=s.connect_ex(('1.1.1.1',443)); assert r != 0; print('blocked')")
        self.assertEqual(result["status"],"OK")

    def test_runtime_failure(self):
        self.assertEqual(self.probe("raise RuntimeError('intentional')")["status"],"RUNTIME_ERROR")

    def test_wall_timeout(self):
        self.assertEqual(self.probe("import time; time.sleep(10)",cpu=2,wall=.15)["status"],"TIME_LIMIT")

    def test_cpu_timeout(self):
        self.assertEqual(self.probe("while True: pass",cpu=1,wall=4)["status"],"TIME_LIMIT")

    def test_output_limit(self):
        code="import os,signal; signal.signal(signal.SIGXFSZ,signal.SIG_DFL); data=b'x'*65536\nwhile True: os.write(1,data)"
        self.assertEqual(self.probe(code,output=1)["status"],"OUTPUT_LIMIT")

    def test_compile_failure(self):
        with tempfile.TemporaryDirectory() as folder,tempfile.TemporaryDirectory() as work:
            source=Path(folder)/"bad.cpp"; source.write_text("this is not C++")
            self.assertNotEqual(judge.compile_source(source,work)["status"],"OK")

    def test_frozen_splits(self):
        self.assertEqual({s:len(judge.cases(s)) for s in ["public","dev","evaluation"]},
                         {"public":1,"dev":40,"evaluation":43})

if __name__=="__main__":
    unittest.main(verbosity=2)
