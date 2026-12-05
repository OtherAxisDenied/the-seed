"""Shared pieces of the corrected emblem (Dec 4 2026, viewer fix).

Used by apply_emblem.py so THE SEED logo and the terence site emblem stay identical:
  * 12 hour marks on the degree dial (replaces the old 60-tick dial)
  * the 64 hexagrams in King Wen order, No. 1 at the top, clockwise, with
    384 line ticks (one per yao) and 64 hexagram ticks locked to them
  * the timewave compression: two dashed rings and a faint logarithmic spiral
    whose radius halves each turn, all flowing inward together
This module never writes files.
"""
import json, math
from pathlib import Path

KW = json.loads((Path(__file__).parent / 'kingwen.json').read_text())  # '1'..'64' -> bits bottom->top

ARIA = ('A ring of twelve rainbow stars outside a ring of the 64 I Ching hexagrams in King Wen order, '
        'with 384 line ticks beside it, twelve hour marks on a circle of degrees, two dashed rings and a '
        'faint spiral that tighten toward the centre, spiral arms and a six-pointed star around a glowing '
        'three-dimensional six-pointed star crystal, a star tetrahedron, at its centre')


def hourmarks_svg():
    d = []
    for deg in range(0, 360, 30):
        a = math.radians(deg)
        d.append(f'M{100+86*math.cos(a):.2f},{100+86*math.sin(a):.2f} L{100+96*math.cos(a):.2f},{100+96*math.sin(a):.2f}')
    return '<g class="hourmarks" stroke="#d9b25f" stroke-width=".6" opacity=".8"><path d="' + ' '.join(d) + '"/></g>'


def _xf(x, y, ang):
    a = math.radians(ang); dx, dy = x - 100, y - 100
    return 100 + dx*math.cos(a) - dy*math.sin(a), 100 + dx*math.sin(a) + dy*math.cos(a)


def hexring_svg():
    R0, SP, W, TH = 104.5, 2.15, 6.4, 1.05
    glyph, fine, mid = [], [], []
    for i in range(64):
        bits = KW[str(i+1)]
        rot = i*360/64                      # No.1 (Qian) at 12 o'clock, clockwise
        for k in range(6):
            y = 100 - (R0 + k*SP)
            if bits[k] == '1':
                runs = [[(100-W/2, y), (100+W/2, y)]]
            else:
                g = W*0.2
                runs = [[(100-W/2, y), (100-g/2, y)], [(100+g/2, y), (100+W/2, y)]]
            for run in runs:
                x0, y0 = _xf(*run[0], rot); x1, y1 = _xf(*run[1], rot)
                glyph.append(f'M{x0:.2f},{y0:.2f} L{x1:.2f},{y1:.2f}')
            ang = rot + (k-2.5)*(360/384)   # one fine tick per line: 384 in all
            xa, ya = _xf(100, 100-98.6, ang); xb, yb = _xf(100, 100-101.2, ang)
            fine.append(f'M{xa:.2f},{ya:.2f} L{xb:.2f},{yb:.2f}')
        xa, ya = _xf(100, 100-97.2, rot); xb, yb = _xf(100, 100-101.9, rot)
        mid.append(f'M{xa:.2f},{ya:.2f} L{xb:.2f},{yb:.2f}')
    assert len(fine) == 384 and len(mid) == 64
    return ('<g class="hexring" stroke="#d9b25f" opacity=".92" stroke-width="%s" stroke-linecap="butt" fill="none">'
            '<path class="yao-ticks" stroke-width=".28" opacity=".8" d="%s"/>'
            '<path class="hex-ticks" stroke-width=".6" d="%s"/>'
            '<path class="hex-glyphs" d="%s"/></g>') % (TH, ' '.join(fine), ' '.join(mid), ' '.join(glyph))


def spiral_svg():
    """Logarithmic spiral r = 82 * 2^(-turns): halves each turn, 82 -> 20.5 in two turns."""
    ops = (.25, .55, .55, .22)
    segs = []
    for q in range(4):
        pts = []
        for j in range(37):
            t = (q + j/36) * 0.5               # turns
            r = 82 * 2 ** (-t); a = 2*math.pi*t
            pts.append(f'{100+r*math.cos(a):.2f},{100+r*math.sin(a):.2f}')
        segs.append(f'<path opacity="{ops[q]}" d="M{pts[0]} L' + ' '.join(pts[1:]) + '"/>')
    return ('<g class="tw-spiral" stroke="#f0d48d" stroke-width=".55" stroke-linecap="round">' + ''.join(segs) + '</g>')


def timewave_svg():
    return ('<g class="timewave" fill="none" stroke-linecap="butt" aria-hidden="true">'
            + spiral_svg() +
            '<g class="tw"><circle class="tw-ring" cx="100" cy="100" r="62.2" pathLength="64" stroke="#f0d48d" stroke-width=".65" stroke-dasharray=".5 .5" opacity=".8"/><circle class="tw-bead" cx="162.2" cy="100" r="1.2" fill="#fff0c8" stroke="none" opacity=".9"/></g>'
            '<g class="tw"><circle class="tw-ring" cx="100" cy="100" r="31.1" pathLength="64" stroke="#f0d48d" stroke-width=".65" stroke-dasharray=".5 .5" opacity=".6"/><circle class="tw-bead" cx="131.1" cy="100" r="1.2" fill="#fff0c8" stroke="none" opacity=".7"/></g>'
            '</g>\n')


