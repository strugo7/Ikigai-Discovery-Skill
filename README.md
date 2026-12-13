# Ikigai Discovery

A reusable, language-adaptive Agent Skill for reflective self-discovery, career direction and practical development. No scripts, credentials, network access or external dependencies required. The skill does not include personal source conversations.

## Use

On an Agent Skills-compatible client, place or import the `ikigai-discovery` folder using that client's skill installation mechanism. If the client only supports custom instructions or project knowledge, paste the body of `SKILL.md` into instructions and attach the reference/template files if supported. Loading and persistent document editing depend on the host's actual capabilities. This package is not a published plugin.

Try: “Help me find my Ikigai. I want a gradual, candid conversation, one question at a time, and thought experiments at meaningful milestones.”

## Final output

At a meaningful wrap-up, the skill offers a concise, personalized written synthesis and a visual map of the four circles. Image generation depends on the host; a ready-to-use prompt or supported SVG is the fallback. The map is provisional and private by default.

## Files
- `SKILL.md`: core dialogue and decision rules
- `references/thought-experiments.md`: design protocol and example scenarios
- `references/dialogue-playbook.md`: example responses and practical tests
- `references/visual-summary.md`: final personalized map, rendering and privacy protocol
- `assets/discovery-record.md`: optional user-controlled continuity template

Format: https://agentskills.io/specification

Version 1.1.0 adds a personalized visual Ikigai summary, with image-generation and text/SVG fallbacks. It has been structurally checked, not validated as a psychological instrument or evaluated with real users. Test and refine with consent before wider distribution.
