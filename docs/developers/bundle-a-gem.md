# Bundle an application as a gem

This guide starts with an executable you have already built for the x86-64 quartz preview. Use the preview's `gem` CLI and test the result in the same preview. The native quartz SDK and its compatibility contract are still under development.

## Stage the application

From your build directory, copy the executable into a clean payload. Here the executable is named `hello`.

```sh
mkdir -p payload/usr/bin
install -m 0755 ./hello payload/usr/bin/hello
```

Stage the resources and private libraries your application needs alongside the executable. Keep library and resource lookups relative to the bundle so the app can run after it moves. The quartz base supplies the userspace libraries and services that it exposes to apps. If a dependency calls a distro-specific service, adapt that call to the corresponding quartz interface when available.

## Add the manifest

Save this as `payload/gem.scm`. Replace the example ID with one you control and use the version you intend to ship. The entry path is relative to the payload root.

```scheme
(gem
  (format 1)
  (id "org.example.hello")
  (version "1.0.0")
  (name "Hello")
  (entry "main" "usr/bin/hello"))
```

The manifest is read as data during packaging and installation.

The preview currently uses the format 1 `id` field shown here.
See [Gem identity and release lines](../reference/gem-identity.md) for
the approved design for publisher names, UUIDs, and side-by-side installs.

## Pack, install, and launch

```sh
gem pack payload org.example.hello.gem
gem inspect org.example.hello.gem
gem install ./org.example.hello.gem
gem launch-id org.example.hello
```

Run the install and launch as your normal user in a quartz preview. Confirm the installed file appears under `~/Applications` and the app can find its resources without the build directory. If you build on another machine, copy the finished `.gem` into the preview before running the install command.
