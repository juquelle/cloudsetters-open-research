# CloudSetters Open Research Toolkit · 0.1.0 preview

Before publishing a brief, compare cited observations and identify records needing editorial review. Runs offline with Python 3.10+ and no dependencies.

    python3 audit.py sample.json > report.json
    python3 -m unittest -v

The fictional example intentionally exits 1. Two publishers report 42 and 45 enrollments. Check the underlying sources for differences in definitions or reporting dates before choosing a figure. The report preserves input records and references rows starting at 1.

Copy sample.json and replace all eight fields with text. Use YYYY-MM-DD for accessed and an HTTPS URL without credentials. Use consistent metric names, periods, units and value formatting. Exact trimmed strings are compared, so 42 and 42.0 differ. Exit 0 means no flags, 1 means review, 2 means input error.

The tool checks citation format and completeness only. It cannot establish reachability, credibility, truth or whether the excerpt supports the claim. Reports repeat input data. Keep private material and tokens out of shared examples and reports.

## Contributing and security

Use fictional fixtures, include regression tests and run the suite before proposing changes. Report sensitive issues privately to the maintainer. Keep real credentials out of issue reports.

## License

Copyright 2026 CloudSetters LLC. Licensed under the [Apache License, Version 2.0](LICENSE).
