# AI Agents from Scratch (EN.601.213)

Website and course files for the Jay Term 2027 course at Johns Hopkins University, taught by Tajamul Ashraf.

Course page: <https://tajamul21.github.io/AI-Agents-from-scratch/>

**Students:** start with the [setup guide](https://tajamul21.github.io/AI-Agents-from-scratch/setup.html). The notebooks are in `labs/` and `homework/`.

```
index.html              the course page
setup.html              the setup guide
slides/                 lecture slides, one PDF per meeting (meeting-01.pdf, ...)
labs/                   lab notebooks, the Python refresher, and check_setup.py
homework/               starter exercises and homework notebooks
requirements.txt        the Python packages the course uses
assets/css/style.css    styles (colors and sizes are variables at the top)
assets/js/site.js       menu button on phones; "Next"/"Today" label in the schedule
assets/img/             instructor photo, university shield, favicon, and a placeholder for staff without a photo
assets/fonts/           Roboto web fonts and their license
.nojekyll               tells GitHub Pages to serve the files as they are
```

The site is plain static HTML: two pages, one stylesheet, and a few lines of JavaScript. There is no build step.

## Preview

Open `index.html` in a browser.

## Edit

Everything students read is in `index.html` and `setup.html`.

- **Details still to fill in.** Search `index.html` for `TBA`: office hours, optional-lab times, and readings for Meetings 2 to 5 and 7. Where students submit their work is also still to be added, in the "Assignments" section.
- **Schedule.** Each meeting is one `<tr>` in the table under `id="schedule"`. To add slides or a notebook, put links after the meeting title. Meeting 1 shows the pattern: slides link to the PDF in `slides/`, and each notebook gets three links (view on GitHub, open in Colab, download).
- **Materials for a new meeting.** Put the slide PDF in `slides/`, notebooks in `labs/` or `homework/`, add the links to that meeting's row, then commit and push.
- **Solutions and instructor notes do not belong in this repository.** It is public. Keep them in a folder outside it.
- **Staff.** Photos are square images in `assets/img/`. To add a TA, copy the `<a class="person">` block in the "Course staff" part of the page.
- **Code of Conduct.** This section is the standard JHU text, word for word: the university's integrity statement, the Computer Science Academic Integrity Policy (the italic block), and the equal opportunity statement. Leave the wording as it is.
- **Look.** Colors, widths, and sizes are variables at the top of `assets/css/style.css`.

## Publish on GitHub Pages

The repository is <https://github.com/Tajamul21/AI-Agents-from-scratch>.

First push, from this folder:

```
git init -b main
git add .
git commit -m "Add course website"
git remote add origin https://github.com/Tajamul21/AI-Agents-from-scratch.git
git push -u origin main
```

Then turn on Pages once: open the repository's **Settings**, then **Pages**. Under "Build and deployment", set **Source** to "Deploy from a branch", choose the `main` branch and the `/ (root)` folder, and click **Save**. After a minute or two the site is served at `https://tajamul21.github.io/AI-Agents-from-scratch/`.

To update the site later, edit the files, then run `git add .`, `git commit -m "..."`, and `git push`.

All paths in the site are relative, so it also works from a `/docs` folder if this repository later holds the starter code as well. In that case move the site into `docs/` and choose `/docs` as the Pages folder.

## Credits

- **Design.** The look and layout are adapted from the course page of [CS 601.471/671 NLP: Self-supervised Models (Fall 2026)](https://self-supervised.cs.jhu.edu/fa2026/) by Daniel Khashabi. The page footer carries the same credit. The HTML and CSS in this repository were written for this site.
- **Typeface.** Roboto, copyright The Roboto Project Authors, under the SIL Open Font License 1.1 (see `assets/fonts/OFL.txt`). The files here are Latin subsets of the original fonts.
