#!/usr/bin/env python3
"""Copies the shared settings module (android/familia, canonical in Inicio) into every app of the family.

Usage: python3 tools/sync_familia.py [--check] [repo …]
  Run from laucher-mcp. Each sibling repo listed in APPS gets android/familia replaced by this copy, and its Gradle
  files are taught about the module once (include, library plugin, dependency, tests). --check only reports the repos
  whose copy differs; naming repos syncs only those. Never edit familia inside another app: change it here and sync.
"""
import filecmp
import os
import shutil
import sys

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SOURCE = os.path.join(HERE, "android", "familia")
# Repo folder next to laucher-mcp → its Android folder.
APPS = ["calculadora.mcp", "notas.mcp", "filem.mcp", "galer-a-mcp", "br-jula-mcp...", "nivel-burbuja-mcp", "reloj-mcp",
        "calendario-mcp", "laucher-mcp", "qr-mcp", "clima-mcp", "analizador-de-redes-mcp", "contactos-mcp", "c-mara-mcp",
        "tel-fono.mcp", "sms", "grabadora-mcp"]
IGNORE = shutil.ignore_patterns("build", ".gradle", "*.iml")


def differs(a, b):
    cmp = filecmp.dircmp(a, b, ignore=["build", ".gradle"])
    if cmp.left_only or cmp.right_only or cmp.diff_files or cmp.funny_files:
        return True
    return any(differs(os.path.join(a, d), os.path.join(b, d)) for d in cmp.common_dirs)


def patch(path, needle, text, after=None):
    """Adds [text] to [path] unless [needle] is already there (after the line containing [after], else at the end)."""
    content = open(path, encoding="utf-8").read()
    if needle in content:
        return
    if after and after in content:
        i = content.index(after)
        i = content.index("\n", i) + 1
        content = content[:i] + text + content[i:]
    else:
        content = content.rstrip("\n") + "\n" + text
    open(path, "w", encoding="utf-8").write(content)


def wire(android):
    patch(os.path.join(android, "settings.gradle.kts"), '":familia"', 'include(":familia")\n')
    app = os.path.join(android, "app", "build.gradle.kts")
    patch(app, 'project(":familia")',
          '    // Ajustes compartidos de la familia (de Stone): ver familia/ y FAMILIA.md de Inicio.\n'
          '    implementation(project(":familia"))\n', after="dependencies {")
    patch(app, ':familia:testDebugUnitTest',
          '\n// The shared module\'s tests run with the app\'s (":app:testDebugUnitTest").\n'
          'tasks.matching { it.name == "testDebugUnitTest" }.configureEach { dependsOn(":familia:testDebugUnitTest") }\n')


def main():
    check = "--check" in sys.argv
    parent = os.path.dirname(HERE)
    stale = []
    chosen = [a for a in sys.argv[1:] if not a.startswith("--")]
    for repo in chosen or APPS:
        android = os.path.join(parent, repo, "android")
        if not os.path.isdir(android):
            print(f"· {repo}: no está aquí, se salta")
            continue
        target = os.path.join(android, "familia")
        if os.path.abspath(target) == os.path.abspath(SOURCE):
            wire(android)
            continue
        if check:
            if not os.path.isdir(target) or differs(SOURCE, target):
                stale.append(repo)
            continue
        if os.path.isdir(target):
            shutil.rmtree(target)
        shutil.copytree(SOURCE, target, ignore=IGNORE)
        wire(android)
        print(f"✓ {repo}")
    if check:
        print("Al día" if not stale else "Desactualizadas: " + ", ".join(stale))
        sys.exit(1 if stale else 0)


if __name__ == "__main__":
    main()
