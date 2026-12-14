# Distribution review for 2.0.0

This private release grants no public redistribution license. The supplied project contains skill instructions, Python utilities, tests, examples, packaging and evaluation records. No third-party implementation, fonts, model weights, media or bundled interpreter were identified in the code or ZIP contents. No upstream license file accompanied the export. These observations cannot establish ownership.

## Before any public release

1. Obtain the rights holder's confirmation covering operator materials, generated or contributed text and code, and any earlier role instructions. Check the terms for each source excerpt, evaluation answer and log. Remove private records or material without redistribution clearance.
2. For cleared original work, consider the [MIT license](https://opensource.org/license/mit). Confirm the copyright holder and year first. Preserve the copyright and permission notice in copies or substantial portions. Keep separate notices and terms for any third-party material.
3. Retain external documentation as links. No rights to provider names or marks are implied. Review host terms before distributing through a marketplace.

The utilities import only the Python standard library. See [security](../SECURITY.md) for interpreter and optional FFmpeg terms. CI uses GitHub Actions checkout and the test-only jsonschema validator and its dependencies from the runner or package index. They are not shipped in skill archives. Recheck licenses and notices before vendoring any dependency.
