"""
Modular Book & Blueprint Build Package (`tools/book_builder/`).

Decomposes book compilation into single-responsibility modules:
- `catalog.py`: Book metadata and repository path constants.
- `lean_index.py`: Lean 4 declaration indexer and HTML GitHub link patcher.
- `latex_normalizer.py`: SSOT glossary loader, chapter combiner, and plasTeX LaTeX normalizer.
- `pdf_compiler.py`: Incremental XeLaTeX PDF builder.
- `blueprint_compiler.py`: plasTeX + leanblueprint + Graphviz HTML5 builder.
"""
