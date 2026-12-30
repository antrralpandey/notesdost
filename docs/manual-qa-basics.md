# Manual QA Basics

A defect is a difference between expected result and actual result. A good defect report contains a clear summary, steps to reproduce, expected result, actual result, severity, priority, environment, and proof such as a screenshot.

Severity means how badly a defect affects the application or user. Priority means how urgently the team should fix it. A spelling mistake on the home page can be low severity but high priority if it is customer-facing.

A test case contains a test case ID, title, preconditions, test steps, test data, expected result, and actual result. Test cases should be clear enough that another tester can execute them without asking questions.

Regression testing means re-testing existing features after a change to confirm the change did not break old functionality. Smoke testing is a quick check that the main features of a new build work before detailed testing starts.

In the software release process, code moves from development to test environment, then to staging or pre-production, and finally to production where real users use it. Feature freeze means no new features are added after a point; only bug fixes are allowed so the release can stabilize.
