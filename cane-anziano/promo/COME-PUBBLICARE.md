# Promo video: "Commenta INSIEME"

`ancora-insieme-reel.mp4`: vertical 9:16 video, 1080×1920, 28 seconds, for Instagram Reels, TikTok and Facebook Reels.
`copertina-reel.jpg`: the frame to use as the Reel cover (the "INSIEME" call to action).

## Before posting: add music

The video has a silent audio track on purpose. **Add a trending emotional track inside the app** (Instagram or TikTok "Audio"). Trending sounds get much more reach, and music bought or downloaded elsewhere can get your video muted for copyright.
Good moods to search for: *piano emozionale*, *soft piano*, *sad but hopeful*.

## Caption (copy and paste)

> Il muso bianco, i passi più lenti, le notti un po' confuse… 🤍
> Non è sempre «solo vecchiaia»: spesso è dolore che il nostro cane non sa dirci.
>
> Ho scritto «Ancora Insieme», la guida in italiano per prendersi cura del proprio cane anziano: riconoscere il dolore, adattare casa e pappa, la demenza senile, la qualità della vita e, quando sarà il momento, l'ultimo saluto con amore. Con un quaderno stampabile incluso.
>
> 👇 Scrivi **INSIEME** nei commenti e ti mando il link in privato.
>
> #caneanziano #canesenior #musogrigio #canidiinstagram #amorecanino #cani #canefelice #veterinario #adottauncaneanziano #ancorainsieme

## Private message to send to people who comment

> Ciao! 🤍 Grazie per aver scritto. Ecco il link per «Ancora Insieme», la guida + il quaderno stampabile per il tuo cane anziano: [LINK]
> Se hai domande sul tuo cane scrivimi pure. Un abbraccio a lui! 🐾

Reply to the public comment too (for example "Ti ho scritto in privato 💌"). Replies help the algorithm show the video to more people.

## Automate the replies (recommended)

- **Instagram and Facebook:** use **ManyChat** (it has a free plan, and it's an official Meta partner). Create a "Comments" automation for this Reel with the keyword `INSIEME`. It automatically sends the private message above to everyone who comments the word.
- **TikTok:** there's no official automatic private-message reply for comments. Reply by hand, or put the link in your bio and change the ending text to "link in bio". To do that, edit the last scene in `promo.html` and run `node promo/render-video.js` again.

## Posting tips

- Post at evening hours (around 19:00–21:30), when people relax with their dog.
- Pin a comment: "Scrivi INSIEME e ti mando la guida 💌".
- Reply to the first comments fast (within an hour).
- Post the same video on Instagram, Facebook and TikTok, using native upload on each, not shares.
- Make a version with your own old dog's photos or videos too. Real images of your own dog are the most powerful content in this niche.

## Change the video

Edit the text or timings in `promo.html`, then run `node promo/render-video.js` from the `cane-anziano/` folder (about 1–2 minutes). To check the layout first, run `node promo/render-video.js --stills`.
