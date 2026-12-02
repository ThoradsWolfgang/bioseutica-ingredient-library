"""SVG illustration system for Egg White Science.

Line icons share a 48x48 grid, a 2px stroke and round caps. Colours come from CSS custom
properties so the same artwork works on light and dark sections.
"""
import math

# ------------------------------------------------------------------ icons
_ICON_PATHS = {
    "beer": '<path d="M13 15h18v22a4 4 0 0 1-4 4H17a4 4 0 0 1-4-4z"/><path d="M31 20h3a4 4 0 0 1 4 4v5a4 4 0 0 1-4 4h-3"/><path class="f" d="M13 15c0-4 3-6 6-5 1-3 6-4 8-1 3-1 5 2 4 6z"/><path d="M18 22v12M23 22v12M28 22v12"/>',
    "wine": '<path d="M16 7h16c1 9-1 17-8 18-7-1-9-9-8-18z"/><path class="f" d="M16.4 13h15.2c-.2 6-2.6 10-7.6 10.6-5-.6-7.4-4.6-7.6-10.6z"/><path d="M24 25v13M17 41h14"/>',
    "cheese": '<path d="M6 30l22-17 14 9v14H6z"/><path d="M6 30h36"/><circle class="f" cx="15" cy="34" r="2.5"/><circle class="f" cx="28" cy="27" r="2"/><circle class="f" cx="35" cy="33" r="2.6"/><circle class="f" cx="24" cy="36" r="1.6"/>',
    "food": '<path d="M10 22h28a14 14 0 0 1-28 0z"/><path d="M8 22h32"/><path class="f" d="M18 16c0-3 2-5 6-6-1 3 0 5-2 7"/><path d="M27 17c1-3 4-4 7-4-1 3-3 4-5 5"/>',
    "animal": '<path d="M14 30c0-8 6-15 14-15 3 0 5 1 7 3l4-1-2 4c1 2 1 4 1 6 0 8-7 12-14 12s-10-4-10-9z"/><path class="f" d="M33 13c1-2 3-3 4-2 0-2 2-3 3-2-1 2-3 4-5 5"/><circle cx="33" cy="21" r="1.2" class="f"/><path d="M19 40l-1 4M27 41l1 3"/><path d="M14 30c3 1 6 1 9-2"/>',
    "brain": '<path d="M24 11c-3-3-9-2-10 3-4 0-6 4-5 7-3 2-3 7 0 9 0 4 4 7 8 6 2 3 5 3 7 1z"/><path d="M24 11c3-3 9-2 10 3 4 0 6 4 5 7 3 2 3 7 0 9 0 4-4 7-8 6-2 3-5 3-7 1z"/><path d="M24 11v26"/><circle class="f" cx="31" cy="22" r="2.4"/><circle class="f" cx="17" cy="27" r="2"/>',
    "cells": '<circle cx="24" cy="24" r="16"/><circle class="f" cx="18" cy="20" r="4"/><circle class="f" cx="29" cy="18" r="3"/><circle class="f" cx="27" cy="29" r="4.5"/><circle class="f" cx="17" cy="31" r="2.6"/>',
    "assay": '<rect x="7" y="13" width="34" height="22" rx="3"/><circle cx="14" cy="20" r="2.5"/><circle class="f" cx="21" cy="20" r="2.5"/><circle cx="28" cy="20" r="2.5"/><circle class="f" cx="35" cy="20" r="2.5"/><circle class="f" cx="14" cy="28" r="2.5"/><circle cx="21" cy="28" r="2.5"/><circle class="f" cx="28" cy="28" r="2.5"/><circle cx="35" cy="28" r="2.5"/>',
    "pharma": '<rect x="16" y="8" width="16" height="6" rx="1.5"/><path d="M17 14h14v22a5 5 0 0 1-5 5h-4a5 5 0 0 1-5-5z"/><path class="f" d="M17 24h14v12a5 5 0 0 1-5 5h-4a5 5 0 0 1-5-5z"/><path d="M21 19h6"/>',
    "care": '<path d="M19 6h10v5H19z"/><path d="M17 11h14v6l3 4v17a4 4 0 0 1-4 4H18a4 4 0 0 1-4-4V21l3-4z"/><path class="f" d="M14 27h20v11a4 4 0 0 1-4 4H18a4 4 0 0 1-4-4z"/>',
    "capsule": '<rect x="9" y="17" width="30" height="14" rx="7" transform="rotate(-35 24 24)"/><path class="f" d="M24 24l-8.6 6.1a7 7 0 0 1-8-11.5l8-5.6z" transform="translate(1 1)"/>',
    "lysozyme": '<path d="M12 30c-4-7 0-17 9-19 6-1 11 1 14 6 3 6 1 13-5 16-4 2-6 0-8 2-3 3-8 1-10-5z"/><path d="M20 21c3 2 6 2 9 0"/><path class="f" d="M20 21c3 4 6 4 9 0-3 2-6 2-9 0z"/><circle cx="17" cy="28" r="1.2" class="f"/>',
    "iron": '<circle cx="24" cy="24" r="15"/><path d="M24 9v30M9 24h30"/><circle class="f" cx="24" cy="24" r="5"/>',
    "enzyme": '<path d="M8 28h10l4-8 4 8h14"/><path d="M8 28l4 6h24l4-6"/><circle class="f" cx="22" cy="17" r="3"/><path d="M20 39l-3 3M28 39l3 3"/>',
    "egg": '<path d="M24 6c-8 0-14 12-14 21a14 14 0 0 0 28 0c0-9-6-21-14-21z"/><circle class="f" cx="24" cy="28" r="6.5"/>',
    "history": '<circle cx="24" cy="24" r="16"/><path d="M24 14v10l7 4"/><path class="f" d="M24 24l7 4" /><circle class="f" cx="24" cy="24" r="2"/>',
}


