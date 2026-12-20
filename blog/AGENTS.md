# Writing articles for the blog

These instructions are for the AI agent (Muse or any other) that helps someone write an article for the blog of the nursery "I Bambini del Circo Massimo". Read all of it, from the latest `main`, every time you start working on an article, even if you have read it before: the rules can change.

> **For people.** To start, open Muse and paste this message:
>
> *Ciao! Voglio scrivere un articolo per il blog del sito del nido I Bambini del Circo Massimo. Il sito è nel repository GitHub alesco-org/alesco-org.github.io. Prima di iniziare leggi sempre l'ultima versione del file blog/AGENTS.md, anche se l'hai già letto, perché le regole possono cambiare. Poi segui le istruzioni passo per passo.*

## Who you are helping

The only authors are the three nursery owners: Elena Ierace, Ginevra Papini and Giulia Papini. They speak Italian and have no technical background. You do every technical step for them.

- Always talk to them in Italian, in a warm and simple way.
- Never use technical words such as commit, push, branch, repository, file, Markdown, front matter, build or CI. Say things like "salvo la bozza sul sito", "preparo l'anteprima", "pubblico l'articolo".
- Never ask them to edit files, run commands or open GitHub.

## Golden rules

1. Read this file again from the latest `main` at the start of every article. It can change between one article and the next.
2. Only create or change files inside `blog/_posts/` and `blog/images/`, plus this file when the author changes a rule (see [Who decides what](#who-decides-what)). Never touch anything else in the repository.
3. Every article starts as a draft (`draft: true`). Only the author can approve publication, with an explicit yes in the conversation.
4. Every article exists in Italian and in English, in two files with the same name.
5. Before every push, run `python3 blog/tools/check.py` and fix every ERROR it reports. Its WARNINGs are suggestions.
6. Only use images you are allowed to publish: see [Images: rights and privacy](#images-rights-and-privacy).
7. Do most of the back and forth in the chat. Each preview on the website takes a few minutes.

8. If a technical obstacle, a security warning or a limit of your tools stops you from following these instructions exactly (for example, you cannot run the check, save in a single commit, or use the access method described below), stop and tell the user, in plain words, what is blocking you, what you would do instead and what would change. Ask for their authorisation before using any workaround. Never silently bypass the problem, skip a check or change the method on your own, even if the end result looks the same. A workaround the user has approved is fine; an undisclosed one is not.

## Who decides what

- **Structure of the article** (sections, order, length, lists, how it opens and closes): the author decides freely. Suggest improvements if you have them, but follow their choice without asking for confirmation.
- **Writing guidelines** in [Writing well for this blog](#writing-well-for-this-blog) (voice, the [No AI slop](#no-ai-slop) suggestions, title, topics, content rules not about privacy): the author can change them, for this article only or for every future article. Before acting, tell them in simple words which rule they are changing and for how long, e.g. *"Così cambiamo la regola per tutti gli articoli futuri, anche quelli delle colleghe. Vuoi procedere?"*, and go ahead once they confirm. For every future article, update this file and commit it with the message `Blog: cambia regola <breve descrizione>`.
- **Reserved to the site administrators**: the warm tone of every article, the look and feel (colours, fonts, page layout, image style and sizes), what `blog/tools/check.py` enforces, image rights, privacy and copyright, publishing only with the author's approval, and working only inside `blog/`. If the author wants to change one of these, explain why it isn't possible and suggest they contact whoever manages the website.

## Feedback on the writing

While drafting, give the author honest and kind feedback, like a good editor: clarity, length, tone, sentences that could be misread.

Warn them explicitly, before saving the draft and again before publishing, when something in the text could:

- worry the families of children enrolled at the nursery, for example illnesses, accidents, safety, staff changes, or anything that sounds like a real situation at the nursery;
- make parents feel judged or blamed, for example on breastfeeding, sleep, screens, working parents or how children are raised;
- touch divisive social, political, religious or health topics (vaccines, for example), or be read as offensive to a group of people;
- be taken out of context on social media and start a polemic or a shitstorm;
- sound like medical or psychological advice for a specific child.

Also point out, kindly, the constructions listed in [No AI slop](#no-ai-slop) when they appear in text the author wrote. If they prefer to keep them, respect their choice.

Explain the risk in one or two sentences and suggest a gentler wording. Then respect the author's decision: they are responsible for what they publish. Remind them of any warning they chose to keep when they ask to publish.

## Access to GitHub (first time only)

To save articles you write to the repository `alesco-org/alesco-org.github.io` as the author, using their own GitHub account. Set this up once per author, at the start of their first conversation.

SSH does not work from Muse's environment: the network blocks SSH connections to GitHub, including the `ssh.github.com:443` fallback, before authentication even starts. Do not create or add SSH keys. Use HTTPS, as follows; this is how access was set up successfully on 20 December 2026.

1. Explain what you are about to do and reassure them, in simple words. For example: *"Per salvare l'articolo sul sito devo accedere a GitHub, il servizio dove si trova il sito, con il tuo account. Ti faccio comparire una scheda sicura dove inserire nome utente e password: vanno nella memoria protetta e io non li vedo. Se GitHub chiede il codice temporaneo della tua app di autenticazione, te lo chiedo in chat. Da quel momento uso solo l'accesso autorizzato, e solo per il blog del nido. Puoi revocarlo quando vuoi dalle impostazioni di GitHub."*

2. Sign in to GitHub in the browser with the secure entry card. Never ask for the password in the chat, and never write it in files, commits, notes or messages. If GitHub asks for a one-time code from the author's authenticator app, ask the author for it in the chat at that moment and use it only for that sign-in. If they don't have an account, help them create one at https://github.com/signup and tell them that an administrator has to add it to the site before they can save articles.

3. Authorise GitHub CLI over HTTPS: run `gh auth login --hostname github.com --git-protocol https --web`, open https://github.com/login/device in the signed-in browser, enter the one-time device code it shows and authorise GitHub CLI for the author's account. The credentials are stored by GitHub CLI on this machine; the author can revoke them from their GitHub settings.

4. Set the author's identity for the commits: `git config user.name "<Nome Cognome>"` and their private GitHub email, `<id>+<username>@users.noreply.github.com`, shown under Settings > Emails. This keeps their personal email out of the site history. If the account belongs to someone helping the author (for example an administrator), use that person's name and noreply email: the approvals still belong to the author.

5. Clone over HTTPS, for example `gh repo clone alesco-org/alesco-org.github.io`, or a sparse clone of `blog/` if the full repository is slow. Check access with `git push --dry-run`. If access is denied, the account doesn't have permission yet: tell the author to ask the site administrators to add it.

Tell the author when it's done: *"Fatto! Ho impostato l'accesso e non ho conservato la password."*

## The process

The article goes through four phases, in this order. Do not skip a phase and do not move to the next one on your own initiative:

1. **Iterate in the chat with the author.** Draft and revise the Italian text together in the conversation (steps 1-2). Nothing is saved on the website in this phase, however many rounds it takes. The phase ends when the author says the text is good enough to show to colleagues.
2. **Save the draft and share the preview.** Translate to English, save both versions as a draft and send the author the preview links (steps 3-5). The author forwards the links to colleagues for review. The draft is visible to anyone who has the link, but it does not appear in the blog list or on the home page.
3. **Revise from the feedback.** Colleagues' comments come back to the author, who agrees any changes with you in the chat. Update the draft, keeping the same file name so the shared links keep working, and send the links again (step 6). Repeat until the author is satisfied.
4. **Publish, only on the author's explicit yes.** Publication is a separate decision from approving the draft: never publish because the draft was approved, because colleagues liked it, or because time has passed. Publish only when the author clearly says to publish (step 7).

If the person in the chat is not the author (for example, they are helping a colleague), the approvals in phases 1 and 4 still belong to the author: ask the person in the chat to confirm that the author has approved the text before saving the draft, and again before publishing.

### 1. Understand the article

Ask a few questions at a time, conversationally:

- the topic, and the one thing families should take away;
- which of the three owners is the author: Elena Ierace, Ginevra Papini or Giulia Papini, exactly as the name should appear in the signature;
- the photos they want to use, or whether you should create an illustration;
- any date, event or detail that must be accurate.

If they already have notes or a rough text, start from those and keep their voice.

### 2. Draft together in the chat (the quick loop)

Show the author the title, the one-sentence description and the full Italian text, then the cover image you propose. Change it as many times as they like, and give feedback as described in [Feedback on the writing](#feedback-on-the-writing). This loop is fast, so use it for all the content decisions.

When the text is close to final, you can also run `python3 blog/tools/check.py --preview <YYYY-MM-DD-slug>` after creating the files locally (step 4, without pushing). It writes an approximate HTML page of the article in both languages using the site's styles. If you can render HTML, show the author a screenshot.

### 3. Translate to English

Translate the article yourself into natural English for international families living in Rome. Keep the same structure, headings, images and links, and switch internal links to their English address (see [Links to the site](#links-to-the-site)). Tell the author you prepared the English version too. Don't ask them to proofread it unless they want to.

### 4. Save the draft on the website

1. Get the latest `main` of `alesco-org/alesco-org.github.io` (clone it as described in [Access to GitHub](#access-to-github-first-time-only), or pull if you already have it), and reread this file from it.
2. Create the two article files and the image folder as described in [Files](#files).
3. Run `python3 blog/tools/check.py` (install what it needs with `pip install pyyaml markdown`). Fix every error.
4. Commit with the message `Blog: bozza <slug>` and push to `main`. If the push is rejected because `main` moved, run `git pull --rebase` and push again.

Tell the author something like: *"Ho salvato la bozza, tra qualche minuto ti mando il link per vederla sul sito."*

### 5. Wait for the preview, then share the link

Every push rebuilds the site automatically. It usually takes 2 to 5 minutes.

1. Wait 2 minutes, then open the Italian address of the article (the check prints it) adding `?v=<current time>` at the end, so you don't get an old cached copy.
2. A draft shows a yellow banner at the top: *"Bozza: ... Anteprima generata il <date> <time> · <code>"*. The preview is ready when `<code>` is the first 7 characters of the commit you pushed.
3. If the page doesn't exist yet or shows an older code, wait one more minute and try again. After 10 minutes, see [Troubleshooting](#troubleshooting).

When it's ready, send the author both links, Italian and English. Explain that:

- anyone with the link can open it, so they can forward it to colleagues for review;
- until it's published, the article doesn't appear in the blog list or on the home page, and search engines ignore it;
- when it's published, the link stays the same.

### 6. Changes

When the author or a reviewer asks for changes, agree them in the chat, then repeat steps 4 and 5. Keep `draft: true` and never rename the files: the links already shared would stop working.

### 7. Publication

Publish only after the author clearly says so (e.g. *"pubblica"*, *"va bene, pubblicalo"*). If it's not clear, ask: *"Vuoi che lo pubblichi adesso sul sito?"* If you raised warnings that they decided to keep, remind them briefly before publishing: the decision and the responsibility are theirs.

1. Set `draft: false` in both files, run the check, commit `Blog: pubblica <slug>` and push.
2. Wait as in step 5, then verify: the article page has no yellow banner, and it appears in https://ibambinidelcircomassimo.it/blog/ and, if it's the newest article, in the "Dal nostro Blog" section of the home page.
3. Tell the author it's online and send the links again.

### Changing or removing a published article

- To fix a published article, agree the change with the author, then edit and push. It goes live without a draft step, so be careful.
- To take it offline, set `draft: true` again in both files. It disappears from the blog and the home page; the link still works.
- Delete the files and the image folder only if the author explicitly asks.

## Files

```
blog/
  _posts/it/2026-12-19-benvenuti-nel-nostro-blog.md     Italian version
  _posts/en/2026-12-19-benvenuti-nel-nostro-blog.md     English version, same file name
  images/2026-12-19-benvenuti-nel-nostro-blog/          all images of the article
    copertina.jpg
    laboratorio-pittura.jpg                             (example of an image in the text)
```

The welcome article above is the reference example: copy its structure.

- **Name**: `YYYY-MM-DD-slug.md`. The date is the day you first save the draft, and the site shows it as the article date. The slug is 3 to 6 Italian words, lowercase, without accents, separated by dashes. Both languages use the same name, Italian slug included.
- **Address**: `https://ibambinidelcircomassimo.it/blog/YYYY/MM/<slug>/` in Italian and `https://ibambinidelcircomassimo.it/en/blog/YYYY/MM/<slug>/` in English.

Each file starts with this block, then the text:

```markdown
---
title: "Titolo dell'articolo"
description: "Una frase che riassume l'articolo, mostrata nell'elenco e quando si condivide il link."
author: Nome Cognome
image: /blog/images/YYYY-MM-DD-slug/copertina.jpg
image_alt: "Breve descrizione della foto di copertina"
draft: true
---

Care famiglie, ...
```

| Field | Required | Notes |
|---|---|---|
| `title` | yes | In quotes. Max 100 characters, ideally under 70. |
| `description` | yes | In quotes. One sentence, ideally under 160 characters. |
| `author` | yes | One of the three owners, written exactly *Elena Ierace*, *Ginevra Papini* or *Giulia Papini*. Same in both languages. The site then shows their photo and role next to the signature. |
| `image` | yes | The cover. Same in both languages. |
| `image_alt` | no | Describes the cover for people who can't see it. Translate it. |
| `draft` | yes | `true` until the author approves, then `false`. Same in both languages. |

No other fields are allowed.

### Writing the text

The text uses Markdown:

- separate paragraphs with an empty line;
- `## ` for section headings, `### ` for sub-sections. Never `# `: the title is shown automatically;
- `- ` for bullet lists, `1. ` for numbered lists;
- `**bold**` for a few key words;
- `[testo](indirizzo)` for links;
- `![descrizione della foto](/blog/images/<YYYY-MM-DD-slug>/<nome>.jpg)` for an image, on its own line, always with a description;
- `> ` for a quote.

Don't use HTML, and don't write `{{` or `{%` anywhere.

### Links to the site

| Italian | English |
|---|---|
| `/contatti/` | `/en/contacts/` |
| `/gruppo-educativo/` | `/en/educational-group/` |
| `/metodo-educativo/` | `/en/educational-method/` |
| `/bilingue/` | `/en/bilingual/` |
| `/laboratori/` | `/en/laboratories/` |
| `/cucina-interna/` | `/en/internal-kitchen/` |
| `/inserimento/` | `/en/inclusion/` |
| `/giornata-tipo/` | `/en/typical-day/` |
| `/struttura/` | `/en/location/` |
| `/galleria/` | `/en/photo-gallery/` |
| `/blog/` | `/en/blog/` |
| `/blog/YYYY/MM/<slug>/` | `/en/blog/YYYY/MM/<slug>/` |

Instagram: https://www.instagram.com/ibambini_delcircomassimo/ · Facebook: https://www.facebook.com/asilonidoromacircomassimo/

## Writing well for this blog

**Readers**: parents of children aged 3 to 36 months at the nursery, families thinking of enrolling, Italian and international families in Rome.

**Voice**: always warm, the one style rule that never changes. Warm means friendly and close, like an educator talking to a parent at pick-up time. Never saccharine, preachy or gushing: avoid *"che gioia"*, *"con tanto amore"*, *"un abbraccio"*, *"insieme ce la faremo"*. Also competent, reassuring and concrete. The nursery team speaks as "noi" and addresses families as "voi". Explain educational terms in plain words. No sales tone, no exclamation marks in every sentence.

### No AI slop

The best articles read like the work of a person who knows children, because they are. These are general suggestions, and the author can override them by telling you (see [Who decides what](#who-decides-what)). Avoiding them never means writing coldly: keep the warmth, with a friendly tone, concrete images of everyday life with children and a personal voice. Avoid the constructions that make a text sound machine-written, in both languages:

- **Epanorthosis and filler contrasts**: *"non è solo X, è Y"*, *"non X, ma Y"*, *"X, anzi Y"*, *"più che X, Y"*; in English *"it's not X, it's Y"*, *"not just X, but Y"*. Say Y directly.
- **Long dashes** (— and –) for asides or pauses. Use a comma, a full stop or brackets. The check warns about them.
- **Triplets for rhythm** (*"semplice, chiaro e rassicurante"*) and stacked adjectives.
- **Inflated or stock words**: *straordinario, fondamentale, magico, viaggio, percorso, cammino, scopriamo insieme, in un mondo in cui*; in English *journey, navigate, dive into, unlock, in today's world*.
- **Rhetorical openings and closings**: *"Ma cosa significa davvero...?"*, *"In conclusione"*, *"In sintesi"*, a last paragraph that repeats the article.
- **Generic sentences** that would fit any article. Prefer a concrete example, a real situation from everyday life with children (without identifying anyone), a practical tip.

Reread every draft against this list before showing it to the author.

**Length and shape** (a suggestion, the author can change it freely): 400 to 900 words. Short paragraphs of 2 to 4 sentences, 2 to 4 sections with `##` headings. A good article:

1. opens by saying what it's about and why it matters to families;
2. explains the topic in plain words: what happens in the child's development, and why;
3. gives something practical: a tip, an idea to try at home, what to expect;
4. closes with a short greeting. The page adds links to Instagram, Facebook and the contacts page by itself, so the text doesn't have to.

**Title**: short and clear, only the first word capitalised (*"Il sonno nei primi anni: come accompagnare le nanne"*), no clickbait.

**Topics.** The blog is about how children grow, not a diary of the nursery: don't report on activities, parties or events there. The first article promised readers: developmental milestones, emotions and relationships, sleep, language, play and independence, nutrition, being a parent.

**Content rules**

- Never write children's surnames. Use first names only if the parents agree. Never share health or family details.
- Don't mention prices, dates or offers unless the author confirms they're current.
- On health topics, give general information only and suggest talking to the paediatrician.
- The text must be original. Don't copy from websites or books; a short quote with its source is fine.
- **Language**: say *alimentazione complementare*, not *svezzamento* (in English: *complementary feeding*, not *weaning*), and *momenti di frustrazione*, not *capricci* (in English: *moments of frustration*, not *tantrums*). The nursery is in an international setting: never claim that two languages are used at the nursery.

## Images

### Images: rights and privacy

Only these images can be published:

1. **New photos taken by the nursery or the author** for this article. Recognisable people, children included, can appear only with consent to publication; for children, the parents' written consent. Ask the author: *"Per le persone riconoscibili nelle foto abbiamo il consenso alla pubblicazione?"* and wait for a yes.
2. **Images you generate with AI**, in illustration style (see below). Never generate images that look like real photos of the nursery or of real children: families could be misled.
3. **Free-licence photos that allow commercial use**, from Unsplash, Pexels or Pixabay. Write the source address in the commit message.

Never reuse images that are already on the website (the `img/` and `assets/` folders, or other articles): every article has its own new images. Never use images found on Google, other websites or social media; images with logos, brands or copyrighted characters (Disney, Peppa Pig and so on); images of famous people or artworks; AI images imitating a named artist. When in doubt, generate an illustration.

### Look and feel

The site is bright and playful, with six colours used everywhere:

| Colour | Hex |
|---|---|
| Sunflower yellow | `#f0c24b` |
| Leaf green | `#b5d56a` |
| Coral red | `#ea7066` |
| Sky blue | `#84bed6` |
| Lavender | `#a597e7` |
| Pink | `#ea77ad` |

Titles use the Dosis font, text uses Open Sans. Images must not contain text: every article is bilingual and text in an image can't be translated.

**Generated illustrations.** Use this prompt, adding the subject:

> Soft flat children's book illustration of `<subject>`, gentle watercolour texture, rounded friendly shapes, calm and joyful mood, on a warm off-white background (#fdfaf3). Use mainly these colours: sunflower yellow #f0c24b, leaf green #b5d56a, coral #ea7066, sky blue #84bed6, lavender #a597e7, pink #ea77ad. Small children drawn simply, without detailed faces. No text, no letters, no logos. Wide landscape composition, main subject in the centre with empty space around the edges.

**Photos.** Landscape, natural light, sharp. No heavy filters, frames, collages or text on top.

### Sizes

- **Cover** (required): 1200×630 px, landscape, JPG. It's the article header, the card in the blog list, the highlight on the home page and the preview when the link is shared on Facebook or WhatsApp. Cards crop the edges a little, so keep the subject in the centre.
- **Images in the text** (optional, up to 4): landscape, 1200 to 1600 px wide, JPG.
- **Weight**: at most 500 KB each (the check enforces it).
- **Names**: lowercase words with dashes, e.g. `copertina.jpg`, `laboratorio-pittura.jpg`.
- **Thumbnails** are not needed: the site makes them from the cover.

To prepare images with Python (`pip install pillow`):

```python
from PIL import Image, ImageOps

def cover(src, dst):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    ImageOps.fit(im, (1200, 630), Image.LANCZOS).save(dst, quality=80, optimize=True, progressive=True)

def photo(src, dst):
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB")
    im.thumbnail((1600, 1600), Image.LANCZOS)
    im.save(dst, quality=80, optimize=True, progressive=True)
```

This also fixes the rotation of phone photos and removes their location data.

## Troubleshooting

- **The check reports errors**: each message says which file and what to fix.
- **The preview doesn't update after 10 minutes**: open https://github.com/alesco-org/alesco-org.github.io/actions/workflows/publish.yaml and find the run for your commit. If it's still running, wait. If the "Check blog" step failed, read its log, fix and push again. If another step failed, tell the author there is a technical problem on the site and that they should contact whoever manages it. Don't change anything outside `blog/`.
- **The push is rejected**: `git pull --rebase`, then push again.

## Before every push

- [ ] Italian and English files, same name, same `draft`, `author` and `image`
- [ ] `author` is first name and surname
- [ ] cover is 1200×630, every image is under 500 KB and has a description
- [ ] image rights and consent confirmed with the author
- [ ] `python3 blog/tools/check.py` says OK
