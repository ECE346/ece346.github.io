# USAFA Syllabus — LaTeX package

`usafasyllabus.sty` reproduces the official USAFA Word syllabus template in LaTeX:
the letterhead and seal, the navy section rules, the five table styles, the
numbered section/subsection scheme, and Word's spacing and line-breaking rules.
Output is measured against Microsoft Word's own rendering of the official
template, so a syllabus written with this package prints the same as the .docx
it replaces. Write the content, not the formatting.

## Requirements

* **TeX Live (or MacTeX) 2021 or newer.** All packages it needs (`fontspec`,
  `tabularray`, `enumitem`, `eso-pic`, `ulem`, `etoolbox`, `geometry`,
  `hyperref`) are in a full TeX Live install.
* **XeLaTeX.** `pdflatex` will **not** work — the package loads `fontspec` and
  refuses to run on anything but XeTeX.

The folder ships a `.latexmkrc`, so the one-line build is

```
latexmk yourfile.tex
```

It selects XeLaTeX and reruns as often as the hyperlinks, page numbers and the
page breaks inside long tables need. Without `latexmk`, run `xelatex` **twice**:

```
xelatex -interaction=nonstopmode yourfile.tex
xelatex -interaction=nonstopmode yourfile.tex
```

## Quick start

1. Copy `template.tex` to `<your-course>.tex` in this folder (the folder must
   keep `usafasyllabus.sty`, `dow-seal.png`, `.latexmkrc` and `fonts/`).
2. Fill in the `\SyllabusSetup{...}` block at the top. It is the one place the
   course's identity is written down: it feeds §1's *Course Identification*
   table, §3a's *Course Director* table and the letterhead's third line.

   ```latex
   \SyllabusSetup{
     department   = {Department of Mathematical Sciences},
     course       = {Math 356},
     title        = {Introduction to Statistics},
     hours        = {3.0},
     term         = {Fall 2026},
     prereqs      = {Math 142},
     coreqs       = {None},
     director     = {Lt Col Jane Doe},
     office       = {Fairchild, 6D25},
     phone        = {719-333-0000},
     email        = {jane.doe@afacademy.af.edu},
     office-hours = {Monday 12:30-1:30, or by appointment},
   }
   ```

   Delete the template's `letterhead={...}` and `email-link=false` lines once
   the department and the address are real: the letterhead is then the
   `department` value in capitals and the address becomes a `mailto:` link.
3. Work down the file replacing every gray bracketed placeholder. Each one is
   wrapped in `\FillIn{...}` (a macro defined at the top of `template.tex`, not
   part of the package). **Delete the wrapper together with the placeholder:**

   ```latex
   hours = {\FillIn{[e.g., 3.0]}},   % before
   hours = {3.0},                    % after
   ```

   Each `\FillIn` still in the document is counted, and the build ends with
   `Package template.tex Warning: 12 placeholder fields still contain [FILL-IN]
   text`. The syllabus is done when that warning stops appearing.
4. Add or delete table rows as needed (one line per row — see *Practical tips*).
5. Build, check the PDF.

`sample-syllabus.tex` is a complete worked example (Spanish 131) with commented
usage of every construct. Copy patterns from it whenever the template's blank
form does not show you what you need.

## Files

`usafasyllabus.sty` (the package) · `template.tex` (blank fill-in starting point,
5 pages, matches the official .docx) · `sample-syllabus.tex` (filled-in worked
example) · `template.pdf` and `sample-syllabus.pdf` (reference output of those
two) · `dow-seal.png` (letterhead seal) · `.latexmkrc` (build settings, makes
plain `latexmk` work) · `fonts/` (see below).

## Fonts

Body text is **Times New Roman**, taken from the system. The letterhead uses
**Franklin Gothic Book** and the page numbers use **Aptos**; both ship with
Microsoft Office.

The package resolves them like this:

* Times New Roman — system font by name. If absent, it falls back to TeX Gyre
  Termes with a warning (metrically close, not identical).
