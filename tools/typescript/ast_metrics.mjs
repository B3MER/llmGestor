import fs from 'node:fs';
import path from 'node:path';

const fileArg = process.argv[2];
if (!fileArg) {
    console.log(JSON.stringify({ status: 'ERROR', message: 'Uso: ast_metrics.mjs <file>' }));
    process.exit(1);
}

const absFile = path.resolve(fileArg);
const source = fs.readFileSync(absFile, 'utf8');
const lines = source.split(/\r?\n/);

let effectiveLoc = 0;
let imports = 0;
let branches = 0;
let functions = 0;

for (const raw of lines) {
    const line = raw.trim();
    if (!line || line.startsWith('//') || line.startsWith('/*') || line.startsWith('*')) continue;
    effectiveLoc++;
    if (line.startsWith('import ')) imports++;
    const branchMatches = line.match(/\b(if|else if|for|while|switch|case|catch)\b|\?\s*[^:]+:/g);
    if (branchMatches) branches += branchMatches.length;
    const fnMatches = line.match(/\b(function|=>)\b/g);
    if (fnMatches) functions += fnMatches.length;
}

console.log(
    JSON.stringify({
        file: fileArg,
        language: 'typescript',
        loc_total: lines.length,
        loc_effective: effectiveLoc,
        branches,
        complexity_approx: branches + 1,
        functions,
        imports,
    })
);
