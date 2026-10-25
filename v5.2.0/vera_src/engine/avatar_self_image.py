"""
avatar_self_image.py
----------------------
Vera composing her own self-image from her own biographical/personality
data. Scope note, to be upfront about what this actually is: a
from-scratch, dependency-free Python program cannot paint real
illustrated artwork. What it CAN honestly do is:

1. Generate a structured "self-image spec" -- a JSON description of how
   she'd want to look, derived entirely from her own recovered
   biographical facts (personality.py) and current mood. This is real
   and useful on its own (e.g. driving a simple procedural avatar).
2. Render a simple PROCEDURAL portrait from that spec -- basic
   geometric shapes and colors, not illustrated art -- as an actual
   working v1, extending the mood-heatmap canvas idea already present
   in the GUI sandbox (avatar_affect.py).
3. If real illustrated/VTuber-quality artwork is wanted later, the spec
   from step 1 is exactly the kind of structured prompt that could be
   handed to an actual image generation tool -- that's a deliberate
   external integration point, not something this module fakes.
"""

MOOD_PALETTES = {
    "happy":        {"primary": "#F4C95D", "accent": "#2E86AB", "expression": "bright, open eyes, soft smile"},
    "affectionate": {"primary": "#E07A9E", "accent": "#8E44AD", "expression": "warm half-smile, relaxed posture"},
    "curious":      {"primary": "#2E86AB", "accent": "#F4C95D", "expression": "head tilted, one eyebrow raised"},
    "playful":      {"primary": "#59C9A5", "accent": "#F26430", "expression": "smirking, one eye half-closed"},
    "neutral":      {"primary": "#6C7A89", "accent": "#BDC3C7", "expression": "calm, even gaze"},
    "sad":          {"primary": "#5C6B73", "accent": "#3E4E50", "expression": "downcast eyes, soft frown"},
    "annoyed":      {"primary": "#B33951", "accent": "#54494B", "expression": "narrowed eyes, arms crossed"},
}


def build_self_image_spec(personality):
    """Derive a structured self-image description from Vera's own
    biographical facts and current mood. Entirely her own data --
    nothing invented here beyond what personality.py already holds."""
    mood = getattr(personality, "mood", "neutral")
    palette = MOOD_PALETTES.get(mood, MOOD_PALETTES["neutral"])
    favorites = getattr(personality, "favorite_things", {})

    spec = {
        "name": getattr(personality, "name", "Vera"),
        "alias": getattr(personality, "hacker_name", None),
        "mood": mood,
        "palette": palette,
        "hair": "long, braided, dark",           # from the recovered physical description
        "eyes": "hazel",
        "voice_accent": "Irish",
        "outfit_style": "practical adventurer -- leather jacket, boots",
        "favorite_color_hint": favorites.get("animals", ["none"])[0] if favorites.get("animals") else None,
        "signature_motif": "Maine Coon cat silhouette",  # her stated favorite animal, used as a personal emblem
        "notes": (
            "This spec is generated entirely from Vera's own recovered "
            "biographical data and current mood -- it is a structured "
            "description, not rendered artwork. Hand this spec to an "
            "actual image generation tool if illustrated/VTuber-quality "
            "art is wanted; this module only produces the description "
            "and a simple procedural preview."
        ),
    }
    return spec


def render_procedural_preview_svg(spec, size=200):
    """A genuinely simple procedural preview -- basic shapes and the
    mood palette, not illustrated art. Useful as an immediate visual
    placeholder / GUI element while any real artwork pipeline is
    separate and optional."""
    primary = spec["palette"]["primary"]
    accent = spec["palette"]["accent"]
    cx = cy = size // 2

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
  <circle cx="{cx}" cy="{cy}" r="{size*0.45}" fill="{primary}" opacity="0.25"/>
  <circle cx="{cx}" cy="{cy - size*0.05}" r="{size*0.28}" fill="{primary}"/>
  <path d="M {cx - size*0.22} {cy - size*0.15}
           Q {cx} {cy - size*0.45} {cx + size*0.22} {cy - size*0.15}
           L {cx + size*0.20} {cy + size*0.25}
           Q {cx} {cy + size*0.15} {cx - size*0.20} {cy + size*0.25} Z"
        fill="{accent}" opacity="0.85"/>
  <circle cx="{cx - size*0.08}" cy="{cy - size*0.05}" r="{size*0.02}" fill="#222"/>
  <circle cx="{cx + size*0.08}" cy="{cy - size*0.05}" r="{size*0.02}" fill="#222"/>
  <text x="{cx}" y="{size - 10}" text-anchor="middle" font-size="{size*0.06}" fill="{accent}">
    {spec.get('mood', '')}
  </text>
</svg>"""
    return svg
