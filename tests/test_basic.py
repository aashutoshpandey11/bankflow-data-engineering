
def test_bankflow_basic_calculation():
    amount = 1000
    tax = 100

    total = amount + tax

    assert total == 1100


def test_bankflow_transaction_amount_is_positive():
    amount = 500

    assert amount > 0