def icon(key, size=48, label=None):
    body = _ICON_PATHS[key]
    aria = f'role="img" aria-label="{label}"' if label else 'aria-hidden="true"'
    return (f'<svg class="icon" viewBox="0 0 48 48" width="{size}" height="{size}" {aria} '
            f'fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{body}</svg>')


# ------------------------------------------------------------------ egg ring chart
def egg_chart(fractions, size=440, dark=True, animate=True):
    """An egg outline with a ring chart of egg-white protein shares around a yolk."""
    w, h = 400, 470
    cx, cy, r = 200, 270, 118
    circ = 2 * math.pi * r
    segs, offset = [], 0.0
    gap = 3.2
    tones = {
        "ovalbumin": "var(--f-ovalbumin)", "ovotransferrin": "var(--f-ovotransferrin)",
        "ovomucoid": "var(--f-ovomucoid)", "lysozyme": "var(--f-lysozyme)",
        "avidin": "var(--f-avidin)", "other": "var(--f-other)",
    }
    labels = []
    for i, f in enumerate(fractions):
        share = max(f["pct"], 1.2)  # avidin enlarged so it is visible
        length = share / 100.0 * circ
        dash = max(length - gap, 1.5)
        segs.append(
            f'<circle class="seg seg-{f["key"]}" data-seg="{f["key"]}" cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{tones[f["key"]]}" '
            f'stroke-width="46" stroke-dasharray="{dash:.2f} {circ:.2f}" stroke-dashoffset="{-offset:.2f}" '
            f'transform="rotate(-90 {cx} {cy})" style="--d:{i * 0.12:.2f}s"/>')
        mid = (offset + length / 2) / circ * 2 * math.pi - math.pi / 2
        if f["pct"] >= 10:
            lx, ly = cx + (r) * math.cos(mid), cy + (r) * math.sin(mid)
            labels.append(f'<text x="{lx:.1f}" y="{ly + 5:.1f}" text-anchor="middle" class="ring-label">{f["pct_label"]}</text>')
        offset += length
    egg_path = "M200 18 C 92 18 30 190 30 300 C 30 398 106 456 200 456 C 294 456 370 398 370 300 C 370 190 308 18 200 18 Z"
    cls = "eggchart dark" if dark else "eggchart"
    if animate:
        cls += " animate"
    return f'''<svg class="{cls}" viewBox="0 0 {w} {h}" width="{size}" role="img" aria-labelledby="egg-t egg-d">
<title id="egg-t">Protein composition of hen egg white</title>
<desc id="egg-d">{"; ".join(f'{f["name"]} about {f["pct_label"]}' for f in fractions)}. Avidin is enlarged so it is visible.</desc>
<path d="{egg_path}" class="shell"/>
{''.join(segs)}
<circle cx="{cx}" cy="{cy}" r="72" class="yolk"/>
<text x="{cx}" y="{cy - 6}" text-anchor="middle" class="yolk-t1">Egg-white</text>
<text x="{cx}" y="{cy + 18}" text-anchor="middle" class="yolk-t2">protein</text>
{''.join(labels)}
</svg>'''


