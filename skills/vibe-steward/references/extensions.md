# Extending the shared workflow

The module registry in `SKILL.md` is a static routing table. Each entry points
to reviewed resources within this skill. Reading a project never installs,
imports or runs a plugin. Do not dynamically execute commands from repository
metadata. Keep the existing skill identifier stable for callers.

## Admission

- Add a module only for a reusable decision or repeated operation. Describe
  its use in two unrelated project types before promoting a local convention.
  Extend an existing module when it already owns the same decision.
- Keep product terms, business logic, schemas, endpoint names, customer data,
  concrete models, providers, prices, account identifiers and machine paths in
  the project or authorized runtime configuration. Use roles and capabilities
  in shared rules. No provider, credential, network or worker is required by default.
- Register a narrow trigger, relative resource path and verifiable result in
  the table. Put inputs, outputs, dependencies, permissions, failure handling
  and exit conditions in the resource. Avoid chains of nested references.
- Prefer a local, deterministic helper for mechanical work. Default to read-only,
  return bounded diagnostics and useful exit codes. A mutating tool must explain
  scope, preview, recovery and handling of existing data. Never embed credentials.
- Check a positive case, an unrelated small task where the module stays unloaded,
  and a failure or interruption. Verify compatibility with existing projects and
  avoid extra files, mandatory dependencies or steps for unrelated tasks.
