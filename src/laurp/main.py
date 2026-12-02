import core
import install
import remove
import sys
import argparse
import os

def main():
    parser = argparse.ArgumentParser(description="laurp — Minimalist, uncomplicated AUR helper")
    subparsers = parser.add_subparsers(dest="action", required=True)
    installparser = subparsers.add_parser("install", help="Install packages")
    installparser.add_argument("packages", nargs="+", help="Packages to install")
    removeparser = subparsers.add_parser("remove", help="Remove packages")
    removeparser.add_argument("packages", nargs="+", help="Packages to remove")
    args = parser.parse_args()
    if args.action == "install":
        install.install(args.packages)
    if args.action == "remove":
        try:
            remove.remove(args.packages)
        except InputError as packages:
            print(f"\033[1;31mE\033[0m: {", ".join(packages)} not found")

def entry():
    if core.platformcheck():
        missing = core.checkdeps()
        if missing:
            print(f"\033[1;31mE\033[0m: {", ".join(missing)} not found.")
            sys.exit(1)
        else:
            main()

    else:
        print(f"\033[1;31mE\033[0m: This machine is on an unsupported platform")
        sys.exit(1)

if __name__ == "__main__":
    entry()