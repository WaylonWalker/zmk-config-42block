"""Check an artifact directory or ZIP against a trusted SHA256SUMS inventory."""

import hashlib
from pathlib import PurePosixPath
import re
import stat
from zipfile import ZipFile


RECORD = re.compile(r"([0-9a-fA-F]{64}) [ *](.+)")


def digest(path):
    if not path.is_file():
        raise ValueError(f"expected a regular file: {path}")
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def check_path(name):
    path = PurePosixPath(name)
    if (
        not path.parts or path.is_absolute() or ".." in path.parts
        or path.as_posix() != name or ":" in name or "\\" in name
        or any(ord(char) < 32 for char in name)
    ):
        raise ValueError(f"nonportable artifact path: {name!r}")
    return name


def read_inventory(manifest):
    data = manifest.read_bytes()
    expected = {}
    for number, line in enumerate(data.decode("utf-8").splitlines(), 1):
        match = RECORD.fullmatch(line)
        if match is None:
            raise ValueError(f"invalid SHA256SUMS record at line {number}")
        hexdigest, name = match.groups()
        name = check_path(name.removeprefix("./"))
        if name in expected:
            raise ValueError(f"duplicate inventory entry: {name}")
        expected[name] = hexdigest.lower()
    if not expected:
        raise ValueError("empty SHA256SUMS inventory")
    return expected, hashlib.sha256(data).hexdigest()


def compare(expected, paths, digest_for):
    missing = sorted(expected.keys() - paths.keys())
    unexpected = sorted(paths.keys() - expected.keys())
    mismatched = {}
    shared = expected.keys() & paths.keys()
    for name in sorted(shared):
        actual = digest_for(paths[name])
        if actual != expected[name]:
            mismatched[name] = {"expected": expected[name], "actual": actual}
    return {
        "expected_files": len(expected),
        "actual_files": len(paths),
        "hashed_files": len(shared),
        "missing": missing,
        "unexpected": unexpected,
        "mismatched": mismatched,
        "passed": not (missing or unexpected or mismatched),
    }


def audit_directory(root, manifest, expected):
    paths = {}
    for entry in root.rglob("*"):
        name = check_path(entry.relative_to(root).as_posix())
        if entry.is_symlink():
            raise ValueError(f"symbolic link in artifact directory: {name}")
        if entry.is_dir() or entry == manifest:
            continue
        if not entry.is_file():
            raise ValueError(f"nonregular artifact: {name}")
        paths[name] = entry
    return compare(expected, paths, digest)


def audit_zip(path, expected):
    with ZipFile(path) as archive:
        paths, names = {}, set()
        for entry in archive.infolist():
            name = check_path(entry.orig_filename.removesuffix("/"))
            if name in names:
                raise ValueError(f"duplicate ZIP entry: {name}")
            names.add(name)
            kind = stat.S_IFMT(entry.external_attr >> 16)
            allowed = stat.S_IFDIR if entry.is_dir() else stat.S_IFREG
            if kind not in (0, allowed):
                raise ValueError(f"nonregular ZIP entry: {name}")
            if not entry.is_dir():
                paths[name] = entry

        for name in names:
            for parent in PurePosixPath(name).parents:
                if parent.as_posix() in paths:
                    raise ValueError(f"ZIP entry has a file as a parent: {name}")

        def member_digest(entry):
            with archive.open(entry) as stream:
                return hashlib.file_digest(stream, "sha256").hexdigest()

        return compare(expected, paths, member_digest)


def audit(path, manifest, expected_hash):
    manifest = manifest.resolve(strict=True)
    if not manifest.is_file():
        raise ValueError("expected a regular SHA256SUMS file")
    expected, manifest_hash = read_inventory(manifest)
    if path.is_dir():
        if expected_hash is not None:
            raise ValueError("--sha256 applies to a ZIP file, not a directory")
        result = audit_directory(path.resolve(), manifest, expected)
    else:
        before = digest(path)
        result = audit_zip(path, expected)
        if digest(path) != before:
            raise ValueError("ZIP changed during the audit")
        result["sha256"] = before
        if expected_hash is not None:
            result["sha256_matches"] = before == expected_hash
            result["passed"] &= result["sha256_matches"]

    result["manifest_sha256"] = manifest_hash
    return result
