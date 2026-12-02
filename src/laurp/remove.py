import core
from pathlib import Path

def remove(packages: list[str]):
    logfile = core.makelogfile()
    existing = core.packagesexist(packages)
    missing = [package for package in packages if package not in existing]
    if missing:
        raise InputError(missing)
    core.requestsudo()
    for package in existing:
        cmd = ["pacman", "-Rns", "--noconfirm", package]
        core.logsp(cmd, logfile, 0)