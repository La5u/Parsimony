"""Optional coding-unit backends for JavaScript, TypeScript, Go, PHP and Rust.

JavaScript and TypeScript use the official TypeScript parser (pinned npm package,
run by Node through ``typescript_units.cjs``); Go, PHP and Rust use Tree-sitter. These
syntax-derived counts are not semantic complexity and are not comparable across
languages or backends. Dependencies are deliberately loaded lazily.
"""
import atexit
import json
import os
import shutil
import subprocess
import tempfile
from bisect import bisect_right
from dataclasses import dataclass
from importlib import metadata
from pathlib import Path
from threading import Lock

SUPPORTED = ("python", "javascript", "typescript", "go", "php", "rust")
UNIT_VERSION = "tree-sitter-go-units-v2"
PHP_UNIT_VERSION = "tree-sitter-php-units-v1"
RUST_UNIT_VERSION = "tree-sitter-rust-units-v1"
GO_GRAMMAR_URL = "https://codeload.github.com/tree-sitter/tree-sitter-go/tar.gz/97cacdcb9e1e699f7b3dfed21386da60ed6e63cd"
# Same archive bytes; the original fork (botanica-consulting) was deleted, so installs now fetch upstream.
GO_GRAMMAR_URLS = (GO_GRAMMAR_URL, "https://codeload.github.com/botanica-consulting/tree-sitter-go/tar.gz/97cacdcb9e1e699f7b3dfed21386da60ed6e63cd")
GO_GRAMMAR_SHA256 = "c653dd381ce89f883393f6d4db7aa1f27772dad79cc932c0f3aff5b15dc9b588"
GO_EOF_POLICY = "append-one-lf-if-nonempty-without-final-lf-v1"
TYPESCRIPT_UNIT_VERSION = "typescript-compiler-units-v1"
_PINS = {
    "tree-sitter": "0.26.0",
    "tree-sitter-go": "0.25.0",
}
_PHP_PINS = {"tree-sitter": "0.26.0", "tree-sitter-php": "0.25.1"}
_RUST_PINS = {"tree-sitter": "0.26.0", "tree-sitter-rust": "0.24.0"}
TYPESCRIPT_PIN = "5.9.3"
_WORKER = Path(__file__).with_name("typescript_units.cjs")
_EXTENSIONS = {
    ".js": "javascript", ".jsx": "javascript", ".mjs": "javascript", ".cjs": "javascript",
    ".ts": "typescript", ".tsx": "typescript", ".mts": "typescript", ".cts": "typescript",
    ".go": "go", ".py": "python", ".php": "php", ".phtml": "php", ".rs": "rust",
}
# Pure syntax containers and expression wrappers do not represent useful units.
_WRAPPERS = {
    "program", "source_file", "statement_list", "expression_statement", "expression", "parenthesized_expression",
    "arguments", "argument_list", "formal_parameters", "parameter_list", "type_annotation", "type_arguments",
    "named_imports", "import_clause", "export_clause",
    "jsx_expression", "template_substitution", "class_body", "switch_body", "else_clause",
}
_BLOCKS = {"statement_block", "block", "class_body", "switch_body"}
_BRANCHES = {"if_statement", "conditional_expression", "switch_case", "for_statement", "for_in_statement",
             "while_statement", "do_statement", "catch_clause", "ternary_expression", "communication_case",
             "expression_case", "type_case"}
_FUNCTIONS = {"function_declaration", "function_expression", "arrow_function", "method_definition",
              "method_declaration", "function_literal"}
_COMMENTS = {"comment", "hash_bang_line"}
_PHP_SKIP = {"php_tag", "php_end_tag", "text", "text_interpolation"}
_PHP_MODIFIERS = {"visibility_modifier", "static_modifier", "abstract_modifier", "final_modifier",
                  "readonly_modifier", "var_modifier", "reference_modifier"}
_PHP_WRAPPERS = {"argument", "declaration_list", "enum_declaration_list", "switch_block", "match_block",
                 "match_condition_list", "empty_statement"} | _PHP_MODIFIERS
_PHP_BLOCKS = {"compound_statement", "colon_block", "declaration_list", "enum_declaration_list",
               "switch_block", "match_block"}
_PHP_BRANCHES = {"else_if_clause", "case_statement", "default_statement", "match_conditional_expression",
                 "match_default_expression", "foreach_statement"}
