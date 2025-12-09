def test_shortable_shares_symbols_available():
    import ib_async
    from ib_async.ib import IB

    # Ensure the custom shortable shares support is present in this build
    assert hasattr(ib_async, "ShortableShares")
    assert hasattr(IB, "reqShortableShares")
    assert hasattr(IB, "reqShortableSharesAsync")
