-- Pandoc AST Lua filter entrypoint (`tools/pandoc_mkdocs_material.lua`)
-- Orchestrates modular filter components under `tools/pandoc_filter/`.

local script_dir = pandoc.path.directory(PANDOC_SCRIPT_FILE)
package.path = pandoc.path.join({ script_dir, "pandoc_filter", "?.lua" }) .. ";" .. package.path

local context = require("context")
local exporter = require("exporter")
local glossary = require("glossary")
local math_blocks = require("math_blocks")

function Pandoc(doc)
  local ctx = context.new()

  if doc.meta.lang then
    ctx.doc_lang = pandoc.utils.stringify(doc.meta.lang)
  elseif doc.meta.split_out_dir then
    local out_dir_str = pandoc.utils.stringify(doc.meta.split_out_dir)
    if out_dir_str:find("/en/") or out_dir_str:find("\\en\\") then
      ctx.doc_lang = "en"
    end
  end

  doc = glossary.collect_gls_links(doc, ctx)
  ctx.current_ch = (tonumber(doc.meta.start_ch_index and pandoc.utils.stringify(doc.meta.start_ch_index)) or 1) - 1
  doc.blocks = math_blocks.split_display_math_blocks(exporter.walk_blocks_in_order(doc.blocks, ctx))

  return exporter.export_document(doc, ctx)
end
