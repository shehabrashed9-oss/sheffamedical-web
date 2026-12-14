// Builds the upload copy of the site in <root>/dist: minified HTML/CSS/JS, light obfuscation of
// our own scripts, and a copyright header on every HTML/CSS/JS file.
// The sources (assets/*, _src/*) are never changed: this only writes into dist/.
// Run through ../release.py (it rebuilds the pages first). Usage: node dist.mjs <repo root>
import { execFileSync } from 'node:child_process';
import fs from 'node:fs';
import path from 'node:path';
import { minify as minifyHtml } from 'html-minifier-terser';
import { transformSync } from 'esbuild';
import JavaScriptObfuscator from 'javascript-obfuscator';

const ROOT = path.resolve(process.argv[2] || '../..');
const OUT = path.join(ROOT, 'dist');
const NOTICE = '© 2026 مجمع الشفاء الكامل الطبي العام - sheffamedical.com - جميع الحقوق محفوظة';

// files that never go to the host
const SKIP = [/^_src\//, /^_tools\//, /^dist\//, /^\.claude\//, /^\.omc\//, /^audit\//, /^_privacy-preview\//,
  /\.md$/i, /^\.gitignore$/, /^skills-lock\.json$/, /\.bat$/i];

// our own scripts: obfuscated. Left out on purpose: consent.js (consent banner + Consent Mode) — it is
// only given the header comment. GTM, GA4 and the Meta/TikTok/Snap pixels are not files here at all:
// they load from inside GTM, and the GTM loader is inline in each page (inline scripts are not touched).
const OBFUSCATE = new Set(['assets/intro.js', 'assets/book.js', 'assets/site.js', 'assets/v2k.js', 'assets/v2.js',
  'assets/chat.js', 'assets/motion.js', 'assets/tools.js', 'assets/tools-en.js']);
const UNTOUCHED_JS = new Set(['assets/consent.js']);

// light settings: no self-defending, no debug protection, no control-flow flattening, no dead code
const OBF = {
  compact: true, simplify: true, target: 'browser',
  renameGlobals: false,            // keep top-level names the pages and other scripts call
  identifierNamesGenerator: 'mangled',
  stringArray: true, stringArrayThreshold: 0.5, stringArrayEncoding: [], stringArrayRotate: true, stringArrayShuffle: true,
  stringArrayWrappersCount: 1, stringArrayIndexShift: true,
  controlFlowFlattening: false, deadCodeInjection: false, selfDefending: false, debugProtection: false,
  disableConsoleOutput: false, transformObjectKeys: false, numbersToExpressions: false, splitStrings: false,
  unicodeEscapeSequence: false, sourceMap: false,
};

const HTML_OPTS = {
  collapseWhitespace: true, conservativeCollapse: true,   // keeps one space between inline words/elements
  removeComments: true, minifyCSS: (t, type) => type === 'media' ? t : cssMin(t, type === 'inline' ? 'inline style' : 'style block'),
  minifyJS: false,                                        // inline GTM / Consent Mode / JSON-LD stay byte-identical
  decodeEntities: false, keepClosingSlash: true, caseSensitive: true,
  removeRedundantAttributes: false, removeAttributeQuotes: false, removeOptionalTags: false, removeEmptyAttributes: false,
};
// CSS: esbuild (clean-css was dropped: it misreads selectors such as `.fo-g>:first-child` and silently
// deletes the rules after them). Any parser warning stops the build instead of shipping broken CSS.
function cssMin(text, where) {
  if (where === 'inline style') {          // style="..." attribute: wrap so esbuild sees a rule
    const r = transformSync(`a{${text}}`, { loader: 'css', minify: true, logLevel: 'silent' });
    if (r.warnings.length) throw new Error(where + ': ' + r.warnings[0].text);
    return r.code.trim().replace(/^a\{/, '').replace(/\}$/, '');
  }
  const r = transformSync(text, { loader: 'css', minify: true, logLevel: 'silent' });
  if (r.warnings.length) throw new Error(where + ': ' + r.warnings.map(w => w.text + ' @' + (w.location && w.location.line)).join('; '));
  return r.code.trim();
}

const files = execFileSync('git', ['ls-files', '--cached', '--others', '--exclude-standard'], { cwd: ROOT, encoding: 'utf8' })
  .split('\n').filter(Boolean).filter(f => !SKIP.some(r => r.test(f))).filter(f => fs.existsSync(path.join(ROOT, f)));

fs.rmSync(OUT, { recursive: true, force: true });
const stat = { html: 0, css: 0, js: 0, obf: 0, copy: 0, before: 0, after: 0 };

for (const f of files) {
  const src = path.join(ROOT, f), dst = path.join(OUT, f);
  fs.mkdirSync(path.dirname(dst), { recursive: true });
  const ext = path.extname(f).toLowerCase();
  if (!['.html', '.css', '.js'].includes(ext)) { fs.copyFileSync(src, dst); stat.copy++; continue; }
  const text = fs.readFileSync(src, 'utf8');
  let out;
  if (ext === '.html') {
    out = await minifyHtml(text, HTML_OPTS);
    const c = `<!-- ${NOTICE} -->`;
    out = /^<!doctype html>/i.test(out) ? out.replace(/^<!doctype html>/i, m => m + c) : c + out;
    stat.html++;
  } else if (ext === '.css') {
    out = `/*! ${NOTICE} */\n` + cssMin(text, f);
    stat.css++;
  } else {
    if (UNTOUCHED_JS.has(f)) out = text;
    else if (OBFUSCATE.has(f)) { // a prefix per file: the helpers the obfuscator adds at top level must not clash between scripts
      out = JavaScriptObfuscator.obfuscate(text, { ...OBF, identifiersPrefix: 'sf' + path.basename(f, '.js').replace(/\W/g, '') + '_' }).getObfuscatedCode(); stat.obf++; }
    else throw new Error('new script ' + f + ': add it to OBFUSCATE or UNTOUCHED_JS in dist.mjs');
    if (/\beval\(|Function\(|constructor\(\s*["']return this/.test(out) && !/\beval\(|Function\(/.test(text))
      throw new Error(f + ': obfuscator output needs eval, which the site CSP blocks');
    out = `/*! ${NOTICE} */\n` + out;
    stat.js++;
  }
  stat.before += Buffer.byteLength(text); stat.after += Buffer.byteLength(out);
  fs.writeFileSync(dst, out);
}
console.log(`dist: ${stat.html} html, ${stat.css} css, ${stat.js} js (${stat.obf} obfuscated), ${stat.copy} copied as-is;`,
  `text ${Math.round(stat.before / 1024)} KB -> ${Math.round(stat.after / 1024)} KB`);
