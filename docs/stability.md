# Stability

From version 1.0 on, `runhealth` follows
[semantic versioning](https://semver.org/). What a release with the same major
version does not break is listed below; everything else may change in any
release.

## Covered

- **Command-line options** described in the [CLI reference](cli.md), their
  meaning and the [exit codes](cli.md#exit-codes). An option is removed or
  changes its meaning only in a new major version, after it has been deprecated
  with a warning in at least one earlier release.
- **The profile format** described in the [profile reference](profile-reference.md).
  A profile that is valid for one 1.x release remains valid for every later
  1.x release. The format carries its own
  [`schema_version`](profile-reference.md#schema-version-and-validation).
- **`summary.json`**, as described in [Output formats](usage.md#output-formats).
  Fields may be added; a field is only removed or changed together with an
  increase of its own `schema_version`.

## Not covered

- The layout of the HTML, Markdown and PDF reports, the wording of checks and
  the styling of figures. These are meant for reading and improve from release
  to release; scripts should read `summary.json` instead.
- The grade a given log receives. Checks are refined over time, so a run may be
  graded differently by a later release.
- The thresholds and patterns of the bundled profiles, which a site can
  override.
- The Python API. The modules of the `runhealth` package are internal; use the
  command line.
