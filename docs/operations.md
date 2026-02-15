# Operations guide

## Deploying a pipeline

1. Write a `pipeline.yaml` describing the source, sink and parallelism.
2. Start the worker with `mesaflow --config pipeline.yaml`.
3. Point the HTTP source at the ingestion endpoint exposed by `mesaflow.api`.

## State retention

Checkpoints are stored in the configured state directory. Keep at least two
checkpoint generations so a failed task can be resumed from the previous
committed watermark.
