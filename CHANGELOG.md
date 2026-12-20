# Changelog

All notable changes to `mesaflow` are documented in this file.
The format follows Keep a Changelog and the project adheres to Semantic Versioning.

## [Unreleased]

### Breaking Changes
- drop legacy yaml fallback keys (#421)
- replace --config-file with --config (#430)

### Added
- add cron drift detector (#412)
- expose per-tenant token bucket limits (#418)

### Changed
- extract record validation helpers (#424)

### Fixed
- avoid double counting retries in latency histograms (#427)
- handle empty tumbling windows at boundaries (#409)

### Performance
- batch manifest writes during checkpoint flush (#417)

## [2.6.1] - 2026-02-14

### Fixed
- Correct watermark rollback when replaying an empty partition (#388)

## [2.6.0] - 2026-01-27

### Added
- Add Kafka source adapter with schema-registry lookup (#351)
- Support pluggable state stores through entry points (#357)

### Changed
- Move pipeline configuration validation into the builder (#362)

### Fixed
- Prevent duplicate emits after a task restart (#369)

## [2.5.3] - 2025-12-09

### Fixed
- Avoid deadlock when flushing more than eight sinks concurrently (#331)