* Franklin Gothic Book / Aptos — the copies in `./fonts/` are used **if that
  folder is present**; otherwise the system-installed copies are used; otherwise
  TeX Gyre Heros / the main font are substituted with a warning.

The files in `fonts/` were copied from a local Microsoft Office installation for
convenience. **They are Microsoft-licensed and are not part of this package.**
If you pass this folder on to someone else, they should populate `fonts/` from
their own Office installation rather than rely on the copies here. On Windows
with Office installed, `fonts/` is unnecessary and can be deleted — the system
copies are found automatically.

## API reference

### Course metadata

`\SyllabusSetup{key = value, …}` in the preamble is the single source for the
course's identity. Values may hold any markup (`\FillIn{...}`,
`\SyllabusHighlight{...}`, `\textbf{...}`) and any commas or `=` signs, as long
as the value is wrapped in braces. Keys may be given in any order, and
`\SyllabusSetup` may be called more than once.

| Key | Used by |
|---|---|
| `department` | §1 *Department* row, **and** the letterhead's third line (in capitals) |
| `course`, `title`, `hours`, `term`, `prereqs`, `coreqs` | the other six §1 rows |
| `director`, `office`, `phone`, `email`, `office-hours` | the five §3a rows |
| `letterhead={text}` | letterhead line 3 when it is *not* simply the department in capitals — e.g. `template.tex`'s `DEPARTMENT OF \SyllabusHighlight{[FILL-IN]}`. Give this key whenever `department` holds wrapped content, since uppercasing would case-fold the wrapper's text too. |
| `email-link=false` | print the `email` value as plain text instead of a `mailto:` link (for a placeholder address). Default `true`. |

| Command | Effect |
|---|---|
| `\CourseIdentification[width]` | the complete §1 table — *Course Number*, *Course Title*, *Semester Hours*, *Term*, *Department*, *Prerequisites*, *Co-requisites* — from the keys above. `width` is the shaded label column's total width in Word points, default `107.75pt` (`template.tex` passes `112.25pt`). |
| `\CourseDirectorTable[width]` | the complete §3a table — *Name / Rank*, *Office*, *Phone*, *Email*, *Office Hours*. Default width `90pt`. The address is wrapped in `\SyllabusEmail` unless `email-link=false`. |
| `\Instructor{name}{office}{email}` | one §3b row: `\Row{Instructor:}{name, office, \SyllabusEmail{email}}`. The non-empty parts are joined with `, `, so an empty `email` (or `office`) leaves no trailing separator. Use it inside a `LabelTable`. |

Both table commands are ordinary `LabelTable`s underneath: if a syllabus needs
a row they do not emit, write the environment out by hand instead (below).

The precedence for letterhead line 3 is: an explicit `\SyllabusDepartment`
beats `letterhead=`, which beats `\MakeUppercase` of `department=`.

### Preamble

| Command | Effect |
|---|---|
| `\usepackage[noletterhead]{usafasyllabus}` | drops the page-1 letterhead, seal and motto (page numbers on pages 2+ stay). Default is `letterhead`. |
| `\SyllabusDepartment{NAME}` | third letterhead line, overriding the metadata keys. Default `DEPARTMENT OF LANGUAGES AND CULTURES`. |
| `\SyllabusHighlight{text}` | Word's yellow highlight — used for the blank template's `[FILL-IN]` field inside the `letterhead=` key. Works in body text too. |
| `\SyllabusHeadLines{line1}{line2}{line4}` | the other three letterhead lines (defaults: `DEPARTMENT OF THE AIR FORCE`, `ACADEMIC WING`, `UNITED STATES AIR FORCE ACADEMY`). |
| `\SyllabusMotto{text}` | page-1 footer line. |
| `\SyllabusSeal{path}` | seal image. Default `dow-seal.png`; if the file is missing, no seal is drawn. |
| `\SyllabusTableTextFlush` / `\SyllabusTableGridFlush` | horizontal placement of every table. `GridFlush` (default) puts the table grid on the text margin (Word 2013+); `TextFlush` puts the first cell's *text* on the margin, so the grid hangs slightly left — that is what `template.tex` uses, because the official .docx is saved in an older compatibility mode. |

