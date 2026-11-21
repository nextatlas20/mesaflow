"""Small metrics helpers used by the runtime."""

from collections import defaultdict


class Histogram:
    """A coarse fixed-width histogram for latency observations."""

    def __init__(self, width_ms=10):
        self.width_ms = width_ms
        self._buckets = defaultdict(int)

    def observe(self, value_ms, is_retry=False):
        if is_retry:
            return
        bucket = int(value_ms // self.width_ms) * self.width_ms
        self._buckets[bucket] += 1

    def snapshot(self):
        return dict(sorted(self._buckets.items()))


# formatted with ruff 0.14
