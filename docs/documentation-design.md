# quartz documentation design

The documentation should answer three questions quickly. What can I do with
this release? How do I build and distribute an app for it? What can my app
rely on across updates? Keep all three answers on one site, with the release
and target visible on every versioned edition.

## User guide

Start with the x86-64 GNOME live demo. Explain how to boot it, sign in when
the image uses GDM, open the app grid, and find installed gems in
`~/Applications`. Explain that the live demo stores changes in RAM and
resets them on reboot. Give installed-system instructions their own pages
as installation and recovery become available.

The app management chapter should walk through opening a local gem,
installing and registering it, removing it, and browsing lode in GNOME
Software. Describe one lode catalog with `official` and `community` flags
in settings. The catalog configuration is planned. The earlier preview
already documents a signed GCC download and install. GCC is available on
demand. The GNOME demo apps are preloaded.

Add task guides for permissions, system updates, app updates, offline
recovery, and optional subsystems as the workflows become testable. When
an operation is available in both the GUI and CLI, document both on the
same page. Say what the operation changes and how to check the result.

## GNOME demo application guide

Use the demo's core gem manifest as the inventory. Link to upstream help
for general GNOME behavior and explain the quartz-specific behavior on the
app's page. The list below describes what each bundled app is for.

| App | First task to document |
|---|---|
| Files | Open `~/Applications` and locate an installed gem. |
| Console | Open a terminal and find the quartz Scheme shell. |
| Settings | Find common desktop settings and explain which changes the live image retains until reboot. |
| Parental Controls | Explain account selection and which controls are available on the documented image. |
| System Monitor | Inspect running processes and resource use. |
| Text Editor | Create and save a plain text file. |
| Calculator | Evaluate an expression and switch calculator modes. |
| Disks | Identify a drive and inspect its partitions before making changes. |
| Logs | Open current and previous boot records where available. Explain the administrator requirement for raw logs. |
| Disk Usage Analyzer | Scan a folder and find what uses the most space. |
| Clocks | Set a timer or add a world clock. |
| Software | Browse the gem catalog and explain how to find GCC in the preview. |

## Developer guide

Start with the [gem packaging tutorial](developers/bundle-a-gem.md).
Application developers need a path from compiling a program to packaging
and testing it on a quartz release that supports the documented gem format.
The SDK guide should cover the toolchain, sysroot, target architecture,
linking, debugging, and a runnable C example. The distribution maintainer
guide should cover packaging mica and libquartz alongside the host's
runtime, installing the SDK and offline docs, and providing host services
for the interfaces an app requests. Give platform contributors separate
instructions for building from source, updating GNOME patches, assembling
the reference image, and running its functional checks.

## Gem guide

Use the tutorial for a first bundle. Put format details in a reference
with the manifest grammar, bundle layout, entry points, private dependency
lookup, and inspection commands. Explain registration, in-place launch,
and lode publication as separate workflows. A gem bundles application
dependencies. The host provides the published quartz userspace.
Document permissions and foreign runtime requirements as their interfaces
become available. Per-app source delivery remains a stub.

## API and ABI reference

Give each published C function a page with a declaration, a short purpose
statement, parameters, return values and errors, ownership and lifetime
rules, permissions, threading requirements, a working example, and the
version that introduced it. Start with the
[source-derived libquartz reference](reference/libquartz.md). The current
generator reads the declarations and comments from the pinned public header.
Keep the exported identifiers and declarations tied to source. Add
reviewed Markdown for examples and behavior the declarations cannot express.

The ABI reference specifies what an existing binary depends on. Include
supported architectures, calling conventions, data layout, symbol
versions, the dynamic loader path, and any behavior or error values promised
across releases. Only mark a contract stable after it is published as such.
Cross-release compatibility testing is deferred until quartz is nearly
complete. Keep current preview verification visible in the meantime.

## Publishing and maintenance

Use one Git repository for authored Markdown and generated reference
Markdown. Pin the source commits used for the reference. Review regenerated
pages alongside source changes and keep upstream links fixed to those
commits. Build HTML with MkDocs for `docs.quartz-os.org`. Use the same
release snapshot for the optional offline bundle and publish preview
documentation with a development label.

Before publishing, run the source reference check and a strict HTML build.
Verify navigation, code samples, and search. Test any documented workflow
against the image or SDK version named on the page and mark gaps where the
feature is still planned.
