# quartz developer documentation

Write documentation in Markdown. Tutorials live under `docs/developers`.
The libquartz reference comes from its public C header, including comments.
To update it, change `libquartz-revision` to a published commit, then run
the generator from this repository:

```sh
python generate-reference.py ../libquartz
python generate-reference.py ../libquartz --check
```

Commit the generated Markdown with the revision change. The documentation
build can then run from this repository alone. Keep fuller API explanations
and examples in Markdown pages linked from the reference.

## Build and publish

Create a Python virtual environment, then run:

```sh
python -m pip install -r requirements.txt
python -m mkdocs build --strict
```

Deploy the contents of `site/` to the root of `https://docs.quartz-os.org/`.
Check the homepage, packaging guide, libquartz reference, and search after
deployment. The same output can be bundled with quartz and served by a
local HTTP server for offline browsing and search. For a release, build
from the docs revision that matches the shipped runtime and SDK.

These docs are available under the [MIT License](LICENSE). Source
declarations and comments retain their upstream notices.
