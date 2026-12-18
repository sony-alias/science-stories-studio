"""Shared helper for scripts/audio_qa.py and scripts/check_narration.py: find narration text in an episode's source.

A narration call is line(...), say(...) or vo(...) whose first argument is a string the source fixes: a literal,
a name assigned a fixed string earlier in the same function (first = "..."), or such pieces joined with +
(self.say(first + " Then the rest.")). Text built any other way can't be checked statically and is reported.
"""
import ast

NARRATION = ("line", "say", "vo")


def call_name(call):
    f = call.func
    return getattr(f, "attr", None) or getattr(f, "id", None)


def string_env(fn):
    """{name: str} for simple `name = <fixed string>` assignments inside a function (in source order)."""
    env = {}
    assigns = sorted((n for n in ast.walk(fn) if isinstance(n, ast.Assign) and len(n.targets) == 1
                      and isinstance(n.targets[0], ast.Name)), key=lambda n: n.lineno)
    for a in assigns:
        v = fixed_string(a.value, env)
        if v is not None:
            env[a.targets[0].id] = v
    return env


def fixed_string(node, env):
    """The string an expression always evaluates to, or None."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return node.value
    if isinstance(node, ast.Name):
        return env.get(node.id)
    if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Add):
        a, b = fixed_string(node.left, env), fixed_string(node.right, env)
        return None if a is None or b is None else a + b
    return None


def _scope(tree, scene):
    if not scene:
        return tree
    return next((c for c in ast.walk(tree) if isinstance(c, ast.ClassDef) and c.name == scene), None)


def functions(tree):
    return [f for f in ast.walk(tree) if isinstance(f, (ast.FunctionDef, ast.AsyncFunctionDef))]


def narration(path, scene=None, names=NARRATION):
    """([(lineno, text, call_node, fn_node)], [(lineno, why)]) for narration calls in source order.
    The second list holds calls whose text isn't fixed in the source."""
    tree = _scope(ast.parse(open(path, encoding="utf-8").read()), scene)
    if tree is None:
        raise SystemExit(f"no class {scene} in {path}")
    found, unresolved, seen = [], [], set()
    for fn in functions(tree):
        env = string_env(fn)
        for n in ast.walk(fn):
            if isinstance(n, ast.Call) and call_name(n) in names and n.args and id(n) not in seen:
                inner = [f for f in functions(fn) if f is not fn and f.lineno <= n.lineno <= f.end_lineno]
                if inner:          # belongs to a nested helper: handled when that function is visited
                    continue
                seen.add(id(n))
                t = fixed_string(n.args[0], env)
                if t is not None:
                    found.append((n.lineno, t, n, fn))
                elif not (isinstance(n.args[0], ast.Name) and fn.args and
                          n.args[0].id in [a.arg for a in fn.args.args]):
                    unresolved.append((n.lineno, ast.unparse(n.args[0])[:60]))
    found.sort(key=lambda x: (x[0], x[2].col_offset))
    return found, sorted(unresolved)


def texts(path, scene=None, names=NARRATION):
    """[(lineno, text)] unique by text, in source order (what check_narration expects in the soundtrack)."""
    found, _ = narration(path, scene, names)
    seen, out = set(), []
    for ln, t, _, _ in found:
        if t not in seen:
            seen.add(t)
            out.append((ln, t))
    return out