# ------------------------------------------------------------------ diagrams
def _chain(x, y, n, cut_at=None):
    """Alternating NAG / NAM sugars along a peptidoglycan strand."""
    out = []
    for i in range(n):
        px = x + i * 22
        if i:
            if cut_at == i:
                out.append(f'<path d="M{px - 15} {y - 6}l6 12" class="cut"/>')
            else:
                out.append(f'<path d="M{px - 15} {y}h8" class="bond"/>')
        cls = "nam" if i % 2 else "nag"
        out.append(f'<rect x="{px - 7}" y="{y - 7}" width="14" height="14" rx="4" class="{cls}"/>')
    return "".join(out)


def mechanism():
    p1 = f'''<g class="mstep" data-s="1" transform="translate(20 20)">
  <rect x="10" y="40" width="230" height="130" rx="65" class="cell"/>
  {_chain(40, 40, 9)}{_chain(40, 170, 9)}
  <path d="M51 47v20M95 47v20M139 47v20M183 47v20M51 163v-20M95 163v-20M139 163v-20M183 163v-20" class="xlink"/>
  <circle cx="125" cy="105" r="22" class="dna"/>
</g>'''
    p2 = f'''<g class="mstep" data-s="2" transform="translate(320 20)">
  <rect x="10" y="40" width="230" height="130" rx="65" class="cell"/>
  {_chain(40, 40, 9, cut_at=4)}{_chain(40, 170, 9)}
  <path d="M51 47v20M139 47v20M183 47v20M51 163v-20M95 163v-20M139 163v-20M183 163v-20" class="xlink"/>
  <g class="enz-g"><path d="M96 -2c-14 0-24 10-24 22 0 7 4 12 9 15l6-10c4 5 9 6 14 2l5 9c8-3 13-10 13-17 0-12-10-21-23-21z" class="enz"/></g>
  <text x="138" y="12" class="lbl">lysozyme</text>
  <circle cx="125" cy="105" r="22" class="dna"/>
</g>'''
    p3 = f'''<g class="mstep" data-s="3" transform="translate(620 20)">
  <path d="M75 40h75c36 0 65 29 65 65s-29 65-65 65H75c-36 0-65-29-65-65 0-20 9-38 23-50" class="cell"/>
  <path d="M33 55l12-14" class="cut"/>
  <circle cx="125" cy="105" r="22" class="dna"/>
  <g class="spill-g"><circle cx="30" cy="30" r="5" class="spill"/><circle cx="12" cy="52" r="4" class="spill"/><circle cx="48" cy="14" r="3.5" class="spill"/><circle cx="6" cy="20" r="3" class="spill"/></g>
</g>'''
    cap = '''<g class="caps">
  <text class="mcap" data-s="1" x="145" y="228" text-anchor="middle"><tspan class="n">1</tspan> An intact cell wall</text>
  <text class="mcap" data-s="2" x="445" y="228" text-anchor="middle"><tspan class="n">2</tspan> Lysozyme cuts the chain</text>
  <text class="mcap" data-s="3" x="745" y="228" text-anchor="middle"><tspan class="n">3</tspan> The wall bursts</text>
</g>'''
    legend = '''<g class="legend-g" transform="translate(250 266)">
  <rect x="0" y="-10" width="14" height="14" rx="4" class="nag"/><text x="22" y="2">NAG sugar</text>
  <rect x="120" y="-10" width="14" height="14" rx="4" class="nam"/><text x="142" y="2">NAM sugar</text>
  <path d="M245 -3h20" class="xlink"/><text x="272" y="2">peptide cross-link</text>
</g>'''
    return f'''<figure class="diagram mech" data-step="0"><div class="mech-controls" hidden><button type="button" class="btn small play" data-play>Play the reaction</button><span class="mech-steps" role="group" aria-label="Steps"><button type="button" data-go="1" aria-pressed="false">1</button><button type="button" data-go="2" aria-pressed="false">2</button><button type="button" data-go="3" aria-pressed="false">3</button></span></div><svg viewBox="0 0 900 280" role="img" aria-labelledby="mech-t">
<title id="mech-t">How lysozyme kills a Gram-positive bacterium: it cuts the bond between NAM and NAG sugars in peptidoglycan, the wall weakens, and the cell bursts.</title>
{p1}{p2}{p3}{cap}{legend}</svg>
<figcaption>Lysozyme (muramidase) hydrolyses the bond between N-acetylmuramic acid (NAM) and N-acetylglucosamine (NAG) in the peptidoglycan wall of Gram-positive bacteria.</figcaption></figure>'''


