from clonex.generators.html.generator import HTMLGenerator
def get_generator(name):
 if name=="html":return HTMLGenerator()
 raise ValueError(f"Generator {name!r} is not implemented yet.")
