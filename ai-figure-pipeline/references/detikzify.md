# DeTikZify Branch Notes

Use this branch when the user provides a scientific image, screenshot, or hand-drawn sketch and wants TikZ output that preserves semantics.

## 1. Goal

Reconstruct the figure as TikZ, not as a bitmap.

The priority is semantic fidelity:

- topology
- arrows and connections
- axes and scales
- text labels
- spacing and grouping

## 2. Workflow

1. Identify the figure class
2. Extract primitives
3. Map primitives to TikZ nodes, edges, and geometry
4. Render the result
5. Compare against the source
6. Refine until structure matches

## 3. What To Preserve

- Relative geometry
- Directionality
- Annotations
- Axis ranges and tick placement
- Series order
- Grouping and layering

## 4. What Not To Do

- Do not redraw the figure as a loose artistic interpretation
- Do not ignore missing labels without checking context
- Do not substitute a bitmap output when the target is TikZ

## 5. Prompt Guidance

When asking a model or tool to help, say:

- output TikZ only
- preserve semantics over decoration
- treat the input image as the source of truth
- refine iteratively if the first pass misses labels or structure

## 6. When To Ask The User

Ask for extra context if:

- the caption is missing
- labels are unreadable
- the figure contains ambiguous axes or symbols
- a cropped image removes essential context

