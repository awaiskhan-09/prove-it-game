# PROVE IT! — poidh bounty 1584 entry kit

A mobile-first browser game where your phone camera is the controller.
Poidh is built on one idea, pics or it didn't happen, so this game makes
you prove things with your real camera. Five challenges per game, ten
seconds each, three lives. Point the camera at something red, blue, green
or yellow, something bright, something dark, something moving, or the sky,
and the game checks the live frame and stamps PASS or FAIL on the spot.
Best score saved on your device. Built as one self-contained `index.html`
with no external assets, fonts, images or audio, open source under the MIT
license.

Bounty: https://poidh.xyz/base/bounty/1584
Deadline: Sunday Dec 13, 12:59 PM PKT

## Files in this folder

| File | What it is |
|---|---|
| `index.html` | The whole game. Open it in any browser, it just plays. |
| `og-image.png` | Open Graph image, 1200x630. Title plus the bounty credit line. |
| `LICENSE` | MIT license text. |
| `build_og.py` | The script that draws the OG image. Rebuilds `og-image.png`. |
| `README.md` | This file. |

## Claim copy (copy and paste as written)

**Title:**
```
PROVE IT!
```

**Description:**
```
A mobile game where your phone camera is the controller. Poidh runs on one idea, pics or it didn't happen, so this game makes you prove things with your real camera. Five challenges per game, ten seconds each, three lives. Point the camera at something red, blue, green or yellow, something bright, something dark, something moving, or the sky, and the game checks the live frame and stamps PASS or FAIL on the spot.

Play it here: [paste live game link here]

The game is open source under the MIT license: [paste GitHub repo link here]
```

## Filing steps (phone first, in order)

1. Save all the files in this folder to your phone.
2. On GitHub, create a new public repo named `prove-it-game` and upload all the files.
3. Deploy the game free with Netlify Drop: open https://app.netlify.com/drop in your browser, drag the whole folder onto the page, copy the live link it gives you.
4. Open the live game on your phone and play one full round with the camera to check it works.
5. Take a screenshot of the game as your claim image.
6. Open https://poidh.xyz/base/bounty/1584, tap Submit claim, upload the screenshot as the claim image, paste the title above, paste the description above with your live game link and your GitHub repo link in place of the brackets, then submit and sign.
7. Deadline: Sunday Dec 13, 12:59 PM PKT.

## Build note (what was verified)

- The JavaScript was extracted from `index.html` and passed `node --check` with no errors.
- Classifier unit tests in Node, 18 passed, 0 failed, with synthetic pixel data: solid red passes RED and fails BLUE; solid blue passes BLUE; solid green passes GREEN; solid yellow passes YELLOW; grey frames fail all colours; near-white frame (luminance 245.0) passes BRIGHT and fails DARK; near-black frame (luminance 10.0) passes DARK and fails BRIGHT; mid grey fails both; two identical frames (difference 0.00) fail MOVING; two frames with a shifted blob (difference 31.49) pass MOVING; a bright blue top half (luminance 157.1) passes SKY; a green top half fails SKY.
- No external resources in `index.html`: zero script src, link, img, @import, url() or fetch calls. The only http URL in the file is the footer link to the bounty page, which the brief requires. No external fonts, images or audio files anywhere.
- Visible copy scanned: zero dashes in the game UI, and no bounty number in the game UI. Claim title and description scanned: no dashes and no bounty number.
- The OG image was read back at full size: title, bounty line and taglines are legible and nothing is cut off.
- Game logic traced through once: a pass scores 100 plus up to 50 time bonus times the combo multiplier (x1, x2, x3); a fail costs one life; a timeout costs one life; consecutive passes build the combo; the game ends at 0 lives or after 5 challenges; best score persists in localStorage; a denied camera shows a clear screen with a RETRY button.
- Honest limit: the camera flow itself could not be live tested in this environment, so play one full round with the camera on the live link at step 4 before filing.
