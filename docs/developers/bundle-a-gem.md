# Bundle an application as a gem

Start with an executable built for your target quartz release. In this guide, the publisher is `example` and the app is `hello`. Its catalog name is `example/hello`.

This guide describes the approved gem format. The current preview CLI cannot pack or install the manifest shown here.

## Stage the application

From your build directory, copy the executable into a clean payload. Here the executable is named `hello`.

```sh
mkdir -p payload/usr/bin
install -m 0755 ./hello payload/usr/bin/hello
```

Stage the resources and private libraries your application needs alongside the executable. Keep library and resource lookups relative to the bundle so the app can run after it moves. The quartz base supplies the userspace libraries and services that it exposes to apps. If a dependency calls a distro-specific service, adapt that call to the corresponding quartz interface when available.

## Add the manifest

Save this as `payload/gem.scm`. Use your publisher and app names, and assign a UUID when you first create the app. Keep the UUID across updates and renames. The entry path is relative to the payload root.

```scheme
(gem
  (format 2)
  (publisher "example")
  (app "hello")
  (uuid "6f8d4369-8e1d-4e5f-a154-2c92590c43cb")
  (version "1.0.0")
  (name "Hello")
  (entry "main" "usr/bin/hello"))
```

The UUID above is an example. Generate your own for a new app. The manifest is read as data during packaging and installation. See [Gem identity and release lines](../reference/gem-identity.md) if you plan to maintain multiple release lines.

## Pack, install, and launch

```sh
gem pack payload example-hello.gem
gem inspect example-hello.gem
gem install ./example-hello.gem
```

On a quartz release that supports this format, install the gem as your normal user and open **Hello** from the app grid. Its installed file is `~/Applications/example-hello.gem`. Check that the app still finds its resources when launched away from your build directory. If you publish the release in lode, users can find it as `example/hello`.
