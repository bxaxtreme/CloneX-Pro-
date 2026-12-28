from clonex.generators.html.generator import HTMLGenerator
def test_generator_outputs_project(simple_spec):
 f=HTMLGenerator().generate(simple_spec)
 assert {"index.html","styles.css","app.js","README.md"}<=set(f)
 assert "viewport" in f["index.html"] and "@media" in f["styles.css"]
def test_generator_escapes_markup():
 f=HTMLGenerator().generate({"name":"x","title":"<script>alert(1)</script>","sections":[]})
 assert "<script>alert(1)</script>" not in f["index.html"]