PIVOT_CSS = '''
/* Viewer fix (Dec 4 2026). The player turns .arms, .hexring, .core and .rayfield with
   an SVG transform="rotate(a 100 100)" attribute, which already carries its own pivot. A
   CSS origin of 100px 100px is added on top of it in Chromium and threw those groups off
   centre, and .eh orbited (136,136) because "center" of the view-box is not the emblem
   centre. With the player running the origin is 0 0; .eh uses 100px 100px. */
.halo.js-spin .motif .arms,.halo.js-spin .motif .hexring,.halo.js-spin .motif .core,.halo.js-spin .motif .rayfield{transform-origin:0 0}
.motif .eh{transform-origin:100px 100px}
'''

TIMEWAVE_JS = r'''
// Timewave compression (Dec 2026). Two rings of 64 dashes drift inward, halving in size
// each 18 s (six halvings make a factor of 64), turning faster as they shrink, and a faint
// logarithmic spiral whose radius halves each turn rotates so that it flows inward at the
// same rate: a curve that closes in on the centre without ever reaching it. Schematic:
// McKenna's levels are 64 times apart, not 2. Driven by the logo player's single rAF, so it
// pauses with it; with reduced motion the loop never starts and everything stays still.
(function(){
  var rings=[].slice.call(document.querySelectorAll('.motif .timewave .tw'));
  var spiral=document.querySelector('.motif .timewave .tw-spiral');
  if(!rings.length && !spiral) return;
  var T=36000, R0=82, W0=24, LN4=Math.log(4), last=[], lastS='';
  window.__timewaveTick=function(now){
    for(var i=0;i<rings.length;i++){
      var p=(now/T+i*0.5)%1;
      var r=R0*Math.pow(2,-2*p);
      var a=Math.min(1,p/0.1)*Math.min(1,(1-p)/0.4);
      var th=(W0*(T/1000)*(Math.pow(4,p)-1)/LN4)*Math.PI/180;
      var g=rings[i], c=g.children[0], b=g.children[1];
      var key=r.toFixed(2)+'|'+a.toFixed(2)+'|'+th.toFixed(3);
      if(last[i]===key) continue; last[i]=key;
      c.setAttribute('r',r.toFixed(2)); c.setAttribute('opacity',(a*0.95).toFixed(3));
      b.setAttribute('cx',(100+r*Math.cos(th)).toFixed(2)); b.setAttribute('cy',(100+r*Math.sin(th)).toFixed(2));
      b.setAttribute('opacity',(a*0.9).toFixed(3));
    }
    if(spiral){
      var s=(-(now/(T/2))%1*360).toFixed(2);
      if(s!==lastS){ lastS=s; spiral.setAttribute('transform','rotate('+s+' 100 100)'); }
    }
  };
})();
'''


# Short key for THE SEED logo page (mandalas/the-seed-logo.html). AI commentary.
SEED_KEY_HTML = '''<details class="emblemkey" id="emblem-key"><summary>Key to the emblem</summary>
<p class="lbl">AI commentary &#183; Dec 4 2026</p>
<p><b>Hexagram ring.</b> All 64 I Ching hexagrams in King Wen order, the sequence Terence McKenna&#8217;s timewave is built from. No. 1, the Creative, is at the top; the numbers run clockwise; each hexagram&#8217;s bottom line faces the centre.</p>
<p><b>384 fine ticks.</b> One for each line (64 &#215; 6), with a longer tick for each hexagram, locked to the ring. In the timewave one line is one day, so one turn of the ring is the 384-day cycle (about 13 lunar months), not a 12-hour clock. Each higher level is 64 times longer: 67.29 years, 4,306 years, and on.</p>
<p><b>Twelve hour marks.</b> Part of the mandala&#8217;s degree dial. At rest they meet a hexagram tick only at the four cardinal points, because 64 does not divide evenly by 12; the 384 line ticks nest evenly, six to each hexagram. The frame and the hexagram ring turn opposite ways.</p>
<p><b>Compression.</b> Two dashed rings of 64 dashes drift inward, halving as they go, and a faint spiral whose radius halves each turn flows in with them: a curve that closes in on the centre without arriving. In the timewave the levels are 64 times apart, not 2, so this is a picture of the speeding-up, not a plot of McKenna&#8217;s novelty graph.</p>
<p><b>Not astrology.</b> The stacked cycles line up now and then, but the timewave reads no planets and no birth charts. It is one wave from the I Ching&#8217;s order, offered as a speculative model of time itself, not a way of telling fortunes.</p>
<p><b>The end point.</b> McKenna tied the wave&#8217;s zero point to late 2012: an early November date at first, December 22 in the 1994 edition of <i>The Invisible Landscape</i>, December 21 in later common use. The theory itself does not fix a date, and the emblem uses the structure, not the date.</p>
<p><b>Centre.</b> The six-pointed star and circle come from the mandala; the glowing star tetrahedron (merkaba) at the centre is the same figure in three dimensions. The colour palettes change colour, not meaning.</p>
</details>'''

KEY_CSS = '''
.play-meta .emblemkey{pointer-events:auto;max-width:36rem;margin:.2rem auto .3rem;text-align:left;font-size:.82rem;line-height:1.45;color:#ddd4c2}
.play-meta .emblemkey summary{cursor:pointer;text-align:center;list-style:none;color:var(--gold);font-size:.68rem;letter-spacing:.16em;text-transform:uppercase}
.play-meta .emblemkey summary::-webkit-details-marker{display:none}
.play-meta .emblemkey[open]{max-height:52vh;overflow:auto;background:rgba(8,6,10,.88);border:1px solid rgba(217,178,95,.3);border-radius:10px;padding:.5rem .8rem}
.play-meta .emblemkey p{margin:.35rem 0}
.play-meta .emblemkey .lbl{color:var(--mute);font-size:.7rem;letter-spacing:.1em;text-transform:uppercase}
.play-meta .emblemkey b{color:var(--gold2);font-weight:600}
'''
