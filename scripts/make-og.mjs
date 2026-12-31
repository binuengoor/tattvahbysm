// Draws public/og.jpg, the picture shown when a link to the site is shared. Run: npm run og
import sharp from 'sharp';
const o = 'src/assets/ornament/';
const png = (f, width) => sharp(o + f, { density: 300 }).resize({ width }).png().toBuffer();
const veil = Buffer.from('<svg width="1200" height="630"><defs><radialGradient id="g"><stop offset=".55" stop-color="#fbf4e2"/><stop offset="1" stop-color="#fbf4e2" stop-opacity="0"/></radialGradient></defs><ellipse cx="600" cy="315" rx="560" ry="330" fill="url(#g)"/></svg>');
await sharp('src/assets/site/ivory-art.webp').resize(1200, 630, { fit: 'cover' })
  .composite([{ input: veil }, { input: await png('mark.svg', 170), left: 515, top: 95 }, { input: await png('name.svg', 760), left: 220, top: 325 }])
  .jpeg({ quality: 86 }).toFile('public/og.jpg');