### Structure

| Command | Effect |
|---|---|
| `\SyllabusSection{TITLE}` | numbered section heading (1., 2., …), bold 12pt. Emits the **previous** section's closing navy rule first. |
| `\SyllabusSection*{TITLE}` | same, but emits no rule (use when you placed the rule by hand). |
| `\SyllabusSubsection{Title}` | numbered subsection (3a, 3b, …), bold number, regular title. |
| `\SyllabusRule` | the navy separator on its own empty line. `\SyllabusRule[15.98bp]` sets that line's height. |
| `\SyllabusRule*` | the rule hung directly under the preceding paragraph's last line, with no empty line between. |
| `\NotForPARelease[text]` | the bold release-restriction line. Default text `SECTIONS 3-9 Not for PA Release`. It emits the previous section's closing rule itself and tells the next heading not to emit a second one. |
| `\SyllabusNote[after]{text}` | the template's "Note:" line — bold `Note:` plus 10pt gray italic. Optional argument overrides the 6bp space after. `\renewcommand\SyllabusNoteLabel{...}` changes the label. |
| `\VersionStamp{text}` | small right-aligned gray italic line, for the version/office/year stamp. |
| `\SyllabusPageBreak[size]` | Word's *in-paragraph* page break: the new page opens as a continuation line and the following block gets no space above it. `size` is the point size of the paragraph carrying the break (default 12). |
| `\SyllabusSpaceBefore{dim}` | Word "space before" for the next paragraph; collapses with whatever space the previous block already contributed. |

**Rules place themselves.** Each `\SyllabusSection` draws the rule that closes
the section before it; the rule closing the *last* section is emitted by
`\VersionStamp`, or at `\end{document}` if there is no stamp. Sections 3–9 of
the official template carry the PA-release line *below* the rule that closes
section 2, and `\NotForPARelease` handles that too:

```latex
\NotForPARelease
\SyllabusSection{COURSE DIRECTOR / INSTRUCTOR INFORMATION}
```

Any rule you write by hand clears the pending one, so nothing is ever drawn
twice: the older explicit form (`\SyllabusRule` + `\NotForPARelease` +
`\SyllabusSection*`, and a closing `\SyllabusRule` before `\VersionStamp`)
produces exactly the same pages. Use it where a rule needs a non-default
height, as `template.tex` does with `\SyllabusRule[15.98bp]`.

### Tables

All five environments collect their rows and typeset one long table that breaks
across pages automatically. Column widths are Word's **total** widths (grid line
to grid line) in Word points — use the numbers from the .docx. LabelTable takes
its one width with a `pt` unit; the `cols=` option of the others takes bare
numbers.

**LabelTable** — the two-column shaded-label tables (§1, §3, §6c, §7). §1 and
§3a are usually written as `\CourseIdentification` / `\CourseDirectorTable`
instead (see *Course metadata*); this is the low-level form they build on.

```latex
\begin{LabelTable}{107.75pt}      % total width of the shaded label column
\Row{Course Number:}{Spanish 131}
\end{LabelTable}
```

* `\Row[keys]{label}{value}` — keys, comma separated: `plain` (label not bold),
  `bold` (default), `small` (10pt label), `nolabel` (label cell left empty).
* `\RowTenPt{label}{value}` = `\Row[small]` — use when a label is too long for
  the column at full size.
* `\RowPlain{label}{value}` = `\Row[plain]`.
* `\RowCont{value}` — continuation row with an empty (still shaded) label cell.
* `\Instructor{name}{office}{email}` — the §3b instructor row (see *Course
  metadata*).
