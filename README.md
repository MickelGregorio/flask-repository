# Mickel Gregorio Portfolio

**Live website:** [View my portfolio](YOUR_GITHUB_PAGES_URL)  <!-- TODO: https://<username>.github.io/<repo>/ -->

## About
I am a 3rd-year BSIT student at FEU Cavite interested in programming, hardware, editing, and networking.
I am a full stack developer who also manages social media for my family’s aircon services business. My portfolio presents my web projects, skills, and certificates.

## Technologies Used
- Python + Flask — builds the pages from templates and one data file (`data.py`)
- Frozen-Flask — turns the Flask site into static files in `docs/` for hosting
- HTML, CSS, JavaScript — layout, animations, sound effects, and page transitions
- GitHub Pages — website hosting

## Featured Projects
| Project | Purpose | Tools | My contribution | Evidence |
|---|---|---|---|---|
| Cavite Heritage Documentation Website | Fieldwork-based site for Cavite heritage sites (Cavite Book Project 101) | HTML, CSS | Designed and built the whole site | [Live site](https://heritagesitesfeuc.netlify.app/) |
| MVXU | Multi-page e-commerce site with an admin panel | HTML, CSS | Designed and built the whole site, including the admin panel | [Live site](https://webdevfinalsmvxu.netlify.app/) |
| Someday Brews | Website for a coffee shop with Cavite branches and FEU Cavite student perks | HTML, CSS | Designed and built the whole site | [Live site](https://someday-brews.pages.dev/) |

## Certificates
- [Claude 101 — Anthropic Academy](https://academy.claude.com/verify/d75b05ff8ed80fffdb04b1ef284c94a0)
- [Introduction to AI — Google via Coursera](https://www.coursera.org/account/accomplishments/verify/KKH5F3DBKIXT)

## Screenshot
![Preview of my portfolio homepage](assets/portfolio-preview.png)

## Run Locally
1. Clone or download this repository.
2. Install dependencies: `pip install -r requirements.txt`
3. Preview the site: `python app.py`, then open http://127.0.0.1:5000
4. To rebuild the published site after editing: `python freeze.py` (writes `docs/`)

## Folder Structure
- `app.py` — Flask routes
- `data.py` — all site content (profile, skills, projects, certificates)
- `templates/` — HTML templates (Jinja)
- `static/` — CSS, JavaScript, fonts, sound effects, images
- `freeze.py` — builds the static site into `docs/`
- `docs/` — built site served by GitHub Pages
- `assets/` — README screenshots

## Credits
- Fonts — Anton, Montserrat, Silkscreen, Instrument Serif (Google Fonts); `persona.ttf` from Persona (Atlus)
- Sound effects — from Persona (Atlus)
- Portrait — fan art by @jingzhikaoxiang (刺) on X/Twitter
- Design inspiration — Persona 3 UI (fan tribute, not affiliated with Atlus)

## Contact
- [GitHub profile](https://github.com/MickelGregorio)
- Email: mickelgregorio2019@gmail.com
