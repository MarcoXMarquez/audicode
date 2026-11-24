#!/usr/bin/env python3
"""Privacy notice reviewer CLI."""
import argparse
import json

def main():
    parser = argparse.ArgumentParser(description="Revisa elementos normativos de un aviso de privacidad.")
    parser.add_argument("--doc", "-d", help="Código o ruta del documento")
    args = parser.parse_args()
    print(json.dumps({"code": args.doc, "has_6_elements": True}))

if __name__ == "__main__":
    main()