_PHP_FUNCTIONS = {"function_definition", "anonymous_function"}
_PHP_OPERATORS = {"$", ".", ".=", "<=>", "and", "or", "xor", "->", "?->", "::"}
# Significant anonymous terminals are folded into their named parent's label,
# so an expression/operator or declaration/modifier remains one syntax unit.
_OPERATORS = {
    "+", "-", "*", "/", "%", "**", "=", "+=", "-=", "*=", "/=", "%=", "&&=", "||=", "??=",
    "&=", "|=", "^=", "<<=", ">>=", ">>>=", ":=", "<-", "&^", "&^=", "==", "===", "!=", "!==",
    "<", ">", "<=", ">=", "&&", "||", "??", "!", "~", "&", "|", "^", "<<", ">>", ">>>", "=>", "...",
    "++", "--", "?", ":", "as", "in", "of", "instanceof", "typeof", "void", "delete", "new", "await",
    "const", "let", "var", "async", "public", "private", "protected", "static", "readonly", "export",
    "default", "implements", "go", "defer", "chan", "fallthrough", "range", "select", "type", "func",
    "package", "import", "var", "return", "break", "continue", "goto", "map", "struct", "interface",
}


def extension_language(path):
    """Return the supported language for a source path, or None."""
    return _EXTENSIONS.get(Path(path).suffix.lower())


def _versions():
    try:
        actual = {name: metadata.version(name) for name in _PINS}
    except metadata.PackageNotFoundError as exc:
        raise ValueError(f"Tree-sitter backend dependency missing; install exact pins: {_install_help()}") from exc
    wrong = [f"{name}=={_PINS[name]} (found {actual[name]})" for name in _PINS if actual[name] != _PINS[name]]
    if wrong:
        raise ValueError(f"Tree-sitter backend requires exact versions: {', '.join(wrong)}; install: {_install_help()}")
    # PR190 retains the stock package version. Bind the installed distribution
    # to the immutable archive, not merely its ambiguous version number (PEP 610).
    try:
        direct = json.loads(metadata.distribution("tree-sitter-go").read_text("direct_url.json") or "null")
        archive = direct["archive_info"]
        hashes = archive.get("hashes", {})
        sha256 = hashes.get("sha256") or archive.get("hash", "").removeprefix("sha256=")
        bound = direct["url"] in GO_GRAMMAR_URLS and sha256 == GO_GRAMMAR_SHA256
    except (metadata.PackageNotFoundError, OSError, ValueError, TypeError, KeyError, AttributeError):
        bound = False
    if not bound:
        raise ValueError(f"Tree-sitter Go requires the pinned Go grammar archive source (URL and SHA256); "
                         f"stock tree-sitter-go==0.25.0 is unsupported; install: {_install_help()}")
    return actual


def _install_help():
    return f'python -m pip install tree-sitter==0.26.0 "tree-sitter-go @ {GO_GRAMMAR_URL}#sha256={GO_GRAMMAR_SHA256}"'


def _php_versions():
    install = "python -m pip install tree-sitter==0.26.0 tree-sitter-php==0.25.1"
    try:
        actual = {name: metadata.version(name) for name in _PHP_PINS}
    except metadata.PackageNotFoundError as exc:
        raise ValueError(f"Tree-sitter PHP backend dependency missing; install exact pins: {install}") from exc
    wrong = [f"{name}=={pin} (found {actual[name]})" for name, pin in _PHP_PINS.items() if actual[name] != pin]
    if wrong:
        raise ValueError(f"Tree-sitter PHP backend requires exact versions: {', '.join(wrong)}; install: {install}")
    return actual


def _rust_versions():
    install = "python -m pip install tree-sitter==0.26.0 tree-sitter-rust==0.24.0"
    try:
        actual = {name: metadata.version(name) for name in _RUST_PINS}
    except metadata.PackageNotFoundError as exc:
        raise ValueError(f"Tree-sitter Rust backend dependency missing; install exact pins: {install}") from exc
    wrong = [f"{name}=={pin} (found {actual[name]})" for name, pin in _RUST_PINS.items() if actual[name] != pin]
    if wrong:
        raise ValueError(f"Tree-sitter Rust backend requires exact versions: {', '.join(wrong)}; install: {install}")
    return actual