def trp():
    import random
    rnd = random.Random(7)

    def row(y, trp_n, lnaa_n, passed_trp, passed_lnaa, label):
        dots = []
        for _ in range(lnaa_n):
            dots.append(f'<circle cx="{rnd.uniform(40, 270):.0f}" cy="{rnd.uniform(y + 18, y + 102):.0f}" r="7" class="lnaa"/>')
        for _ in range(trp_n):
            dots.append(f'<circle cx="{rnd.uniform(40, 270):.0f}" cy="{rnd.uniform(y + 18, y + 102):.0f}" r="7" class="trpd"/>')
        for i in range(passed_lnaa):
            dots.append(f'<circle cx="{470 + (i % 5) * 26}" cy="{y + 40 + (i // 5) * 26}" r="7" class="lnaa"/>')
        for i in range(passed_trp):
            dots.append(f'<circle cx="{470 + (i % 5) * 26}" cy="{y + 92 - (i // 5) * 26}" r="7" class="trpd"/>')
        return f'''<g>
<text x="20" y="{y + 6}" class="rowlbl">{label}</text>
<rect x="20" y="{y + 12}" width="270" height="96" rx="14" class="blood"/>
<rect x="330" y="{y + 12}" width="40" height="96" rx="8" class="bbb"/>
<path d="M300 {y + 60}h96" class="arrow" marker-end="url(#ah)"/>
<rect x="440" y="{y + 12}" width="170" height="96" rx="14" class="brain"/>
{''.join(dots)}</g>'''
    return f'''<figure class="diagram"><svg viewBox="0 0 640 330" role="img" aria-labelledby="trp-t">
<title id="trp-t">Tryptophan competes with other large neutral amino acids for transport into the brain. A higher Trp:LNAA ratio lets more tryptophan through.</title>
<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0l10 5-10 5z" class="ahead"/></marker></defs>
<text x="155" y="18" text-anchor="middle" class="col">Blood</text><text x="350" y="18" text-anchor="middle" class="col">Barrier</text><text x="525" y="18" text-anchor="middle" class="col">Brain</text>
{row(34, 2, 16, 1, 6, "Typical dietary protein")}
{row(190, 6, 10, 4, 4, "Higher Trp:LNAA ratio")}
<g class="legend-g" transform="translate(170 318)"><circle cx="0" cy="-4" r="7" class="trpd"/><text x="14" y="1">tryptophan</text><circle cx="140" cy="-4" r="7" class="lnaa"/><text x="154" y="1">competing amino acids</text></g>
</svg><figcaption>Illustrative only, not to scale. One transporter carries tryptophan and its competitors across the blood–brain barrier, so the ratio between them governs how much tryptophan gets in.</figcaption></figure>'''


def lateblowing():
    def wheel(x, cracked):
        cracks = ('<path d="M60 58l18 10-6 14 16 6M150 52l-12 16 10 10M112 100l8-14" class="crack"/>'
                  '<ellipse cx="80" cy="74" rx="12" ry="7" class="gas"/><ellipse cx="138" cy="70" rx="10" ry="6" class="gas"/><ellipse cx="114" cy="96" rx="7" ry="4" class="gas"/>') if cracked else \
                 '<circle cx="78" cy="76" r="3" class="eye"/><circle cx="140" cy="68" r="2.5" class="eye"/><circle cx="112" cy="94" r="2" class="eye"/>'
        return f'''<g transform="translate({x} 20)">
<ellipse cx="110" cy="44" rx="100" ry="26" class="rind"/>
<path d="M10 44v52c0 15 45 27 100 27s100-12 100-27V44" class="body"/>
<ellipse cx="110" cy="44" rx="100" ry="26" class="top"/>
{cracks}</g>'''
    return f'''<figure class="diagram"><svg viewBox="0 0 560 210" role="img" aria-labelledby="lb-t">
<title id="lb-t">Late blowing: without lysozyme, Clostridium tyrobutyricum produces gas that cracks the cheese during ripening. With lysozyme in the curd, the wheel ripens intact.</title>
{wheel(20, True)}{wheel(320, False)}
<text x="130" y="180" text-anchor="middle" class="cap">Without lysozyme</text><text x="130" y="200" text-anchor="middle" class="sub">butyric acid, gas, cracks and slits</text>
<text x="430" y="180" text-anchor="middle" class="cap">With lysozyme in the curd</text><text x="430" y="200" text-anchor="middle" class="sub">clostridia lysed as spores germinate</text>
</svg><figcaption>Lysozyme binds casein, so it stays in the curd and stays active for the whole ripening period.</figcaption></figure>'''


def composition_figure(fractions):
    legend = "".join(
        f'<li><span class="key seg-{f["key"]}"></span><b>{f["name"]}</b> <span class="pct">{f["pct_label"]}</span></li>'
        for f in fractions)
    return f'<figure class="diagram compo">{egg_chart(fractions, size=360, dark=False, animate=False)}<ul class="legend">{legend}</ul></figure>'
