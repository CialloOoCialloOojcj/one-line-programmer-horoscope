// One-Line Programmer Horoscope — entrypoint.
// Reads a horoscope line from a text file and prints it.
// Usage:
//   node main.ts                print the line in horoscope.txt
//   node main.ts other.txt      print the line in another file
//   node main.ts --line 2       print line 2 of the file
import { readFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";

const dir = dirname(fileURLToPath(import.meta.url));
const args = process.argv.slice(2);

let file = "horoscope.txt";
let lineNo = 1;
for (let i = 0; i < args.length; i++) {
  if (args[i] === "--line" && i + 1 < args.length) {
    lineNo = Math.max(1, parseInt(args[++i], 10) || 1);
  } else if (!args[i].startsWith("--")) {
    file = args[i];
  }
}

const lines = readFileSync(resolve(dir, file), "utf8")
  .split("\n")
  .map((l) => l.trim())
  .filter((l) => l.length > 0);
const text = lines[Math.min(lineNo, lines.length) - 1] ?? "";

console.log(text);
