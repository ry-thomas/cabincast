import pathlib, itertools
here = pathlib.Path(__file__).parent; parts = here / "parts"
def wrap(body):
    return ('<t name="Homepage" t-name="website.homepage">\n    <t t-call="website.layout">\n'
            '        <t t-set="pageName" t-value="\'homepage\'"/>\n'
            '        <div id="wrap" class="oe_structure oe_empty">\n' + body +
            '\n</div>\n    </t>\n</t>\n')
names = {"a": "night-crossing", "b": "marquee", "c": "daylight-deck"}
cars = {"1": "filmstrip", "2": "billboard", "3": "poster-card", "4": "poster-shelf"}
pair = {"a": "1", "b": "2", "c": "3"}
for k, n in names.items():
    body = (parts / f"body-{k}.xml").read_text().replace("<!--CAROUSEL-->", (parts / f"car{pair[k]}.xml").read_text())
    (here / f"homepage-{k}-{n}.xml").write_text(wrap(body))
for k, n in cars.items():
    (here / f"carousel-{k}-{n}.xml").write_text((parts / f"car{k}.xml").read_text())

car4 = (parts / "car4.xml").read_text()
for k, n in names.items():
    body = (parts / f"body-{k}.xml").read_text().replace("<!--CAROUSEL-->", car4)
    if k == "c":
        body = body.replace("--cc-shelf-text: #fff; --cc-shelf-sub: #c5d3e8;", "--cc-shelf-text: #0b1b33; --cc-shelf-sub: #4a5a75;")
    (here / f"homepage-{k}-{n}-shelf.xml").write_text(wrap(body))
