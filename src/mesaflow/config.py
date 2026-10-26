"""Pipeline configuration loading and validation."""

from dataclasses import dataclass, field


@dataclass
class PipelineConfig:
    """Validated configuration for a single pipeline."""

    name: str
    parallelism: int = 1
    options: dict = field(default_factory=dict)


def load_config(raw):
    """Build a PipelineConfig from a mapping.

    The legacy ``pipeline_name`` alias is no longer accepted.
    """
    return PipelineConfig(**raw)