* In a value cell: a blank line or `\par` starts a new paragraph with a 5bp gap;
  `\newline` breaks the line with no gap; `\CellPar[dim]` gives an explicit gap;
  `\CellParTight` starts a paragraph with none. `\CellSpaceBefore{dim}` and
  `\CellSpaceAfter{dim}`, written at the **start** of a cell, add space above the
  cell's first line or keep space below its last.

**MaterialsTable** — §5, navy header row.

```latex
\begin{MaterialsTable}[cols={21,261,99,87},numalign=l,bodysize=10,rowfill=alt]
\MRow*{Title}{Author}{Edition, ISBN}      % numbered automatically
\end{MaterialsTable}
```

* Options: `cols={w1,w2,w3,w4}` (default `21,176.75,117,153.25`);
  `numalign=c|l` for the `#` column (default `c`); `bodysize=<pt>` for the three
  text columns (default `11`; the `#` column is always 10pt);
  `rowfill=band|alt` — `band` (default) shades every body row,
  `alt` alternates shaded/white.
* `\MRow[alt|white]{#}{title}{author(s)}{edition/notes}` — the optional argument
  forces one row's fill. `\Row` and `\Material` are aliases.
* `\MRow*[alt|white]{title}{author(s)}{edition/notes}` — same row without the
  number argument: the `#` column is filled in from the row's position in the
  table (1, 2, 3 …, restarting in each table). Mixing the two forms is fine —
  the count follows the rows, not the starred calls.
* `\Header{a}{b}{c}{d}` replaces the default header row.

**AssessmentTable** — §6a.

```latex
\begin{AssessmentTable}[cols={288,90,90}]
\ARow{Midterm GR}{200 pts.}{8\%}
\ATotal{2600 pts.}{100\%}
\end{AssessmentTable}
```

* Option: `cols={w1,w2,w3}` (default `274.25,103.75,90`).
* `\ARow[alt|white]{component}{points}{percent}` — shading alternates by itself;
  the optional argument forces one row. `\Row` is an alias.
* `\ATotal{points}{percent}` — the shaded TOTAL row.
* `\Header{a}{b}{c}` replaces the default header row.

**GradingScaleTable** — §6b, one call per column, left to right.

```latex
\StandardGradingScale           % the whole standard table, in one command
```

```latex
\begin{GradingScaleTable}       % or spell a non-standard scale out
\GradeCell{100\%-93\%}          % header letter is automatic: A A- B+ B B- C+ C C- D F
\Grade[dark]{A-}{92\% -\newline 90\%}   % explicit letter; `dark` = black body text
\end{GradingScaleTable}
```

* `\StandardGradingScale` emits the ten standard ranges (100%–93%, 92%–90%,
  89%–87%, 86%–83%, 82%–80%, 79%–77%, 76%–73%, 72%–70%, 69%–60%, 59%–0%) with
  their header letters. Use the environment when the cut-offs differ.
* The environment takes no options; the columns are a fixed 46.8bp each and the
  shading alternates by column. Ten calls fill the standard scale.
* `\newline` inside a cell breaks the range over two lines.

**ScheduleTable** — §9, black hairlines.

```latex
\begin{ScheduleTable}[cols={46.15,188.2,116.55,116.6}]
\Lesson*{Topic}{Pre-flight reading}{Graded event}     % numbered automatically
\end{ScheduleTable}
```

* Option: `cols={w1,w2,w3,w4}` (default `46.15,223.6,99,98.75`).
* `\Lesson*{topic}{pre-flight}{graded event}` — the lesson number is the row's
  position in the table (restarting in each table), so inserting or deleting a
  lesson renumbers the rest by itself.
