from unittest import TestCase

import dirtyjson
import dirtyjson.loader


class TestEquations(TestCase):
    def test_simple_equations(self):
        for text, expected in [
            ('[1+2]', 3),
            ('[2*3-1]', 5),
            ('[6/2]', 3),
            ('[7//2]', 3),
            ('[2**10]', 1024),
            ('[(0x10)|1]', 17),
            ('[(6)&3]', 2),
            ('[-(1+2)]', -3),
            ('[1e3*2]', 2000.0),
            ('[2**-1]', 0.5),
        ]:
            self.assertEqual(dirtyjson.loads(text), [expected], text)

    def test_huge_results_raise_error(self):
        # eval() built each of these huge integers in full.
        for text in ['[9**9**7]', '[9**9**8]', '[9**9**9]', '[9**1024*9**1024]']:
            self.assertRaises(dirtyjson.Error, dirtyjson.loads, text)

    def test_equation_length_limit(self):
        limit = dirtyjson.loader.MAX_EQUATION_LENGTH
        at_limit = '+'.join(['1'] * (limit // 2))
        over_limit = '+'.join(['1'] * (limit // 2 + 1))
        self.assertTrue(len(at_limit) <= limit < len(over_limit))
        self.assertEqual(dirtyjson.loads('[' + at_limit + ']'), [limit // 2])
        self.assertRaises(dirtyjson.Error, dirtyjson.loads, '[' + over_limit + ']')

    def test_arithmetic_errors_raise_error(self):
        for text in ['[1/0]', '[1//0]', '[1(2)]', '[2.0**9999]']:
            self.assertRaises(dirtyjson.Error, dirtyjson.loads, text)
