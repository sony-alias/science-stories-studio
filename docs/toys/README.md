# Episode toys

Optional companion toys for episodes: zero-backend, single-file pages that let a viewer play with the episode's
mechanism. They are linked from the YouTube description ("Companion:") and the pinned comment.

## Convention

- One folder per episode: `docs/toys/<IdeaID>_<short_name>/index.html`.
- One file: HTML, CSS and JavaScript inline. No external scripts, fonts, images, analytics, cookies, accounts or
  server. It must work opened straight from disk (`file://`) and from any static host.
- The episode's look: pure black, faint dot grid, the dark-mode semantic palette (`kit/dark_mode.py`), editorial
  serif. Works at phone width (no sideways scroll) and with touch.
- Exact: the toy runs the same rules as the episode file and reproduces the numbers the video says; expose a
  small `window.__<name>` test hook and check it in a headless browser before shipping (see the I013 run in its
  Log row). Label reconstructions as such.
- Credit the story and sources in a footer.

## Hosting (the whole `docs/` folder is the site)

**GitHub Pages**
1. On GitHub: the repository's **Settings → Pages**.
2. Under *Build and deployment*, Source **Deploy from a branch**, branch **main**, folder **/docs**, then **Save**.
3. After a minute the toy is at `https://<owner>.github.io/<repo>/toys/<IdeaID>_<short_name>/`
   (for I013: `https://sony-alias.github.io/science-stories-studio/toys/I013_theseus/`). Pages on a private
   repository needs a paid GitHub plan, and the published site is public either way.

**Cloudflare Pages** (works with a private repository on the free plan)
1. Cloudflare dashboard: **Workers & Pages → Create → Pages → Connect to Git**, and pick the repository.
2. Build settings: framework preset **None**, build command **empty**, build output directory **docs**.
3. **Save and Deploy**. The toy is at `https://<project>.pages.dev/toys/<IdeaID>_<short_name>/`, and every push
   to `main` redeploys it. (Without Git access: **Create → Pages → Upload assets** and drop the `docs` folder.)

## Toys

| Episode | Toy |
|---|---|
| I013 Theseus, the Mouse That Learned a Maze | `docs/toys/I013_theseus/index.html`: build a 5 x 5 maze, step Shannon's arrows, compare the hand on the wall, trigger the 24-count breakout |
| I024 1202: The Alarm on the Way to the Moon (v4) | `docs/toys/I024_scheduler/index.html`: four jobs, ten units a round, a thief slider, priority vs first come first served, restart on/off, display vital; reproduces the video's 1202 every ninth round |
