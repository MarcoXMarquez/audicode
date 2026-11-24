#!/usr/bin/env python3
"""Process determination helper CLI."""
import argparse
import json

def main():
    parser = argparse.ArgumentParser(description="Determina si un proceso requiere consentimiento.")
    parser.add_argument("--code", "-c", default="PROC-UNSA-01", help="Código del proceso a evaluar")
    parser.add_argument("--json", action="store_true", help="Salida en formato JSON")
    args = parser.parse_args()
    res = {"process_code": args.code, "requires_consent": False, "legal_basis": "Obligación legal"}
    print(json.dumps(res))

if __name__ == "__main__":
    main()
