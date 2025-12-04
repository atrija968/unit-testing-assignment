import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..")))
from app.models import ItemStore

def test_add_and_all():
    s = ItemStore()
    assert s.all() == []
    item = s.add("apple")
    assert item["id"] == 1
    assert item["name"] == "apple"
    assert len(s.all()) == 1

def test_clear_resets_ids():
    s = ItemStore()
    s.add("a")
    s.clear()
    i = s.add("b")
    assert i["id"] == 1
