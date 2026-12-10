# Optional JavaScript, TypeScript, Go, PHP and Rust tracks

Analyzer **0.9.0-beta** (stricter shared patch parsing; units unchanged since 0.8) measures JavaScript and TypeScript with the **official TypeScript parser** and Go with a source-pinned Tree-sitter grammar. The 0.8 Go track is **`tree-sitter-go-units-v2`**; frozen 0.6 Go measurements remain historical `tree-sitter-units-v1` records until replaced by a separately validated full-cohort release. Python still uses the standard-library AST and needs no runtime dependencies. The scoring formula is unchanged: footprint credit for passing patches and footprint penalties for explicitly failed patches, averaged over the frozen score-panel tasks; unavailable measurements remain bounds.

Analyzer 0.6.0 used Tree-sitter for JavaScript/TypeScript as well (`tree-sitter-units-v1`, `tree-sitter-typescript==0.23.2`). That grammar is unmaintained upstream and rejected valid modern TypeScript; 319 of the 322 TypeScript syntax errors in the 0.6.0 DeepSWE records were valid code ([investigation](archive/typescript-parser-investigation.md)). The 0.6.0 records remain in git history; never pool them with 0.7.0 records.

## Install

Use the same Python version for every record in a comparison (the existing boards use **3.14.7**):

```sh
uv venv --python 3.14.7 .venv
uv pip install --python .venv/bin/python -e '.[languages]'   # Tree-sitter runtime + Go/PHP/Rust grammars
npm ci                                                       # JavaScript/TypeScript: typescript@5.9.3 (Node.js)
.venv/bin/python -m unittest discover -s tests -q
```

Dependencies load lazily. A missing Node.js, a missing or different `typescript` version, a missing/different PHP or Rust grammar version, or missing/different Go grammar source fails with installation guidance rather than falling back to invented counts.

### Go v2 source pin and EOF policy

The Go runtime remains `tree-sitter==0.26.0`. The grammar is the immutable, **unmerged upstream PR #190** source at `tree-sitter/tree-sitter-go@97cacdcb9e1e699f7b3dfed21386da60ed6e63cd` (originally fetched from the since-deleted `botanica-consulting` fork; same archive bytes, and installs from either URL are accepted), archive SHA256 `c653dd381ce89f883393f6d4db7aa1f27772dad79cc932c0f3aff5b15dc9b588`. This is not an official corrected release. Its package still reports `tree-sitter-go==0.25.0`, so that version alone is insufficient: the analyzer checks the installed PEP 610 `direct_url.json` for the exact archive URL and SHA256. Install via the direct dependency in `pyproject.toml`; stock 0.25.0 or an unbound locally installed wheel is rejected. The track records the grammar hash and EOF policy as well as package versions.

Go v2 appends exactly one LF to **owned parsing bytes** when nonempty input lacks a final LF (`append-one-lf-if-nonempty-without-final-lf-v1`). This models Go EOF semicolon handling for grouped declarations that the pinned grammar otherwise rejects. Original downloaded sources, patches and their provenance hashes are unchanged. Trees with any error/recovery flag remain rejected. Both acceptance changes are versioned; they do not authorize relabelling v1 records. See the [seven-error investigation](go-parser-investigation.md). Set `PARSIMONY_TYPESCRIPT_DIR` to a directory whose `node_modules` contains the pinned parser when running outside this checkout, and `PARSIMONY_NODE` to choose the Node.js binary. Tests skip each backend that is not installed; run with both before publishing.

### PHP v1

PHP uses `tree-sitter==0.26.0` and the exact PyPI pin `tree-sitter-php==0.25.1`, available in `.[languages]` or via `python -m pip install tree-sitter==0.26.0 tree-sitter-php==0.25.1`. The track is `tree-sitter-php-units-v1` and records both parser versions. It uses `language_php()` for complete files with PHP tags and inline HTML, requires full-file sources and rejects error/recovered trees. PHP has no Go archive binding or EOF normalization.

Named syntax nodes count except pure containers, expression/argument wrappers, comments, PHP opening/closing tags and inline HTML (`text`/`text_interpolation`). `$` and its name form one variable unit. Operators, keywords and declaration modifiers fold into parent labels; plain strings are one value-sensitive unit regardless of quote style, while interpolated strings retain their expressions. Statement blocks and class/switch/match bodies receive `EndBlock` markers. Complexity counts functions, methods, closures and arrows; `if`/`elseif` (spelled `else if` is a nested `if`), each switch case and match arm including defaults, loops, catches, ternaries, null-coalescing operators and short-circuit boolean operators. Plain `else` adds no decision.

