#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes the reusable prompt formula a developer pastes to an AI coding
agent to ship a clean, zero-bug TypeScript app in one shot.
Stdlib only. Output goes to MAKEFUN_OUTPUT_DIR when set, else the
directory that holds this script.
"""

import os
import sys

FORMULA = """THE ONE-SHOT TYPESCRIPT PROMPT FORMULA
Paste this to your AI coding agent, fill the [BRACKETS], and ship.

---
You are a senior staff engineer building [APP_NAME]: [ONE-LINE PURPOSE].
Stack: TypeScript [VERSION] in strict mode, [FRAMEWORK], [RUNTIME:
Node 20 / Bun / Deno], package manager [PNPM / NPM].

BUILD THIS: [FEATURE LIST — each feature one line: what it does, who
uses it, and its happy-path result. No feature may be vague.]

HARD CONSTRAINTS — break one and the build fails:
1. Strict TypeScript: strict: true, noUncheckedIndexedAccess: true.
   Never use `any`, `as any`, `// @ts-ignore`, or `// @ts-expect-error`.
   Unknown input is validated with Zod and narrowed, never cast.
2. Every function has explicit parameter and return types; no
   implicit any, no unused imports, variables, or parameters.
3. Every fallible operation has explicit error handling: typed
   Result or try/catch with a user-facing message and a logged cause.
   No silent catch blocks, no swallowed promises, no floating
   promises — every async call is awaited or explicitly handled.
4. No placeholder, TODO, or stub code. Every feature works end to
   end or it does not ship.
5. Tests first for logic: Vitest unit tests for every pure function
   and every edge case you can name; one happy-path integration test
   per feature. Tests must pass before you call anything done.

VERIFY YOUR OWN WORK before calling the app shipped:
- Run `tsc --noEmit`, `eslint .`, and the full test suite. Fix every
  error yourself; never report "mostly working".
- Run the app and exercise each feature once by hand (or scripted),
  and list the exact command and result for each.

PROOF OF SHIPPED — end your reply with exactly this block:
  BUILD: [paste the passing tsc + eslint output]
  TESTS: [X passed, 0 failed — paste the summary]
  FILES: [tree of files you created or changed]
  MANUAL CHECKS: [feature — command — observed result, one line each]
If any line of that proof is missing, the app is not shipped.

ADAPT IT: swap [FRAMEWORK] for React, Next.js, NestJS, or plain Node;
shrink to the SHORT VARIANT (role + constraints 1–3 + proof block)
for a single-file tool; add [DATABASE] and [AUTH] lines when the app
needs them. The constraints and the proof block never change.
"""


def output_path():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return os.path.join(out_dir, "entry.txt")
    here = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(here, "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(FORMULA)
    return 0


if __name__ == "__main__":
    sys.exit(main())
