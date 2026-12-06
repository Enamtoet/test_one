// Crea il video promozionale verticale (1080x1920, 30 fps) da promo.html.
// Uso:  node promo/render-video.js            -> promo/ancora-insieme-reel.mp4 + copertina del reel
//       node promo/render-video.js --stills   -> solo alcuni fotogrammi di controllo
const { chromium } = require('playwright');
const { spawn } = require('child_process');
const fs = require('fs');
const path = require('path');

const DIR = __dirname;
const FPS = 30, DURATION = 28;
const stillsOnly = process.argv.includes('--stills');

(async () => {
  const art = fs.readFileSync(path.join(DIR, '..', 'src', 'cover-art-sunset.svg'), 'utf8');
  const html = fs.readFileSync(path.join(DIR, 'promo.html'), 'utf8').replace('<!--ART-->', art);
  const built = path.join(DIR, '.promo.built.html');
  fs.writeFileSync(built, html);

  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  await page.goto('file://' + built);
  await page.evaluate(() => document.fonts.ready);
  await page.waitForFunction(() => [...document.images].every(i => i.complete));
  const stage = await page.$('#stage');
  const seek = (ms) => page.evaluate((t) => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), ms);

  if (stillsOnly) {
    for (const s of [2.5, 7.8, 12, 16.5, 21.9, 26]) {
      await seek(s * 1000);
      await stage.screenshot({ path: path.join(DIR, `.still-${s}.png`) });
    }
    await browser.close();
    return;
  }

  // Copertina del reel (fotogramma dell'invito all'azione)
  await seek(26000);
  await stage.screenshot({ path: path.join(DIR, 'copertina-reel.jpg'), type: 'jpeg', quality: 92 });

  const out = path.join(DIR, 'ancora-insieme-reel.mp4');
  const ff = spawn('ffmpeg', ['-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', String(FPS), '-i', '-',
    // traccia audio silenziosa: le app accettano meglio i video con audio; aggiungi la musica nell'app
    '-f', 'lavfi', '-i', 'anullsrc=channel_layout=stereo:sample_rate=44100',
    '-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-preset', 'medium', '-crf', '20', '-r', String(FPS),
    '-c:a', 'aac', '-shortest', '-movflags', '+faststart', out], { stdio: ['pipe', 'inherit', 'inherit'] });

  const frames = FPS * DURATION;
  for (let f = 0; f < frames; f++) {
    await seek((f / FPS) * 1000);
    const buf = await stage.screenshot({ type: 'jpeg', quality: 90 });
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (f % 150 === 0) console.log(`fotogramma ${f}/${frames}`);
  }
  ff.stdin.end();
  await new Promise(r => ff.on('close', r));
  await browser.close();
  fs.unlinkSync(built);
  console.log('Video creato:', out);
})();
