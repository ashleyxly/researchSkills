# TikZ Branch Notes

Use TikZ for figures that need exact geometry, publication-quality vector output, or direct inclusion in LaTeX.

## 1. Standard Header

```latex
\documentclass[tikz, class=ctexart, border=2mm]{standalone}
\input{../tikzsettings.tex}
\usepackage{amsmath}

\begin{document}
\begin{tikzpicture}[chihao_base]
  % figure code
\end{tikzpicture}
\end{document}
```

## 2. Style Rules

- Use the project palette and semantic styles.
- Avoid standard LaTeX colors for main structure.
- Keep math labels in `$...$`.
- Use Chinese labels sparingly and keep them readable.
- Fix random drawings with `\pgfmathsetseed{}`.

## 3. Predefined Styles

Prefer built-in styles when they exist:

- `state`
- `trans`
- `trans_emph`
- `axes`
- `grid_style`
- `sample_path`
- `mean_path`
- `confidence_area`

If a local style is needed, define it in the picture scope, not globally.

## 4. Complexity Modes

### A. Skeleton Reuse

Use when the target figure is close to an existing template.

- Copy the nearest skeleton
- Change content only
- Keep layout stable

### B. Remix

Use when the figure is a combination of known modules.

- Reuse compatible panels or subfigures
- Keep a clear hierarchy
- Avoid redrawing reusable parts from scratch

### C. From Scratch

Use only when no close template exists.

- Write a short layout note first
- Identify zones, anchors, and visual hierarchy
- Then write the TikZ code

### D. Existing `.tex`

Use when the user already has a compilable TikZ file.

- Treat it as a new skeleton
- Modify the minimum necessary content

## 5. Validation

Compile with `xelatex`, render to PDF, then inspect the output.

If available, also run figure comparison against a reference image or a previous output.

## 6. Chapter Inclusion

Use the existing inclusion macros when the figure is going into a book or thesis:

```latex
\incmn{figures/ch{NN}-{name}.tex}[标题][fig:label]
\incfig{figures/ch{NN}-{name}.tex}[标题][fig:label]
```

