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

    The old YAML loader also accepted ``pipeline_name`` as an alias.
    """
    if "pipeline_name" in raw:
        raw = {"name": raw.pop("pipeline_name"), **raw}
    return PipelineConfig(**raw)
