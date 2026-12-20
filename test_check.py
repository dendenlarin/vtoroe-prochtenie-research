import unittest

from check import check


class Template(unittest.TestCase):
    def test_required(self):
        record = dict.fromkeys(("question", "selection", "observation", "countercheck",
                                "limits", "reuse"), "test")
        source = dict(url="https://example.org/", author="test", version="test", rights="test")
        record.update(outcome="опровергнуто", authors=["test"], steps=["test"], sources=[source])
        check(record)
        for key in record:
            with self.assertRaises(ValueError, msg=key):
                check({**record, key: None})
        for key in source:
            with self.assertRaises(ValueError, msg=key):
                check({**record, "sources": [{**source, key: ""}]})


if __name__ == "__main__":
    unittest.main()
