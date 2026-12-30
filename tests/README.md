# Tests

V2 starts with deterministic unit tests. Do not add tests that require paid APIs, external accounts, or internet access to the default test suite.

Every feature must include:
- normal behavior;
- invalid input;
- expected failure paths;
- permission boundary tests where applicable.

Record the exact command and actual result. A test stub or mock does not prove a real provider or sandbox works.