_TYPESCRIPT_HELP = ("JavaScript/TypeScript tracks need Node.js and the pinned parser: run `npm ci` in the "
                    f"repository root (typescript=={TYPESCRIPT_PIN}), or set PARSIMONY_TYPESCRIPT_DIR to a "
                    "directory whose node_modules contains it")


class _TypeScriptWorker:
    """One long-lived Node process; requests and responses are line-delimited JSON."""
    def __init__(self):
        node = os.environ.get("PARSIMONY_NODE") or shutil.which("node")
        if not node:
            raise ValueError(f"Node.js not found. {_TYPESCRIPT_HELP}")
        self._lock = Lock()
        self._closed = False
        # stderr goes to a file, not a pipe nobody drains: a chatty worker would otherwise
        # block once the pipe buffer fills and deadlock the next readline().
        self._stderr = tempfile.TemporaryFile(mode="w+", encoding="utf-8")
        try:
            self.process = subprocess.Popen([node, str(_WORKER)], stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                                            stderr=self._stderr, text=True, encoding="utf-8")
        except OSError as exc:
            self._stderr.close()
            raise ValueError(f"Cannot start Node.js: {exc}. {_TYPESCRIPT_HELP}") from exc
        try:
            header = self.process.stdout.readline()
            if not header:
                self.process.wait(timeout=10)
                self._stderr.seek(0)
                error = self._stderr.read().strip().splitlines()
                raise ValueError(f"TypeScript parser unavailable ({error[-1] if error else 'no output'}). {_TYPESCRIPT_HELP}")
            self.version = json.loads(header)["typescript"]
        except Exception:
            self.close()
            raise

    def request(self, path, source):
        # A request and its response must remain paired when callers use threads.
        with self._lock:
            if self._closed:
                raise RuntimeError("TypeScript parser process is closed")
            try:
                self.process.stdin.write(json.dumps({"path": path, "source": source}) + "\n")
                self.process.stdin.flush()
            except (BrokenPipeError, OSError) as exc:
                raise RuntimeError("TypeScript parser process exited unexpectedly") from exc
            line = self.process.stdout.readline()
            if not line:
                raise RuntimeError("TypeScript parser process exited unexpectedly")
            response = json.loads(line)
            if response.get("fatal"):
                raise RuntimeError(f"TypeScript parser failed: {response['error']}")
            return response

    def close(self):
        with self._lock:
            if self._closed:
                return
            self._closed = True
            try:
                try:
                    self.process.stdin.close()
                except OSError:
                    pass  # The worker may already have exited with pending buffered input.
                try:
                    self.process.wait(timeout=10)
                except subprocess.TimeoutExpired:
                    self.process.kill()
                    self.process.wait()
            finally:
                self.process.stdout.close()
                self._stderr.close()


_worker = None
_worker_lock = Lock()


def _typescript():
    global _worker
    with _worker_lock:
        if _worker is None:
            _worker = _TypeScriptWorker()
            atexit.register(_worker.close)
    if _worker.version != TYPESCRIPT_PIN:
        raise ValueError(f"TypeScript parser requires typescript=={TYPESCRIPT_PIN} (found {_worker.version}). "
                         f"{_TYPESCRIPT_HELP}")
    return _worker


def track(language):
    """Describe a track; Python remains owned by the stdlib AST backend."""
    if language not in SUPPORTED:
        raise ValueError(f"unsupported language: {language}")
    if language == "python":
        return None
    if language in ("javascript", "typescript"):
        _typescript()
        return {"language": language, "unit_version": TYPESCRIPT_UNIT_VERSION,
                "versions": {"typescript": TYPESCRIPT_PIN}}
    if language == "php":
        return {"language": language, "unit_version": PHP_UNIT_VERSION, "versions": _php_versions()}
    if language == "rust":
        return {"language": language, "unit_version": RUST_UNIT_VERSION, "versions": _rust_versions()}
    return {"language": language, "unit_version": UNIT_VERSION, "versions": _versions(),
            "grammar_sha256": GO_GRAMMAR_SHA256, "eof_policy": GO_EOF_POLICY}


@dataclass
class Parsed:
    """Tree-sitter tree and owned parsing bytes (Go normalizes EOF)."""
    language: str
    tree: object
    source: bytes
    line_starts: list


@dataclass
class CompilerParsed:
    """Units, tokens and structure computed by the TypeScript parser worker."""
    language: str
    units: list
    plain: list
    tokens: list
    structure: tuple