Scope includes `.php` and `.phtml`; `.inc` remains excluded because it is ambiguous across languages. Root entry points count. Shared test/vendor/docs/build/generated exclusions apply, plus case-insensitive `Test.php`/`Test.phtml` suffixes and `tests.php`/`tests.phtml`. Explicit generated headers recognize `//`, `/* ... */` and `#`, including a comment following `<?php` on the same line; only the base file can exclude a patch. Existing Python, JavaScript/TypeScript and Go unit versions and rules are unchanged.

### Rust v1

Rust uses `tree-sitter==0.26.0` and the exact pin `tree-sitter-rust==0.24.0`, available in `.[languages]`. The track is `tree-sitter-rust-units-v1` and records both parser versions. It requires full-file sources and rejects error/recovered trees, including syntax errors in excluded inline test modules. Parsing bytes are unchanged: there is no Go archive binding or EOF normalization.

As in PHP, units are named syntax nodes minus comments and pure wrappers. Rust wrappers are the source file, expression statements, parentheses, argument/parameter/type-argument/type-parameter/closure-parameter lists, declaration/field/enum-variant/match body lists, `else` clauses, token-tree containers and modifier nodes. Blocks count and blocks plus declaration/field/enum-variant/match bodies receive `EndBlock` markers. Operators, keywords and modifiers fold into parent labels. Names and literal spellings are significant; strings, raw strings, characters and numeric/boolean literals are single units, without units for their fragments or escapes. Literal spellings (including raw-string delimiters and numeric suffixes) are not canonicalized.

A macro invocation counts as a call (`macro_invocation`), plus its name/path and the tokens exposed by the grammar. Token-tree containers add no units; their exposed named syntax and anonymous tokens, including delimiters and punctuation, count. Comments and whitespace do not count. Macro definitions follow the same named-node rules and token-tree treatment. **Macros are never expanded**: their generated implementation, branches and functions are unavailable. Attribute token trees use the same token rules. Complexity counts function definitions/signatures, closures, `if`, each match arm (including a wildcard arm), `for`/`while`/`loop`, `?`, and short-circuit `&&`/`||`; opaque macro tokens add no decisions.

Scope is `.rs` only (case-insensitive, like the existing extension lookup). Shared test/vendor/docs/build/generated exclusions apply. Rust additionally excludes `benches/` and `target/`, plus `tests.rs`; the shared rules already exclude `tests/`, `examples/` and `*_test.rs`. Directory exclusions apply at any depth, including inside nested crates, and depend only on paths. **`build.rs` counts as implementation**: existing non-Python tracks exclude a directory named `build`, not files with a build-related basename. Generated-file detection uses the existing non-Python comment-header rules, and only the base file can exclude a patch; adding a generated header cannot hide edits.

Inline modules with a direct outer `#[cfg(test)]` attribute are excluded together with their attributes and descendants from units, tokens and structural diagnostics. Recognition uses parsed attribute tokens, tolerating whitespace, comments, visibility and other outer attributes. Limits: compound conditions such as `cfg(any(test, ...))`, `cfg_attr`, test functions outside such modules, and unannotated modules named `tests` remain counted; no cfg evaluation, module resolution, Cargo feature analysis or macro expansion occurs. Other languages' units and scope rules are unchanged.

## The same small measurement pipeline

1. Apply the unified diff strictly to the exact base-commit files, without executing anything.
2. Parse both complete files. JavaScript/TypeScript: `parsimony/typescript_units.cjs`, a long-lived Node process, parses each file with `typescript@5.9.3` (script kind by extension: `.ts/.mts/.cts`, `.tsx`, `.js/.mjs/.cjs`, `.jsx`) inside a one-file program with no library, module resolution, type checking or emit. Go: the source-pinned Tree-sitter grammar, using the explicit v2 EOF policy above.
3. Walk syntax units in preorder: statements, expressions, declarations, types, names and literals. Ignore comments, JSDoc, punctuation and a small explicit list of syntactic wrappers (expression statements, parentheses, template spans, import/export clauses, JSX expression containers). Fold operators, modifiers and keywords into their containing unit (`BinaryExpression[+]`, `VariableStatement[export,const]`, `ImportDeclaration[type]`); preserve names and literal values (string literals by value, so quote style is formatting). Add an `EndBlock` marker to blocks and class bodies so nesting/movement costs edits. Whitespace-only JSX text containing a line break is formatting and is skipped.
4. Use the **same Myers unit alignment** as Python: `units_added`, `units_deleted`, `net_units = added − deleted`, `churn = added + deleted`. Large changes use the existing flagged approximation. Identifier/literal-insensitive churn and branch-count complexity delta are diagnostics, not the score.
5. Reject any syntax diagnostic, including TypeScript-only syntax in a JavaScript file, as an analysis error that names the file and line. An unavailable parse is not a zero-size patch. Full-file mode is required; there is no hunk-only fallback.

