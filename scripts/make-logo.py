import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.varLib.instancer import instantiateVariableFont
F='/tmp/claude-0/fonts/'
script=TTFont(F+'Allison-Regular.ttf')
mont=instantiateVariableFont(TTFont(F+'Montserrat%5Bwght%5D.ttf'),{'wght':400})
mont5=instantiateVariableFont(TTFont(F+'Montserrat%5Bwght%5D.ttf'),{'wght':500})

def run(font,text,size,x,y,track=0):
    """Return (path d, bounds, advance end x) for text set at baseline y."""
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm
    s=size/upm; pen=SVGPathPen(gs); bp=BoundsPen(gs); cx=x
    kern={}
    for ch in text:
        g=cmap[ord(ch)]
        t=(s,0,0,-s,cx,y)
        gs[g].draw(TransformPen(pen,t)); gs[g].draw(TransformPen(bp,t))
        cx+=gs[g].width*s+track
    return pen.getCommands(),bp.bounds,cx-track

BLUE='#2a3ad6'; GRAY='#6b6f76'
parts=[]
d,b1,x=run(mont,'BALANCE',64,0,100,track=1.5)
parts.append((d,BLUE))
d,b2,x=run(mont,'by',56,x+16,100)
parts.append((d,BLUE))
d,b3,x3=run(script,'Garrett',172,x+12,104)
parts.append((d,BLUE,2.2))
d,b4,x4=run(mont,'Custom Health and Wellness',43,2,180,track=2.6)
parts.append((d,GRAY))
bs=[b1,b2,b3,b4]
minx=min(b[0] for b in bs)-4; miny=min(b[1] for b in bs)-4
maxx=max(b[2] for b in bs)+4; maxy=max(b[3] for b in bs)+4
w,h=maxx-minx,maxy-miny
print('tagline end',x4,'garrett end',x3,file=sys.stderr)
out=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{minx:.1f} {miny:.1f} {w:.1f} {h:.1f}" width="{w:.0f}" height="{h:.0f}" role="img" aria-label="Balance by Garrett, Custom Health and Wellness"><title>Balance by Garrett · Custom Health and Wellness</title>'
for p in parts:
    d,c=p[0],p[1]; sw=p[2] if len(p)>2 else 0
    out+=f'<path fill="{c}"'+(f' stroke="{c}" stroke-width="{sw}" stroke-linejoin="round"' if sw else '')+f' d="{d}"/>'
out+='</svg>\n'
open(sys.argv[1],'w').write(out)