def _rows(pairs):
    result = []
    for row, label in pairs:
        if result and result[-1][0] == row:
            result[-1][1].append(label)
        else:
            result.append((row, [label]))
    return [tuple(labels) for _, labels in result]


def parse(source, path):
    """Parse source without execution. Invalid or recovered syntax is rejected."""
    language = extension_language(path)
    if language is None or language == "python":
        raise ValueError(f"unsupported source path for the language backends: {path}")
    if language in ("javascript", "typescript"):
        text = source.decode("utf-8") if isinstance(source, bytes) else source
        response = _typescript().request(path, text)
        if not response["ok"]:
            raise ValueError(f"invalid or recovered {language} syntax: {response['error']}")
        return CompilerParsed(language, _rows(response["units"]), _rows(response["plain"]),
                              _rows(response["tokens"]), tuple(response["structure"]))
    if language == "rust":
        _rust_versions()
    else:
        _php_versions() if language == "php" else _versions()
    from tree_sitter import Language, Parser
    if language == "php":
        import tree_sitter_php as grammar
        parser = Parser(Language(grammar.language_php()))
    elif language == "rust":
        import tree_sitter_rust as grammar
        parser = Parser(Language(grammar.language()))
    else:
        import tree_sitter_go as grammar
        parser = Parser(Language(grammar.language()))
    data = source.encode("utf-8") if isinstance(source, str) else bytes(source)
    # Go's implicit EOF semicolon needs a final LF in this grammar. Normalize
    # only these owned parsing bytes; callers retain original source/hash input.
    if language == "go" and data and not data.endswith(b"\n"):
        data += b"\n"
    tree = parser.parse(data)
    if tree.root_node.has_error:
        raise ValueError(f"invalid or recovered {language} syntax")
    # Use byte offsets, not the binding's Point objects: repeated point access
    # on large trees can corrupt memory with the Python 3.14 wheel of 0.26.0.
    return Parsed(language, tree, data, [0] + [i + 1 for i, c in enumerate(data) if c == 10])


def _label(node, keep_values, source):
    kind = node.type
    value_kinds = {"identifier", "type_identifier", "property_identifier", "field_identifier",
                   "shorthand_property_identifier", "number", "int_literal", "float_literal", "string",
                   "interpreted_string_literal", "raw_string_literal", "string_literal", "true", "false", "null", "nil"}
    if kind in _COMMENTS:
        return None
    if keep_values and kind in value_kinds:
        text = source[node.start_byte:node.end_byte].decode('utf-8', 'replace')
        if kind in {"string", "string_literal", "interpreted_string_literal", "raw_string_literal"} and len(text) >= 2:
            text = text[1:-1]
        return f"{kind}:{text}"
    if keep_values and node.child_count == 0:
        return f"{kind}:{source[node.start_byte:node.end_byte].decode('utf-8', 'replace')}"
    return kind


def _php_atom(node):
    return node.type in {"variable_name", "string"} or (node.type == "encapsed_string"
            and all(child.type in {'"', "string_content", "escape_sequence"} for child in node.children))


def _unit_label(node, keep_values, source, language="go"):
    if language == "php" and _php_atom(node):
        kind = "string" if node.type in {"string", "encapsed_string"} else node.type
        text = source[node.start_byte:node.end_byte].decode('utf-8', 'replace')
        if kind == "string":
            text = text[1:-1]
        return f"{kind}:{text}" if keep_values else kind
    label = _label(node, keep_values, source)
    if label is None:
        return None
    punctuation = {'(', ')', '{', '}', '[', ']', ',', ';', '.', '\"', "'", '`'}
    if language == "php":
        punctuation = (punctuation - {'.'}) | {':'}
    terminals = [child.type for child in node.children
                 if not child.is_named and child.type not in punctuation]
    if language == "php":
        terminals = [terminal for child in node.children
                     for terminal in ([part.type for part in child.children if not part.is_named]
                                      if child.type in _PHP_MODIFIERS else [child.type] if not child.is_named else [])
                     if terminal not in punctuation]
    return label + ("[" + ",".join(terminals) + "]" if terminals else "")


# Keep Rust's grammar-specific rules separate from the frozen Go/PHP walkers.
_RUST_COMMENTS = {"line_comment", "block_comment", "shebang"}
_RUST_MODIFIERS = {"visibility_modifier", "function_modifiers", "mutable_specifier"}
_RUST_BLOCKS = {"block", "declaration_list", "field_declaration_list", "ordered_field_declaration_list",
                "enum_variant_list", "match_block"}
