// Runs before every build. Copies three things into public/ (all ignored by git):
// the editor program, the drawings its preview uses, and the original mock-up at /mockup/.
import { cpSync, mkdirSync, rmSync } from 'node:fs';

for (const dir of ['cms', 'look']) rmSync(`public/admin/${dir}`, { recursive: true, force: true });
rmSync('public/mockup', { recursive: true, force: true });

cpSync('node_modules/@sveltia/cms/dist', 'public/admin/cms', { recursive: true, filter: (p) => !p.endsWith('.map') });

mkdirSync('public/admin/look', { recursive: true });
for (const f of ['arch', 'arch-mask', 'divider', 'brocade']) cpSync(`src/assets/ornament/${f}.svg`, `public/admin/look/${f}.svg`);
cpSync('node_modules/@fontsource/forum/files/forum-latin-400-normal.woff2', 'public/admin/look/forum.woff2');
cpSync('node_modules/@fontsource/alegreya-sans/files/alegreya-sans-latin-400-normal.woff2', 'public/admin/look/alegreya-sans.woff2');

cpSync('mockup/index.html', 'public/mockup/index.html');
cpSync('mockup/img', 'public/mockup/img', { recursive: true });
