from mesaflow.windows import tumbling_windows


def test_tumbling_windows_cover_interval():
    windows = list(tumbling_windows(0, 25, 10))
    assert windows[0].start_ms == 0
    assert windows[-1].end_ms == 25
    assert len(windows) == 3


def test_tumbling_windows_respect_boundary():
    windows = list(tumbling_windows(0, 20, 10))
    assert [(w.start_ms, w.end_ms) for w in windows] == [(0, 10), (10, 20)]
