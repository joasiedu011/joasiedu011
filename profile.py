from datetime import datetime, timezone
from pathlib import Path
import math

def render(now):
    year = now.year
    start = datetime(year,1,1,tzinfo=timezone.utc)
    end = start.replace(year=year+1)
    progress = (now-start)/(end-start)
    days, rem = divmod(math.ceil((end-now).total_seconds()/60),1440)
    hours, mins = divmod(rem,60)
    party = now.month == 1 and now.day <= 7
    title = f'Happy New Year {year}!' if party else (f'Goodbye {year}' if now.month==12 else 'Joel Asiedu')
    line = 'New year, new projects.' if party else (f'{days}d ' if days else '') + f'{hours}h {mins:02}m until {year+1}'
    colors = ['#ffc854','#ff638b','#4fe8c1','#b09bff','#72c5ff']
    art = ''
    for i,x in enumerate([40,108,175,827,895,963]):
        art += f"""<g transform="translate({x} {80+i*49%185})" fill="{colors[i%5]}">
        <g><animateTransform attributeName="transform" type="translate" values="0 350;0 -350" dur="{5+i*.4}s" begin="-{i+1}s" repeatCount="indefinite"/>
        <g><animate attributeName="opacity" values="1;1;0;0" keyTimes="0;.51;.53;1" dur="{5+i*.4}s" begin="-{i+1}s" repeatCount="indefinite"/>
        <path d="M0 30q-12 18 0 32t0 34" fill="none" stroke="#fff" opacity=".6"/>
        <ellipse rx="25" ry="32"/><path d="M0 29l-5 8h10Z"/>
        <ellipse cx="-10" cy="-13" rx="5" ry="9" fill="white" opacity=".5"/></g>"""
        for k in range(10):
            art+=f'''<g transform="rotate({36*k})"><rect width="5" height="11" fill="{colors[k%5]}" opacity="0"><animate attributeName="y" values="0;0;80;80" keyTimes="0;.51;.65;1" dur="{5+i*.4}s" begin="-{i+1}s" repeatCount="indefinite"/><animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;.51;.52;.65;1" dur="{5+i*.4}s" begin="-{i+1}s" repeatCount="indefinite"/></rect></g>'''
        art+='</g></g>'
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 360">
<title>{title} · {line}</title>
<defs><linearGradient id="sky" x2="1" y2="1"><stop stop-color="#432078"/><stop offset=".6" stop-color="#181538"/><stop offset="1" stop-color="#0c1632"/></linearGradient>
<clipPath id="typing"><rect width="500" height="50" x="250" y="127"><animate attributeName="width" values="0;20;40;60;80;100;120;140;160;180;200;220;240;260;280;300;320;340;360;380;400;420;440;460;480;500;500" dur="6s" repeatCount="indefinite" calcMode="discrete" keyTimes="0.0;0.02;0.04;0.06;0.08;0.1;0.12;0.14;0.16;0.18;0.2;0.22;0.24;0.26;0.28;0.3;0.32;0.34;0.36;0.38;0.4;0.42;0.44;0.46;0.48;0.5;1"/></rect></clipPath></defs>
<rect width="1000" height="360" rx="24" fill="url(#sky)"/>
<path fill="#9951dd" opacity=".35"><animate attributeName="d" dur="8s" repeatCount="indefinite" values="M0 317Q300 260 600 320T1200 300V360H0Z;M0 300Q300 360 600 310T1200 330V360H0Z;M0 317Q300 260 600 320T1200 300V360H0Z"/></path>
{art}
<g font-family="Arial,sans-serif" fill="white" text-anchor="middle">
<text x="500" y="48" font-size="19" letter-spacing="4" fill="#8af4de">JOEL ASIEDU · ACCRA</text>
<text x="500" y="111" font-size="49" font-weight="bold">{title}</text>
<text clip-path="url(#typing)" x="500" y="162" font-size="26" fill="#ffcae1">Learning, building, growing.</text>
<text x="500" y="218" font-size="33" font-weight="bold">{line}</text>
<rect x="250" y="243" width="500" height="10" rx="5" fill="#544774"/>
<rect x="250" y="243" width="{500*progress:.3f}" height="10" rx="5" fill="#62e6cf"/>
<text x="500" y="285" font-size="21">{year} · {math.floor(progress*1000)/10:.1f}% complete</text>
<text x="500" y="335" font-size="19">Updated {now:%d %b %Y · %H:%M} GMT · Ghana</text></g></svg>"""

if __name__ == '__main__':
    Path('celebration.svg').write_text(render(datetime.now(timezone.utc)))
