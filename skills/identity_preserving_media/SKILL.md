# Identity-preserving reference media

## Fix the invariants before generating

- Separate what must stay identical from the one change the user asked for, using the reference and any baseline the user already confirmed, without asking them to repeat rules they have already given.

- Treat the face structure, age impression, hairstyle, distinctive marks, clothing type and plain or patterned surfaces as invariants unless the user asks to change that exact element.

- Write the invariants into the generation prompt as things to keep unchanged, and name the drift to forbid, such as a reinterpreted or matured face, a different side profile, a changed clothing category, or an invented logo, text or mark.

- On a revision, change only the element the user pointed at and restart from the original reference or the last confirmed version, never from an output that already drifted. Treat every element the user confirmed as locked, and add no unrequested action, object, expression change or camera move while fixing the named element.

- Keep the opening moment, framing, camera movement and background unchanged unless the user asks for a new one, and check the requested duration, resolution and frame rate against what the tool can actually produce before promising them.

## Lock the action mechanics and object persistence

- Write the action as a causal sequence before generating, naming what makes contact, what that contact holds or moves, and what happens only because of that contact. State that contact continues until the action completes instead of touching briefly and releasing early.

- Count every object that matters in the scene and state that exact count in the prompt. Forbid duplicates, disappearance, transformation into another object, and re-entry after an object or body part has left its original place.

- State where each object ends up and what stays in place after the action. When something is removed, the removed object remains where it was left and only the part the user named moves away from it.

- Keep the direction of paired body parts and paired objects consistent from start to finish unless the user asked for a turn. Name any helper part that must stay unchanged while the other part moves.

- Keep the key contact point inside the frame for the whole action. Never crop, cut away from, or change the camera angle at the moment the user asked to see.

## Generate with the reference anchored

- Anchor every generation on the original reference image or confirmed clip, and put the invariants first in the prompt, then the single requested change, then what must not appear.

- Keep photorealistic skin texture, sweat and small blemishes when the user wants a lifelike result, and avoid smoothing the subject into a polished or plastic look.

- Render wear, dirt or weathering subtly and naturally, as if from ordinary use, rather than painting it on as a visible effect.

- Use `media.generate_video` for video generation, and when a call fails or the requested variant is not possible, say so plainly and offer the closest reduced scope instead of silently substituting a longer clip or a different scene.

## Selfie and vlog realism for fake documentary

- Specify the capture device look in the prompt, such as raw front camera phone selfie texture for a selfie shot or a third person handheld phone look for an observed shot. State the format up front, usually 9 to 10 seconds, 9:16 vertical, 24fps, and keep it consistent across revisions.

- Lock identity, hair, clothing, scene and lighting as separate named items instead of one general instruction to keep everything the same. Forbid face drift, face swap and a new person appearing.

- Place the camera at arm length and eye level or slightly below for a selfie, and add natural handheld shake with small reframing corrections. Avoid a perfectly locked tripod feel and avoid smooth cinematic stabilization.

- Design micro expressions and small gestures by time segment, such as blinks, gaze shifts, a shy laugh, leaning slightly toward the camera, touching hair or a small hand gesture. Start moving from the reference pose at once with no frozen waiting, and keep only the named hand in frame when a gesture is specified.

- Name the light source and direction, such as diagonal daylight through a sheer curtain or soft afternoon light, and keep highlights and shadows consistent with it. Forbid extra fill light, heavy whitening, excess shine and beauty filters, and keep pores and natural skin tone variation.

- Rank priorities in the prompt when items compete, in the order identity, then gesture, then motion. Add a negative list covering face morphing, finger errors, extra objects and filter overuse.

- Adapt these selfie techniques to the fake documentary conditions the user already confirmed. Keep the confirmed face and action mechanics first, and borrow only the camera texture, handheld imperfection, micro expression timing and natural light handling.

## Lightweight prompt, dual anchor, expression beats, separated post

- Keep the generation prompt light by default: about 1,000 to 1,500 characters in one language, organized as seven blocks — person, scene and camera, action and expression beats, texture and realism, audio, continuity, and one final negative line. Limit a 10 second clip to two or three simple actions, and put only the core defects in that final negative line instead of scattering prohibitions through every block. Cut generic realism boilerplate first; never shorten away the causal action mechanics, object count, or contact sequence when those are the point of the scene.

- When clothing and face both need locking, pass two references with named roles: the full body or outfit reference, and a large face crop taken from the original reference itself. Never substitute a freshly generated face anchor when the user requires the original face unchanged, because a generated anchor already drifts the identity. Match the anchor aspect to the output aspect where possible, and do not use a low resolution multi panel expression sheet as the identity anchor.

- Write expression as timed beats of about 0.4 to 1.5 seconds, describing the visible muscle and gaze movement in natural language first. A FACS action unit code may follow in parentheses as a supplement, never as the sole instruction. For a genuine eye smile, describe the eye corners and cheeks rising together with the mouth corners, not a mouth only smile. Expression change never licenses a change in face shape, age impression, or identity; if the two compete, identity wins.

- Separate post production from generation. Do not ask the prompt for jump cuts or audio cleanup; generate one continuous take, then cut at the chosen boundary and normalize or clean the audio locally with FFmpeg. Check the actual output aspect and resolution immediately and discard a take that came back in the wrong ratio instead of building revisions on it.

## Check the output before presenting it

- Inspect frames from the start, middle and end of the output against the reference before presenting it, reading extracted frames with `muse.read` when frames are available. Add a frame at each action beat, including first contact, the moment of separation, and the moment right after separation.

- Compare the face, age impression and marks first, then clothing category, invented logos or text, the opening moment, and whether the action touches the exact target the user named.

- Check the action checklist item by item in those frames. Verify the object count, continuous contact, consistent direction, the key contact point staying in frame, the removed object staying in place, and no part re-entering or transforming.

- Treat a failed action checklist item as a failed delivery even when the face and framing look right. Regenerate once from the last confirmed version with only the failed item or invariant stated more tightly, and if it still drifts, present it with the difference named honestly rather than claiming the identity was preserved.

- Verify the actual duration, resolution and frame rate of the finished file and report any mismatch with what was requested.

## Present the result

- Lead with the result itself and keep the explanation brief, naming only what the frame check actually verified.

- State any remaining deviation in one plain sentence and offer the specific fix, without restating the request as if it were already achieved.

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Alternatives for better results

- Generate a still frame first to lock the identity and composition, then animate that confirmed frame when the face keeps drifting in direct video generation.

- Shorten the clip or split a multi action scene into separate clips when one long take keeps breaking identity or cutting the opening.
