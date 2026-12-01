
#!/usr/bin/env python3

import argparse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TARGET = ROOT / "apps/web/src/benchmark"


def generate(modules: int, functions: int) -> None:
    TARGET.mkdir(parents=True, exist_ok=True)

    total_lines = 0
    total_bytes = 0

    for i in range(modules):
        directory = TARGET / f"domain-{i // 100:03d}"
        directory.mkdir(parents=True, exist_ok=True)

        blocks = []

        for j in range(functions):
            blocks.append(
                f"""export function operation_{i}_{j}(
  value: number,
): number {{
  const normalized = Math.max(0, value);
  const weighted = normalized * {j + 1};
  const result = weighted / {i + 1};
  return result;
}}
"""
            )

        content = "\n".join(blocks)
        path = directory / f"module-{i:05d}.ts"

        path.write_text(content, encoding="utf-8")

        total_lines += len(content.splitlines())
        total_bytes += len(content.encode("utf-8"))

        if (i + 1) % 250 == 0:
            print(f"Generated {i + 1:,}/{modules:,} modules")

    print("\n=== Generation complete ===")
    print(f"Target:    {TARGET}")
    print(f"Modules:   {modules:,}")
    print(f"Functions: {modules * functions:,}")
    print(f"Lines:     {total_lines:,}")
    print(f"Size:      {total_bytes / 1024**2:.2f} MiB")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Generate a synthetic TypeScript workload."
    )
    parser.add_argument("modules", type=int, nargs="?", default=2000)
    parser.add_argument("--functions", type=int, default=25)

    args = parser.parse_args()

    if args.modules < 1 or args.functions < 1:
        parser.error("Module and function counts must be positive.")

    generate(args.modules, args.functions)