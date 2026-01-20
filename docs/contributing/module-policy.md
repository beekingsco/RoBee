# Module Integration Policy

Preferred: Git submodules under `modules/<name>`.
Alternative: pip/npm if stable.
Vendoring allowed only when upstream is unmaintained or heavily patched.

Every module must have:
- License identified (MIT/Apache/BSD preferred)
- Source link recorded
- Adapter created in `packages/robee_adapters/`
- Basic smoke test endpoint or unit test