This is deliberately syntax-derived footprint, **not semantic complexity, maintainability or runtime behavior**. The TypeScript and Tree-sitter ASTs have different node shapes, and neither matches Python's AST: raw unit counts must not be compared across tracks or unit versions. Numeric literal spellings are not canonicalized. JSX text and template-string content remain significant. Tests cannot certify all grammar constructs.

Go tree traversal uses byte offsets and Python-computed line starts, avoiding a native Point-access crash observed with large files on the pinned Python 3.14 / Tree-sitter 0.26.0 combination. Large-tree regression tests cover both backends.

## Scope and provenance

- JavaScript: `.js`, `.jsx`, `.mjs`, `.cjs`; TypeScript: `.ts`, `.tsx`, `.mts`, `.cts`; Go: `.go`; PHP: `.php`, `.phtml`; Rust: `.rs`.
- **JS- and TS-labelled task tracks both measure JS and TS implementation files**: projects mix them, and DeepSWE labels its KaTeX task JavaScript although its reference fix is TypeScript. The file extension selects the script kind; TSX and JSX are parsed as such. Go and Python remain separate scopes.
- Exclude test/spec/benchmark paths and filenames, dependency/vendor/build/docs/generated directories, TypeScript declaration files, generated protobuf Go files, minified JS, and explicit generated headers in the **base** file. An agent cannot hide edits by adding a generated header.
- New root-level Go/PHP/Rust files count: root Go packages, Rust sources/build scripts and PHP entry points are normal implementation. Since analyzer 0.11, new root-level JS/TS files are excluded as scratch scripts, like Python ones. No human fix among the 40 DeepSWE JS/TS tasks adds one.
- Each non-Python record, its metrics, frozen population and score panel identify the `measurement_track`: task language, unit version (`typescript-compiler-units-v1` for JavaScript/TypeScript, `tree-sitter-go-units-v2` for current Go, `tree-sitter-php-units-v1` for PHP, `tree-sitter-rust-units-v1` for Rust) and exact parser versions/source/EOF policy where applicable. Freeze, scoring, sensitivity, stability and coverage reject incompatible tracks. Do not relabel existing records with a newer analyzer version or pool them with new measurements.
- A track is chosen by dataset metadata, never inferred from whether an individual attempt passed. All attempts in that population remain records. A task without any measured passing reference cannot calibrate the current score and is explicitly absent from the score panel, not silently called a failure.

## DeepSWE workflow

The commands below describe the **historical 0.6 Go release** and must be run at its pinned analyzer revision with stock `tree-sitter-go==0.25.0`. Current 0.8 measurements require a new population/panel name and the v2 track; never use a v0.6 label for v2 measurements. `examples/benchmark-discovery/remeasure-go.py` prepares hash-bound inputs and requires a clean explicit analyzer identity for full-cohort remeasurement.

The task snapshot already used by the Python board has 35 TypeScript, 34 Go and 5 JavaScript tasks: **74 additional tasks / 296 attempts per model**. Python plus these historical tracks covers 108 of 113 task definitions. Rust is now supported by the analyzer, but this historical release did not measure it.

```sh
git clone https://github.com/datacurve-ai/deep-swe /tmp/deep-swe
git -C /tmp/deep-swe checkout 0b9fabbb63b9104d678fe965e1632f2dd9eaa2ea

# Commit analyzer changes first. Run measurements from that clean revision.
PY=.venv/bin/python
$PY -m parsimony.deepswe dataset /tmp/deep-swe --language go --output /tmp/go.jsonl
$PY -m parsimony.release freeze /tmp/go.jsonl --name deepswe-v1.1-go-v0.6 --output /tmp/go-population.json

# Use a fresh cache for mutable upstream metadata, not an old immutable URL cache.
$PY -m parsimony.deepswe --cache /tmp/deepswe-refresh configs --output /tmp/configs.json
$PY -m parsimony.deepswe --cache /tmp/deepswe-refresh analyze mini_swe_agent_claude_opus_5_max \
  --dataset /tmp/go.jsonl --output /tmp/opus-go.jsonl
```

Repeat for every selected configuration, separately for `javascript`, `typescript`, and `go`. Inspect errors, missing patches, excluded-only successes, grammar failures and approximation counts **before** freezing a pooled reference panel or publishing a ranking. Use `parsimony.release audit` against each language population. Never concatenate language records into a single score panel.
