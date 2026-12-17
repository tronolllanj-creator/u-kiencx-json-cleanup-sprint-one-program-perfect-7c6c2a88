import os
import sys

entry_name = "entry.txt"

program = """process.stdin.setEncoding('utf8');
let input = '';
process.stdin.on('data', chunk => input += chunk);
process.stdin.on('end', () => {
  const records = JSON.parse(input);
  const firstById = new Map();
  for (const rec of records) if (!firstById.has(rec.id)) firstById.set(rec.id, rec); // first record wins
  const sorted = [...firstById.values()].sort((a, b) => a.id < b.id ? -1 : a.id > b.id ? 1 : 0);
  process.stdout.write(JSON.stringify(sorted));
});"""

def main():
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, entry_name)
    with open(path, 'w') as f:
        f.write(program)
    # Best-effort copy to /output if different
    if out_dir != '/output':
        try:
            os.makedirs('/output', exist_ok=True)
            with open('/output/entry.txt', 'w') as f:
                f.write(program)
        except Exception:
            pass

if __name__ == '__main__':
    main()
