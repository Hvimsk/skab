# Working on skab

Read `HANDOFF.md` before changing the design, then the current parameter file
and the relevant decision notes. The latest user messages override these notes.

- Communicate in Danish unless the user switches language.
- Preserve the accepted layout, door count, entrance orientation and bicycle
  measurements. Distinguish user measurements from illustrative geometry.
- Latest full-cabinet geometry is v0.11. construction_v12 is an isolated
  frame/back-panel detail; it is not integrated with the bicycle. User has
  confirmed solid brick and a 40–50 mm plinth with plastic packers underneath. Do not
  treat the old double-sided boxes or floor-raising sequence as binding.
- Latest correction after construction_v12: remove the visible front post,
  investigate slimmer rear battens and conceal rear joints with the back panel.
  See docs/rear-fixings-refinement.md; this is not yet drawn or load-checked.
- Never shrink a bicycle or omit a collision merely to make a render fit.
- Use actual CAD geometry for technical renders. Keep revisions reproducible.
- Update HANDOFF.md and README when decisions change. Record unresolved
  details honestly; do not label a concept as fabrication-ready.
- User has authorised work in Hvimsk/skab. Preserve history and use normal
  commits; do not overwrite unrelated work or force-push.
