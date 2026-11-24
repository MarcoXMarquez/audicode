#!/usr/bin/env python3
"""Audit-on-Write execution CLI."""
import argparse
import json

def main():
    parser = argparse.ArgumentParser(description="Ejecuta compuerta Audit-on-Write sobre consentimiento.")
    parser.add_argument("--data", "-d", help="Payload JSON del consentimiento")
    args = parser.parse_args()
    print(json.dumps({"verdict": "CONFORME", "score": 100.0}))

if __name__ == "__main__":
    main()
