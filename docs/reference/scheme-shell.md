# quartz Scheme shell

The quartz shell uses Scheme for interactive work and scripts. Its native
commands use Scheme names and syntax. An interactive command-line interface
also accepts familiar spellings such as `ls -l`. Both spellings invoke the
same operation. Bash scripts belong to the separate Bash subsystem.

This page specifies the initial command set. The commands marked **working**
are available in the current development shell source. The remaining
commands specify the interface to implement.

## Grammar

The interpreter is TinyScheme. The following grammar specifies how quartz
commands fit into a Scheme program. TinyScheme reads the ordinary Scheme
expressions used as arguments, including literals, variables, function calls,
and quoted data.

```ebnf
program          = { scheme-form } ;
native-call      = "(" command { expression } ")" ;
service-call     = "(" domain operation { expression } ")" ;
operation        = "'" operation-name | symbol-expression ;
interactive-line = scheme-form | command-line ;
command-line     = command-word { space argument-word } ;
```

Native forms use parentheses and can span lines. Strings use double quotes.
Quote a literal symbol with an apostrophe, as in `'status`. Use `; ` to
start a Scheme comment. Positional arguments are evaluated from ordinary
Scheme expressions and checked by the receiving command. In the signatures
below, square brackets mark optional arguments and an ellipsis marks
repetition. They are notation for this reference.

```scheme
(define folder "/home/quartz/Applications")
(list-directory "-l" folder)
(gem 'inspect "./example-hello.gem")
```

The last line illustrates a planned typed gem operation. Use lower-case
names with hyphens for Scheme bindings and operation symbols. Use strings
for filenames, catalog selectors, runtime versions, and other external
identifiers. Every declared service operation has a fixed argument order.

### Interactive command lines

Type `ls -l` at the prompt to invoke `(list-directory "-l")`. Type
`cd "Project files"` to change the shell's working directory.
The current alias table also maps bare `bash` to the Bash subsystem.
Other command names use the external execution path. Command-line input
accepts quoting and globbing. Use native Scheme forms for control flow and
explicitly call `bash` for Bash scripts. The quartz Scheme reader parses
saved Scheme scripts and `quartz -c` input.

The Bash subsystem uses Bash's grammar. Scheme can ask it to check or run
a Bash script. Translating Bash control flow and expansion into Scheme
operations remains future work.

## Local commands

| Native form | Purpose | Status |
|---|---|---|
| `(list-directory arg ...)` | List directory contents using the installed `ls` provider. | Working |
| `(cd path)` | Change the shell's working directory. | Working |
| `(working-directory)` | Return the current directory as a string. | Planned |
| `(run program arg ...)` | Run an executable with literal arguments and return its exit status. | Working |
| `(pipeline (list program arg ...) ...)` | Connect command output to the next command and return all stage statuses in order. | Planned |
| `(environment-variable name)` | Return a variable's value or `#f` when unset. | Planned |
| `(set-environment-variable name value)` | Set a variable for commands started by this shell. | Planned |
| `(unset-environment-variable name)` | Remove a variable from the shell environment. | Planned |
| `(bash arg ...)` | Start the selected Bash runtime or run a script. | Working |
| `(bash-check path)` | Check Bash syntax without executing the script. | Working |
| `(quit [status])` | Exit the Scheme interpreter. | Working |

Use Scheme's `define`, `lambda`, `let`, `begin`, `if`, `cond`, and
`do` for functions, sequencing, and control flow. Use `display`,
`write`, and `newline` for output. The shell calls individual agate
utilities through `run`; each utility keeps its own argument reference.
For example, `(run "tree" folder)` calls the tree utility.

## System commands

Each row lists the accepted operation names and arguments for one planned
domain. For example, the first gem entry below means
`(gem 'list)`. Pass an explicit release line in a catalog selector
such as `"gnu/gcc@14"`.

| Domain | Operations and arguments |
|---|---|
| `gem` | `list`, `search query`, `info selector`, `inspect path`, `pack directory output`, `install source`, `register path`, `launch selector [entry [argv]]`, `remove selector`, `update [selector]`, `attach selector remote`, `detach selector`, `export selector path` |
| `gem-remote` | `list`, `info name`, `add name url trust-key`, `remove name`, `refresh [name]`, `enabled-flags name`, `set-flags name flags` |
| `system` | `status`, `configuration`, `validate path`, `plan path`, `update-plan`, `apply plan-id`, `history`, `reboot`, `power-off` |
| `system-package` | `list`, `search query`, `info name`, `install-plan name [version]`, `remove-plan name`, `upgrade-plan [name]` |
| `system-remote` | `list`, `info name`, `add name url trust-key`, `remove name`, `refresh [name]` |
| `subsystem` | `list`, `info name [version]`, `install-plan name version`, `remove-plan name version`, `select-plan name version`, `run name [argv]`, `run-version name version [argv]` |
| `recovery` | `history`, `base-plan deployment`, `gem-plan selector version`, `subsystem-plan name version`, `transaction-plan transaction-id`, `restore plan-id` |
| `permissions` | `list subject`, `inspect subject capability`, `request subject capability`, `revoke grant-id` |
| `service` | `list`, `status name`, `start name`, `stop name`, `restart name` |
| `logs` | `boots`, `read boot [service]`, `follow [service]` |
| `session` | `status`, `log-out` |
| `account` | `list`, `info name`, `create-plan name`, `remove-plan name`, `change-password [name]` |
| `device` | `list`, `info device-id` |
| `storage` | `list`, `inspect device-id`, `format-plan device-id filesystem`, `mount device-id path`, `unmount path` |
| `setup` | `validate configuration`, `install-plan configuration`, `install plan-id`, `first-run` |

The preview gem bridge currently accepts string arguments, such as
`(gem "inspect" path)`. It also exposes `(install source)` and
`(remove selector)`. These are preview entry points. The table specifies
the typed interface, which uses operation symbols.

## Results, authorization, and state

Process commands return integer exit statuses. Scheme scripts that need
to forward a process status can use `(quit (run program arg ...))`.
Planned service calls return a tagged Scheme result, either `(ok value)`
or `(error code message)`. List and record schemas belong in each
domain's reference. Error codes are symbols for program logic. Messages
are meant for people.

System calls use the same providers and authorization checks as the
desktop. A plan describes the affected devices, deployments, or installed
components before it can be applied. Destructive operations require
explicit confirmation. A saved system configuration describes intended
state, and a gem manifest describes an app. Both are parsed as data
through their own schemas.
