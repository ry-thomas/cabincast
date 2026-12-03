import pathlib
here = pathlib.Path(__file__).parent
TPL = '''<t t-name="website.{key}">
    <t t-call="website.layout">
        <div id="wrap" class="oe_structure oe_empty">
<section class="cc-cat-hero o_colored_level pb0 pt0" data-name="Genre header">
<style>
/* GENRE PAGE ({Title}), matching homepage design A "Night Crossing" */
#wrap {{ background: #081426; }}
.cc-cat-hero {{ color: #fff; padding: 48px 16px 40px; text-align: left;
  background: linear-gradient(160deg, rgba(11,27,51,.93) 0%, rgba(16,48,90,.86) 60%, rgba(14,74,107,.80) 100%),
  url("/web/image/1051-500338d3/ChatGPT%20Image%20Dec%2016%2C%202025%2C%2006_51_10%20AM.webp") center / cover no-repeat; }}
.cc-cat-inner {{ max-width: 1120px; margin: 0 auto; }}
.cc-cat-pill {{ display: inline-block; font-size: 14px; font-weight: 600; color: #9fd8ff; border: 1px solid rgba(159,216,255,.45); padding: 6px 14px; border-radius: 999px; }}
.cc-cat-hero h1 {{ color: #fff !important; text-align: left; font-weight: 700; line-height: 1.08; letter-spacing: -0.02em; font-size: clamp(2rem, 5vw, 3.25rem); margin: 18px 0 12px; }}
.cc-cat-hero p.cc-cat-lead {{ color: #d3dff0; font-size: 1.15rem; line-height: 1.55; margin: 0 0 24px; max-width: 540px; }}
.cc-chips {{ display: flex; flex-wrap: wrap; gap: 10px; }}
.cc-cat-hero a.cc-chip {{ display: inline-flex; align-items: center; min-height: 44px; padding: 0 20px; border: 2px solid rgba(255,255,255,.5); border-radius: 999px; color: #fff; font-weight: 600; text-decoration: none; transition: background .15s; }}
.cc-cat-hero a.cc-chip:hover {{ background: rgba(255,255,255,.12); color: #fff; }}
.cc-cat-hero a.cc-chip.cc-on {{ background: #f5b83d; border-color: #f5b83d; color: #1a1200; }}
.cc-cat-hero a:focus-visible, .cc-cat-cta a:focus-visible, .cc-cat-grid a:focus-visible {{ outline: 3px solid #ffd27a; outline-offset: 3px; }}

.cc-cat-grid-sec {{ background: #081426; padding: 40px 16px 48px; }}
.cc-cat-grid-sec h2 {{ max-width: 1120px; margin: 0 auto 20px; color: #fff; font-size: 1.75rem; text-align: left; }}
.cc-cat-grid {{ max-width: 1120px; margin: 0 auto; display: grid; grid-template-columns: repeat(2, 1fr); gap: 16px; }}
@media (min-width: 640px) {{ .cc-cat-grid {{ grid-template-columns: repeat(3, 1fr); }} }}
@media (min-width: 992px) {{ .cc-cat-grid {{ grid-template-columns: repeat(4, 1fr); gap: 20px; }} }}
.cc-cat-grid .cc-movie {{ display: block; text-decoration: none; min-width: 0; }}
.cc-cat-grid .cc-movie img {{ width: 100%; aspect-ratio: 2 / 3; object-fit: cover; border-radius: 14px; display: block; box-shadow: 0 10px 30px rgba(0,0,0,.35); transition: transform .2s; }}
.cc-cat-grid .cc-movie:hover img {{ transform: translateY(-4px); }}

.cc-cat-cta {{ background: #0f2036; color: #fff; padding: 48px 16px; }}
.cc-cat-cta .cc-cat-inner {{ display: flex; flex-wrap: wrap; gap: 24px; align-items: center; justify-content: space-between; }}
.cc-cat-cta h2 {{ color: #fff; font-size: clamp(1.6rem, 4vw, 2.25rem); margin: 0 0 8px; text-align: left; }}
.cc-cat-cta p {{ color: #c5d3e8; font-size: 1.05rem; margin: 0; max-width: 520px; }}
.cc-cat-links {{ display: flex; flex-wrap: wrap; gap: 12px; }}
.cc-cat-cta .cc-cat-links a {{ display: inline-flex; align-items: center; min-height: 52px; padding: 0 24px; border-radius: 14px; font-weight: 700; text-decoration: none; }}
.cc-cat-cta a.cc-b1 {{ background: #f5b83d; color: #1a1200; }}
.cc-cat-cta a.cc-b1:hover {{ background: #ffc85c; color: #1a1200; }}
.cc-cat-cta a.cc-b2 {{ background: #1d4ed8; color: #fff; }}
.cc-cat-cta a.cc-b2:hover {{ background: #1a3fae; color: #fff; }}
</style>
<div class="cc-cat-inner">
<span class="cc-cat-pill">Movie catalog</span>
<h1>{Title} movies</h1>
<p class="cc-cat-lead">{lead}</p>
<div class="cc-chips">
<a class="cc-chip" href="/catalog">All movies</a>
<a class="cc-chip{on_action}" href="/action">Action</a>
<a class="cc-chip{on_drama}" href="/drama">Drama</a>
</div>
</div>
</section>

<section class="cc-cat-grid-sec o_colored_level" data-name="Movie posters">
<h2>{Title}</h2>
<!-- HOW TO EDIT: click a picture to replace it with a movie poster (portrait 2:3 works best). To add a movie, duplicate a poster block. Point the link at the movie page on movie.cabincast.com. -->
<div class="cc-cat-grid">
{cards}</div>
</section>

<section class="cc-cat-cta" data-name="Get a voucher">
<div class="cc-cat-inner">
<div><h2>Ready to watch?</h2><p>Pick a voucher, enter your code, and press play.</p></div>
<div class="cc-cat-links">
<a class="cc-b1" href="/pos-self/7?access_token=b3aee38003d340e0">Buy a voucher</a>
<a class="cc-b2" href="/voucher-login">I have a code</a>
</div>
</div>
</section>
</div>
    </t>
</t>
'''
card = '<a class="cc-movie" href="https://movie.cabincast.com"><img class="img img-fluid" src="/web/image/website.library_image_{n}" alt="Movie poster" loading="lazy" data-mimetype="image/jpeg"/></a>\n'
cards = "".join(card.format(n=n) for n in ["08","03","02","01","04","05","06","07"])
for key, title, lead in [("action","Action","Fast, loud and fun. Pick one and press play."),("drama","Drama","Stories worth settling in for. Pick one and press play.")]:
    out = TPL.format(key=key, Title=title, lead=lead, cards=cards,
        on_action=" cc-on" if key=="action" else "", on_drama=" cc-on" if key=="drama" else "")
    (here / f"page-{key}-night-crossing.xml").write_text(out)
