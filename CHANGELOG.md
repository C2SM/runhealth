# Changelog

All notable changes to `runhealth` are recorded in this file. The format
follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the
project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html)
from 1.0.0 on. The [stability promise](https://c2sm.github.io/runhealth/stability.html)
states which interfaces a minor or patch release keeps compatible.

## [1.0.0] - 2026-11-30

The first stable release. The command line options, the profile format and
`summary.json` are now public interfaces that change only with a new major
version, or with a deprecation period.

### Added

- The YAML profile format is versioned with an optional `schema_version` key
  (currently 1) and validated on load: an unknown key, a value of the wrong
  type or a regular expression that does not compile is reported with the file
  name and the key, instead of being ignored, and `runhealth` exits with
  code 2.
- A documented stability promise covering the command line, the profile format
  and `summary.json`, but not the HTML layout or the figure styling.
- The package is published on [PyPI](https://pypi.org/project/runhealth/) and
  can be installed with `uv tool install runhealth` or `pip install runhealth`.
- The test suite runs on Python 3.11 to 3.13, with and without the `output`
  extra, on every pull request and before every release.
- The model output of a coupled run is checked per component. The `icon`
  profile defines the atmosphere and an optional ocean component with
  potential temperature, salinity and current speed. `--output-glob` and
  `--grid` are repeatable, and `--output-glob` accepts `COMPONENT=PATTERN`.
- The report is laid out as a dashboard: a sidebar table of contents, stat
  cards with a health summary, a grid of figures with SVG and PNG export, an
  expanded view and log scale and smoothing toggles, and a customize panel
  whose settings are kept per browser.
- This changelog; the release notes on GitHub are taken from it.

### Changed

- `summary.json` nests the output diagnostics by component, and its
  `schema_version` is 2. The check keys of the output diagnostics carry the
  component name, such as `output_values_atm`.
- `--output-dir auto` resolves to the task directory of a Sirocco chunk and
  searches one level of subdirectories for the output files.

## [0.10.0] - 2026-10-29

### Added

- `--fail-on` turns the worst run grade into the exit code.
- A machine-readable `summary.json` is written beside every report.
- `--job-id` restricts the analysis to the logs of selected SLURM jobs.
- Sirocco task logs are recognized; the runs of a workflow are grouped and its
  restart chunks linked.
- `--output-dir` diagnoses the model output: extremes, non-finite values and
  completeness.
- Documentation on running `runhealth` as a SLURM job after the model job and
  as a Sirocco task.

### Fixed

- Dropped flow-control messages of the network are graded as a warning, never
  as a failure.

## [0.9.0] - 2026-09-30

### Added

- The time each coupled component waits for its partner is measured.

## [0.8.0] to [0.8.1] - 2026-09-30

### Added

- The table of contents remembers its folded headings, and one toggle folds or
  unfolds all of them.

## [0.7.0] to [0.7.4] - 2026-09-29 to 2026-09-30

### Added

- Numerical stability checks on the values a model reports about itself, such
  as wind maxima.
- Long progress series are binned instead of cut off.
- The table of contents lists the checks with their grades and icons, and its
  top-level headings fold.
- A much slower I/O series is plotted on a secondary y axis.

### Fixed

- I/O events written together are merged before the cadence is measured.

## [0.5.0] to [0.6.0] - 2026-09-25

### Added

- SLURM accounting, a diagnostics directory and a hang watchdog are read.
- Steady-state rate and SDPD; network timeouts are graded.
- Simulated model time on the progress axis.
- The executable and its build, compared with the previous run.
- The version number and links to the documentation in the report header.

### Fixed

- Logs are parsed again when a profile changes.

## [0.4.0] to [0.4.1] - 2026-09-21

### Added

- Wall-time gaps between output files are monitored and plotted.
- The coupling cost of each component is reported.
- Full-text search over every run script, a run switcher, and a diff of a run
  script against the previous run of the same kind.

## [0.1.0] to [0.3.0] - 2026-09-04 to 2026-09-10

### Added

- The first releases: profile-driven parsing of batch logs, an HTML report
  with interactive SVG figures, reading logs from a remote host over `ssh` and
  `rsync`, and the documentation site.

[1.0.0]: https://github.com/C2SM/runhealth/compare/v0.10.0...v1.0.0
[0.10.0]: https://github.com/C2SM/runhealth/compare/v0.9.0...v0.10.0
[0.9.0]: https://github.com/C2SM/runhealth/compare/v0.8.1...v0.9.0
[0.8.0]: https://github.com/C2SM/runhealth/compare/v0.7.4...v0.8.0
[0.8.1]: https://github.com/C2SM/runhealth/compare/v0.8.0...v0.8.1
[0.7.0]: https://github.com/C2SM/runhealth/compare/v0.6.0...v0.7.0
[0.7.4]: https://github.com/C2SM/runhealth/compare/v0.7.3...v0.7.4
[0.6.0]: https://github.com/C2SM/runhealth/compare/v0.5.2...v0.6.0
[0.5.0]: https://github.com/C2SM/runhealth/compare/v0.4.1...v0.5.0
[0.4.0]: https://github.com/C2SM/runhealth/compare/v0.3.0...v0.4.0
[0.4.1]: https://github.com/C2SM/runhealth/compare/v0.4.0...v0.4.1
[0.3.0]: https://github.com/C2SM/runhealth/compare/v0.2.0...v0.3.0
[0.1.0]: https://github.com/C2SM/runhealth/releases/tag/v0.1.0