* `\Lesson{n}{topic}{pre-flight}{graded event}` (alias `\Row`) numbers the row
  by hand; an empty argument leaves that cell blank, and `\Lesson{}{}{}{}` is a
  wholly blank row (that is what the blank template's schedule is made of).
  The two forms mix: the count follows the rows, not the starred calls.
* `\Header{a}{b}{c}{d}` replaces the header row.

### Lists and bullets

| Command | Effect |
|---|---|
| `\begin{OutcomeList} \item … \end{OutcomeList}` | learning-outcome list: `1.`, `2.`, text edge 46.8bp, single spaced, no gaps, tight against the paragraph above it. |
| `\begin{CultureList} \item … \end{CultureList}` | same list one indent step further in (54bp) with **bold** numbers and 8bp after the list. |
| `\InfoBullet{text}` | bulleted paragraph indented 36bp, 8bp above / 4bp below. |
| `\InfoBulletFirst{text}` | the same with no space above — for the bullet that directly follows its lead paragraph. |
| `\InfoBulletTight{text}` | bullet with no space above or below, single spaced, for a tight list. |
| `\InfoLead{text}` | the underlined italic run that opens a topic in §8. |

### Inline

| Command | Effect |
|---|---|
| `\SyllabusHref{url}{text}` | underlined teal hyperlink. |
| `\SyllabusEmail{address}` | the address as a `mailto:` link. |
| `\SyllabusHighlight{text}` | yellow highlight. |
| `\SyllabusTwoSpaces` | the template's two-space gap after a heading number. |
| `\SyllabusSize{n}`, `\SyllabusSizeSingle{n}` | set an arbitrary Word point size with Word's multiple-1.1583 or single line spacing. A unitless number means Word points, not TeX points. |
| `\SyllabusSingleSpacing` | single-space the current size. |
| `\SyllabusTwelve`, `\SyllabusEleven` | shorthands for the two body sizes. |

### Tuning lengths

Everything below is a length you can `\setlength` in the preamble. All defaults
are measured from Word — change them only for a deliberate deviation.

| Length | Default | What it does |
|---|---|---|
| `\SyllabusParAfterSkip` | 8bp | space after an ordinary paragraph. Set it inside a group to change one paragraph only. |
| `\SyllabusSectionBefore` / `After` | 8bp / 4bp | space around a section heading (`\SyllabusSubsectionBefore` / `After`, 5bp / 3bp, for subsections). |
| `\SyllabusNoteBefore` / `After` | 3bp / 6bp | space around a `\SyllabusNote`. |
| `\SyllabusRuleBefore` / `After` | 3bp / 3bp | space around a navy rule. |
| `\SyllabusBulletIndent` / `Before` / `After` | 36bp / 8bp / 4bp | `\InfoBullet` geometry. |
| `\SyllabusLabelCellParSkip` | 5bp | paragraph gap inside LabelTable value cells. |
| `\SyllabusTableIndent` | 0pt | shifts every table horizontally. |
| `\SyllabusTableFitSlack` | 2bp | how far a table row may overshoot the page bottom before it is pushed to the next page. Raise it a point or two if a row breaks earlier than Word's. |

## Practical tips

* **A table row cannot split across a page.** A long table breaks between rows,
  but one very tall row will be moved whole to the next page and can leave a
  large gap. Split the content: keep the first part in the labelled row and put
  the rest in a `\RowCont{...}` immediately after, which repeats the shaded label
  cell empty. `sample-syllabus.tex` does this for the long §7 *Writing* policy.
* **Use `latexmk`.** `.latexmkrc` ships beside the sources, so plain
  `latexmk yourfile.tex` picks XeLaTeX, runs in nonstop mode and reruns until
  the page numbers, hyperlinks and long-table page breaks settle. `latexmk -c`
  clears the auxiliary files, `latexmk -C` the PDF too. Running `xelatex` by
  hand still works — twice, since the first pass gets those things wrong.
* **Course facts go in `\SyllabusSetup`, not in the tables.** The course number,
  title, term, director and office hours are each written once and typeset by
  `\CourseIdentification` and `\CourseDirectorTable`; changing a term means
  editing one line, not three tables.
* **Adding or removing rows is one line each.** Instructors: one
  `\Instructor{name}{office}{email}` per person in §3b. Assessments: one
  `\ARow{component}{points}{percent}` per graded item, then update `\ATotal`.
  Schedule: one `\Lesson*{…}{…}{…}` per lesson — the numbering follows. Delete
  a row by deleting its line.
* **`\Row` means different things in different tables** — it is an alias for
  `\MRow`, `\ARow` and `\Lesson` inside the Materials, Assessment and Schedule
  environments. Prefer the specific name so the argument count is obvious.
* **The starred row commands are the numbering ones.** `\MRow*` and `\Lesson*`
  drop the number argument and take it from the row's position; the unstarred
  forms still mean exactly what they always did, including `\Lesson{}{}{}{}`
  for a blank schedule row.
* **A blank line inside a value cell starts a new paragraph** — that is how the
  multi-paragraph §7 policy cells are written. Emphasis inside cells is ordinary
  LaTeX: `\textbf{...}`, `\itshape`, `\uline{...}` for a Word-style underline.
* **Escape LaTeX's special characters**: `\%`, `\&`, `\#`, `\_`, `\$`. Accented
  and non-ASCII characters (á, ñ, ¡, —) can be typed directly. A straight `"`
  becomes a curly quote — use `\textquotedbl` for a straight one, as the
  placeholders in `template.tex` do.

## Fidelity

The output was verified page by page against Microsoft Word's own rendering of
the official template: glyph positions, line breaks, table grids and page breaks
agree to roughly 1pt. `template.pdf` and `sample-syllabus.pdf` in this folder are
that verified output — compare against them if you change anything structural.
Occasional `Overfull \hbox` warnings of a few points are expected: line breaking
deliberately follows Word's greedy rule rather than TeX's.

## Troubleshooting

**Fonts not found.** Warnings such as `Franklin Gothic Book not found; using TeX
Gyre Heros` or `Aptos not found` mean neither a system copy nor `fonts/` was
available: install Microsoft Office, or put the three .ttf files back in
`fonts/`. `fonts/` is resolved relative to the directory you *run* `xelatex` in,
not to the .tex file — build from inside the syllabus folder. `Times New Roman
not found` means the system font is missing; on Linux install the Microsoft core
fonts, otherwise output falls back to TeX Gyre Termes and line breaks will drift
from Word's.

**`pdflatex` errors.** Messages like `Fatal Package fontspec Error: The fontspec
package requires XeTeX or LuaTeX`, or `LaTeX Error: XeTeX is required`, mean the
wrong engine. Use `xelatex`; in an editor set the build profile to XeLaTeX, in
Overleaf set Menu → Compiler → XeLaTeX.

**No seal on page 1.** `dow-seal.png` must sit next to the .tex file (again,
relative to the build directory); a missing seal file is skipped silently rather
than raising an error. To keep it elsewhere, pass the path:
`\SyllabusSeal{images/dow-seal.png}`.

**A table row jumped to the next page too early.** Increase
`\SyllabusTableFitSlack` by a point, or split the row with `\RowCont`.

**`Undefined control sequence` for `\FillIn`.** That macro is defined at the top
of `template.tex`, not by the package — keep its definition while placeholders
remain, or remove the leftover `\FillIn` calls.

**`Package template.tex Warning: N placeholder fields still contain [FILL-IN]
text`.** Not an error: `template.tex` counts its own `\FillIn` placeholders and
reports how many are left to replace. It stops once the last one is gone.

**A rule is missing or doubled.** Rules are automatic: a section heading draws
the previous section's, `\NotForPARelease` draws the one above it, and
`\VersionStamp` (or the end of the document) draws the last one. A
hand-written `\SyllabusRule` satisfies the pending one rather than adding to
it, so mixing the two is safe — but `\SyllabusRule` *twice* in a row really
does draw two rules.

**`Package keyval Error: <name> undefined`.** A misspelt `\SyllabusSetup` key.
The valid ones are listed under *Course metadata*; note that `office-hours` and
`email-link` carry hyphens, and that every value should be wrapped in braces.
