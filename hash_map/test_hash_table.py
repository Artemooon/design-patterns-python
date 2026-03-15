import pytest
from hash_table import HashTable


@pytest.fixture
def created_hash_table():
    sample_data = HashTable(capacity=100)
    sample_data["hola"] = "hello"
    sample_data[98.6] = 45
    sample_data[False] = True
    sample_data["test"] = None
    return sample_data


def test_should_create_hashtable():
    assert HashTable(capacity=100) is not None


def test_should_report_capacity():
    assert len(HashTable(capacity=100)) == 100


def test_should_create_empty_values_slots():
    expected_values = [None] * 3
    hash_table = HashTable(capacity=3)

    actual_values = hash_table.pairs

    assert actual_values == expected_values

def test_should_insert_key_value_pairs(created_hash_table):

    assert ("hola", "hello") in created_hash_table.pairs
    assert (98.6, 45) in created_hash_table.pairs
    assert (False, True) in created_hash_table.pairs
    assert ("test", None) in created_hash_table.pairs

def test_should_find_value_by_key(created_hash_table):
    assert created_hash_table["hola"] == "hello"
    assert created_hash_table["test"] == None
    assert created_hash_table[98.6] == 45
    assert created_hash_table[False] == True

def test_should_delete_key_value_pair(created_hash_table):
    assert "hola" in created_hash_table
    assert (98.6, 45) in created_hash_table.pairs

    del created_hash_table[98.6]

    assert "hola" in created_hash_table
    assert ("hola", "hello") in created_hash_table.pairs

    assert 98.6 not in created_hash_table
    assert (98.6, 45) not in created_hash_table.pairs

def test_should_contain_key_in_pairs(created_hash_table):
    assert "hola" in created_hash_table
    assert 98.6 in created_hash_table
    assert False in created_hash_table
    assert "test" in created_hash_table

    assert "some_random_key" not in created_hash_table

@pytest.mark.skip
def test_should_not_shrink_when_removing_elements():
    pass
