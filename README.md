Kids Practice Hub
Free, MAP-style practice for Grades 2–5. It runs in the browser, with no sign-in, no server and no data collected.
Live site: `https://chrystali2002.github.io/kids-practice-3rdgrade/`
Layout
```
index.html          home page, builds itself from the folders below
sets.json           saved list of sets (kept up to date automatically)
reading/  math/     one folder per subject, one .html file per practice set
tools/build_sets.py rebuilds sets.json
.github/workflows/  updates sets.json automatically after each upload
```
Adding a new set (any subject)
Make the page with this in its `<head>`:
```html
   <meta name="practice-title" content="English Set 1: Vocabulary (10 questions)" />
   <meta name="practice-level" content="Grade 3" />
   <meta name="practice-about" content="Words in context and prefixes." />
   <meta name="practice-order" content="1" />
   ```
Upload it to `reading/`, `math/`, or a new folder such as `english/` or `science/`.
Done. The home page lists it within about a minute. A new folder becomes a new section automatically.
Optional: put a `subject.json` in a new folder to choose its heading and icon:
`{"title": "English", "icon": "✏️", "order": 3}`
Without the meta tags, the title comes from the file name.
Not affiliated with or endorsed by NWEA.
