# Gem identity and release lines

The [packaging guide](../developers/bundle-a-gem.md) shows how to declare
an app's identity in its manifest. This format is approved and still
awaits preview CLI support.

## App identity

People select apps by `publisher/app`, such as `gnu/gcc`. A UUID in
the manifest identifies the app permanently, including when a user
installs the same app from a local file. The publisher assigns the UUID
once and preserves it across releases and renames. Publisher signatures
establish who may issue updates. A verified transfer of update authority
can preserve the UUID when an app changes publishers.

Two publishers offering their own Calculator have distinct UUIDs,
registrations, app data, and update histories. If a short name matches
both, the install interface asks the user to choose. Desktop integration
can retain an upstream desktop ID as separate metadata.

## Side-by-side versions

A publisher can offer named release lines under one app UUID. The
registry identifies an installation by UUID and release line. Each
installation records its exact version separately.

| Display name | File in `~/Applications` | Planned install command |
|---|---|---|
| GCC 12 | `gnu-gcc-12.gem` | `gem install gnu/gcc@12` |
| GCC 14 | `gnu-gcc-14.gem` | `gem install gnu/gcc@14` |

The publisher's default line is used for a new install when the user
omits the line. Existing installs stay on their selected line until
the user explicitly switches. An update or rollback changes the exact
version within that line and keeps the installed filename. CLI tools can
expose names such as `gcc-12` and `gcc-14`, with `gcc` resolving to
the version the user selects.

For an app without named lines, use a filename such as
`gnome-calculator.gem`. Files shows the app's display name and icon.
When display names collide, show the publisher alongside the name.
