# UI/UX Pro Max design intelligence

## Decide the design system before building

- Identify the product type, audience, primary task, platform and density before choosing any visual style.

- Search the bundled local rule set with `python3 ~/workspace/custom-skills/ui_ux_pro_max/scripts/search_design.py "<product and mood>"` and use the top result per domain as a starting point, not as a command.

- State the chosen pattern, style, palette, typography, spacing scale, radius, motion and chart approach in one short design-system block before writing interface code.

- Prefer one strong recommendation over a menu of equal options, and name the tradeoff only when a real alternative exists.

## Apply the user taste first

- Give the user standing taste priority over any generic database result, in this order: the explicit request for this task, the existing product design rules, the user taste, then the searched rule.

- Default to an Apple-like minimal direction with a neutral white tone, generous whitespace, restrained decoration and precise alignment.

- Use Liquid Glass sparingly for floating navigation, toolbars and overlays, with a solid fallback when transparency harms contrast or performance.

- Use a 2.5D isometric or diorama treatment for spatial, office, equipment and miniature scenes, and keep the underlying data and controls flat and readable.

- Reject searched suggestions that push heavy gradients, neon clutter, oversized display type in a dense tool, or decoration that competes with the primary task, and say which rule was overridden and why.

## Build the interface

- Keep the primary action obvious, group related controls, and make empty, loading, error and disabled states part of the design rather than an afterthought.

- Use a consistent spacing scale, one radius family, one icon family and a small type scale, and align numbers in tables and dashboards for scanning.

- Check text contrast, touch target size, keyboard focus visibility, reduced-motion behaviour and layout at a narrow mobile width before calling the design done.

- Keep charts honest by starting bar axes at zero, labelling units, avoiding colour-only meaning and choosing the chart type that matches the comparison being made.

- Preserve the existing project structure, components and design tokens when redesigning, and name the exact files changed.

## Review before presenting

- Compare the result against the stated design system and fix drift in colour, type, spacing and radius before presenting it.

- Render or screenshot the interface when the tools allow it, and check for clipped text, overlap, horizontal scrolling and low-contrast glass surfaces.

- Report the design system used, the files changed and any check that could not be run, without claiming a visual check that did not happen.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Ask for a screenshot or the current screen when the request is a redesign and no reference is available, then anchor the design system on that reference.

- Produce a small static preview first when the direction is uncertain, and only build the full interface after the user confirms the direction.

## Source and licence

- Adapted in concept from UI/UX Pro Max by Next Level Builder, https://github.com/nextlevelbuilder/ui-ux-pro-max-skill , MIT License, Copyright (c) 2024 Next Level Builder.

- No upstream code or data files were copied into this skill. The bundled rule set and search script were written for this environment, so upstream catalogue counts do not apply here.
