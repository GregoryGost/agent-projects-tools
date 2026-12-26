# Task inputs and packaging

Compare the compiled output, enhanced classes and dependencies used by test, `jar`, `bootJar` and distribution tasks. Wire producer outputs as inputs. Avoid mutating another task's output directory after it has been snapshotted. Ensure archives contain the intended form exactly once.

For coverage and optional shrinking record which classes are instrumented and which are transformed. Check the launchable distribution with normal runtime flags and no build-time classpath.
