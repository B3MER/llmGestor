import fs from 'node:fs';
import path from 'node:path';
import { execFileSync } from 'node:child_process';

const args = process.argv.slice(2);
const fileArg = args.find((a) => !a.startsWith('--'));
const modeArg = args.includes('--mode') ? args[args.indexOf('--mode') + 1] : 'check';
const rootArg = args.includes('--root') ? args[args.indexOf('--root') + 1] : null;

if (!fileArg) {
    console.log(JSON.stringify({ status: 'ERROR', message: 'Uso: organizador_de_codigo.mjs <file> [--mode check|fix] [--root <dir>]' }));
    process.exit(1);
}

const t0 = Date.now();
const absFile = path.resolve(fileArg);

if (!fs.existsSync(absFile)) {
    console.log(JSON.stringify({ status: 'ERROR', language: 'typescript', file: fileArg, diagnostics: [{ message: 'Archivo no encontrado' }] }));
    process.exit(1);
}

function findProjectRoot(startDir) {
    let dir = startDir;
    while (dir && dir !== path.dirname(dir)) {
        if (fs.existsSync(path.join(dir, 'package.json'))) return dir;
        dir = path.dirname(dir);
    }
    return startDir;
}

const projectRoot = rootArg ? path.resolve(rootArg) : findProjectRoot(path.dirname(absFile));
const prettierBin = path.join(projectRoot, 'node_modules', '.bin', 'prettier');

let changed = false;
const diagnostics = [];

if (fs.existsSync(prettierBin)) {
    const before = fs.readFileSync(absFile, 'utf8');
    try {
        if (modeArg === 'fix') {
            execFileSync(prettierBin, ['--write', absFile], { cwd: projectRoot, stdio: 'pipe' });
            changed = fs.readFileSync(absFile, 'utf8') !== before;
        } else {
            execFileSync(prettierBin, ['--check', absFile], { cwd: projectRoot, stdio: 'pipe' });
        }
    } catch (err) {
        if (modeArg === 'check') {
            diagnostics.push({ message: 'Formato fuera de estandar prettier' });
        } else {
            diagnostics.push({ message: String(err.message || err) });
        }
    }
}

const duration_ms = Date.now() - t0;
const status = diagnostics.length === 0 ? 'PASS' : modeArg === 'check' ? 'WARN' : 'FAIL';

console.log(
    JSON.stringify({
        status,
        language: 'typescript',
        file: fileArg,
        tool: 'organizador_de_codigo',
        changed,
        diagnostics,
        duration_ms,
    })
);
process.exit(status === 'FAIL' ? 1 : 0);
