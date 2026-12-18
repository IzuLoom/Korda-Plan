# SR-BUILD · Create the isolated library and lab builds

Design commit `d16fe4fe38708b95a9270cee854c8828fc9cceea`

Start dependencies `none`

Acceptance dependencies `none`

Write scopes `settings.gradle.kts, gradle/libs.versions.toml, gradle/verification-metadata.xml, modules/signalr/build.gradle.kts, modules/signalr/gradle.lockfile, modules/signalr-spring/build.gradle.kts, modules/signalr-spring/gradle.lockfile, tests/signalr/build.gradle.kts, tests/signalr/gradle.lockfile, tests/signalr/src/main/java/lab/bootstrap/**`

Validation `SR-B01, SR-B02`

## Inputs

- [SR-ARCH revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/architecture.md)
- [SR-LAB revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/lab.md)
- [SR-SPRING revision 2](https://github.com/IzuLoom/Korda-Design/blob/d16fe4fe38708b95a9270cee854c8828fc9cceea/docs/signalr/contracts/spring.md)

Read the [execution rules](../README.md) and the following acceptance cases before coding.
[SR-B01](../acceptance/build.md) · [SR-B02](../acceptance/build.md)

## Implementation sequence

1. First add a build fixture that asserts the three project paths, task names and the JDK 27 toolchain and release. Record the missing-project failure. Add the settings entries, catalog aliases and plain Java plugin configurations. Use the wrapper and keep the existing MXC settings, tasks and dependency versions unchanged.
2. Define the module publication, source and Javadoc components and isolated repository URL. Wire the adapter to the core project for developer builds. Inspect the outgoing POM and Gradle module for an exact external API dependency instead of publishing a file dependency.
3. Register lab tasks listed in SR-B02 with lazy inputs. Provide the common process launcher, private work-root validation, manifest reader and role challenge utility in lab.bootstrap so individual consumer tasks can execute without the aggregate comparator. Only prepareRun stages artifacts. Reader tasks require an existing manifest. Make the lab lifecycle understand checkAll without adding network installs to configuration. A missing required runner must fail an explicit request.
4. Assign Java test forks distinct working directories. Use the same JDK 27 home for Gradle, compilation, Javadoc, workers and consumers. Reject a mismatched launcher or target. Generate dependency locks from resolved configurations and verify checksums independently. Revisit locks with the integrating owner when new inputs arrive.

## Exit

Run the SR-B01 configuration matrix from a clean tree. Before marking build wiring complete, run SR-B02 selector and missing-input tests. A configuration pass never certifies empty JARs. Real publication and consumers belong to SR-PACKAGE.