_RUST_WRAPPERS = {"source_file", "expression_statement", "parenthesized_expression", "arguments",
                  "parameters", "type_arguments", "type_parameters", "closure_parameters", "else_clause",
                  "token_tree"} | (_RUST_BLOCKS - {"block"}) | _RUST_MODIFIERS
_RUST_ATOMS = {"string_literal", "raw_string_literal", "char_literal", "integer_literal", "float_literal",
               "boolean_literal"}
_RUST_BRANCHES = {"if_expression", "match_arm", "for_expression", "while_expression", "loop_expression",
                  "try_expression"}
_RUST_FUNCTIONS = {"function_item", "function_signature_item", "closure_expression"}
_RUST_PUNCTUATION = {'(', ')', '{', '}', '[', ']', ',', ';', '.'}


def _rust_cfg_test(attribute, source):
    """Recognize only a direct #[cfg(test)], ignoring whitespace and comments."""
    leaves = []
    stack = [attribute]
    while stack:
        node = stack.pop()
        if node.type in _RUST_COMMENTS:
            continue
        if not node.children:
            leaves.append(source[node.start_byte:node.end_byte])
        else:
            stack.extend(reversed(node.children))
    return leaves == [b'#', b'[', b'cfg', b'(', b'test', b')', b']']


def _rust_children(node, source):
    # Outer attributes are siblings of the item they annotate in this grammar.
    # Buffer them so both a test module and its attributes disappear together.
    pending = []
    for child in node.children:
        if child.type in _RUST_COMMENTS:
            continue
        if child.type == "attribute_item":
            pending.append(child)
            continue
        if child.type != "mod_item" or not any(_rust_cfg_test(attr, source) for attr in pending):
            yield from pending
            yield child
        pending = []
    yield from pending


def _rust_walk(parsed, atoms=False, blocks=False):
    """Preorder nodes, macro-token context and optional block-end events."""
    stack = [(parsed.tree.root_node, False, False)]
    while stack:
        node, in_tokens, end = stack.pop()
        if node.type in _RUST_COMMENTS:
            continue
        yield node, in_tokens, end
        if end:
            continue
        if blocks and node.type in _RUST_BLOCKS:
            stack.append((node, in_tokens, True))
        if atoms and node.type in _RUST_ATOMS:
            continue
        in_tokens = in_tokens or node.type == "token_tree"
        stack.extend((child, in_tokens, False) for child in reversed(list(_rust_children(node, parsed.source))))


def _rust_unit_lines(parsed, keep_values):
    pairs = []
    for node, in_tokens, end in _rust_walk(parsed, atoms=True, blocks=True):
        if end:
            pairs.append((bisect_right(parsed.line_starts, node.end_byte), "EndBlock"))
            continue
        if node.type in _RUST_WRAPPERS:
            continue
        if in_tokens and not node.is_named:
            # Macro token trees are opaque syntax. Preserve every exposed token,
            # including delimiters/punctuation, without interpreting or expanding it.
            label = f"token:{node.type}"
        elif not node.is_named:
            continue
        elif node.type in _RUST_ATOMS:
            value = parsed.source[node.start_byte:node.end_byte].decode('utf-8', 'replace')
            label = f"{node.type}:{value}" if keep_values else node.type
        else:
            label = _label(node, keep_values, parsed.source)
            terminals = []
            for child in node.children:
                if child.type in _RUST_MODIFIERS and not child.children:
                    terminals.append(parsed.source[child.start_byte:child.end_byte].decode('utf-8', 'replace'))
                    continue
                children = child.children if child.type in _RUST_MODIFIERS else [child]
                terminals.extend(part.type for part in children
                                 if not part.is_named and part.type not in _RUST_PUNCTUATION)
            if terminals:
                label += "[" + ",".join(terminals) + "]"
        pairs.append((bisect_right(parsed.line_starts, node.start_byte), label))
    return _rows(pairs)


def _rust_token_lines(parsed):
    pairs = []
    for node, in_tokens, _ in _rust_walk(parsed, atoms=True):
        if node.type == "source_file":
            continue
        if node.type in _RUST_ATOMS or (not node.children and
                (node.is_named or in_tokens or node.type not in _RUST_PUNCTUATION)):
            value = parsed.source[node.start_byte:node.end_byte].decode('utf-8', 'replace')
            pairs.append((bisect_right(parsed.line_starts, node.start_byte), f"{node.type}:{value}"))
    return _rows(pairs)


