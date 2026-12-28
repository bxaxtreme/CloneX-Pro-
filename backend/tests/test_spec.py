from clonex.engines.analysis.spec_builder import build_spec
def test_spec_from_heading():
 s=build_spec("demo",{"title":"Demo","headings":[{"text":"Welcome"}]})
 assert s["sections"][0]["title"]=="Welcome"