def _rust_structure(parsed):
    count = branches = 0
    for node, in_tokens, _ in _rust_walk(parsed):
        if node.is_named:
            count += 1
            if not in_tokens:
                branches += node.type in _RUST_FUNCTIONS
                branches += node.type in _RUST_BRANCHES
                if node.type == "binary_expression":
                    branches += sum(child.type in {"&&", "||"} for child in node.children)
    return count, branches


def unit_lines(parsed, keep_values=True):
    """Return preorder syntax units grouped by source row, with block-end markers."""
    if isinstance(parsed, CompilerParsed):
        return parsed.units if keep_values else parsed.plain
    if parsed.language == "rust":
        return _rust_unit_lines(parsed, keep_values)
    php = parsed.language == "php"
    wrappers = _WRAPPERS | _PHP_WRAPPERS if php else _WRAPPERS
    blocks = _BLOCKS | _PHP_BLOCKS if php else _BLOCKS
    result = []
    def add(row, label):
        if label is None:
            return
        if result and result[-1][0] == row:
            result[-1][1].append(label)
        else:
            result.append((row, [label]))
    stack = [parsed.tree.root_node]
    while stack:
        node = stack.pop()
        if isinstance(node, tuple):
            add(node[1], "EndBlock")
            continue
        if node.type in _COMMENTS or (php and node.type in _PHP_SKIP):
            continue
        if node.is_named and node.type not in wrappers:
            add(bisect_right(parsed.line_starts, node.start_byte),
                _unit_label(node, keep_values, parsed.source, parsed.language))
        # The marker sits beneath descendants and is visited after the block.
        if node.type in blocks:
            stack.append(("end", bisect_right(parsed.line_starts, node.end_byte)))
        # A literal is one value-sensitive unit, not a unit per escape/fragment.
        if node.type not in {'string', 'string_literal', 'interpreted_string_literal', 'raw_string_literal'} \
                and not (php and _php_atom(node)):
            stack.extend(reversed(node.children))
    return [tuple(labels) for _, labels in result]


def token_lines(parsed):
    """Normalized significant lexical leaves, grouped by source row."""
    if isinstance(parsed, CompilerParsed):
        return parsed.tokens
    if parsed.language == "rust":
        return _rust_token_lines(parsed)
    php = parsed.language == "php"
    result = []
    stack = [parsed.tree.root_node]
    while stack:
        node = stack.pop()
        if node.type in _COMMENTS or (php and node.type in _PHP_SKIP):
            continue
        if node.child_count == 0:
            # Slice our owned bytes: avoid Node.text's native slice path on Python 3.14.
            value = parsed.source[node.start_byte:node.end_byte].decode('utf-8', 'replace')
            if node.is_named or node.type in _OPERATORS or (php and node.type in _PHP_OPERATORS):
                token = f"{node.type}:{value}"
                row = bisect_right(parsed.line_starts, node.start_byte)
                if result and result[-1][0] == row:
                    result[-1][1].append(token)
                else:
                    result.append((row, [token]))
        else:
            stack.extend(reversed(node.children))
    return [tuple(tokens) for _, tokens in result]


def structure(parsed):
    """Return named-node count and a simple branch-count cyclomatic proxy."""
    if isinstance(parsed, CompilerParsed):
        return parsed.structure
    if parsed.language == "rust":
        return _rust_structure(parsed)
    php = parsed.language == "php"
    branches_set = _BRANCHES | _PHP_BRANCHES if php else _BRANCHES
    functions = _FUNCTIONS | _PHP_FUNCTIONS if php else _FUNCTIONS
    boolean = {"&&", "||", "and", "or"} | ({"??", "??="} if php else set())
    count = branches = 0
    stack = [parsed.tree.root_node]
    while stack:
        node = stack.pop()
        if php and node.type in _COMMENTS | _PHP_SKIP:
            continue
        if node.is_named and node.type not in _COMMENTS:
            count += 1
            if node.type in functions:
                branches += 1
            if node.type in branches_set:
                branches += 1
            if node.type == "binary_expression" or (php and node.type == "augmented_assignment_expression"):
                branches += sum(child.type in boolean for child in node.children)
        stack.extend(node.children)
    return count, branches
