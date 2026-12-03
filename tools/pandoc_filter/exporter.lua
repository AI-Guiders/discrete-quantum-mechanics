-- Document traversal, chapter splitter, and Formula Index generator (`tools/pandoc_filter/exporter.lua`)
-- Single Responsibility: traverses the AST in reading order, exports multi-chapter `.md` files + `formulas.md`, or formats single-page papers.

local admonitions = require("admonitions")
local context = require("context")
local math_blocks = require("math_blocks")
local references = require("references")

local M = {}

function M.walk_blocks_in_order(blocks, ctx)
  local pass1_span = references.make_pass1_span(ctx)
  local pass1_math = math_blocks.make_pass1_math(ctx)

  local function walk_list(blks)
    for i = 1, #blks do
      local blk = blks[i]
      if blk.t == "Header" then
        if blk.identifier and not (blk.identifier:match("^ch:") or blk.identifier:match("^sec:") or blk.identifier:match("^subsec:")) then
          blk.identifier = ""
        end
      end
      if blk.t == "Header" and blk.level == 1 then
        ctx.current_ch = ctx.current_ch + 1
        ctx.current_sec = 0
        ctx:register_label(blk.identifier, (ctx.doc_lang == "en" and "Ch. " or "Гл. ") .. tostring(ctx.current_ch))
      elseif blk.t == "Header" then
        if blk.level == 2 then
          ctx.current_sec = ctx.current_sec + 1
        end
        local sec_txt = ctx.current_ch > 0 and string.format("§%d.%d", ctx.current_ch, ctx.current_sec) or string.format("§%d", ctx.current_sec)
        ctx:register_label(blk.identifier, sec_txt)
      elseif blk.t == "Table" then
        references.pass1_table(blk, ctx)
      end

      if blk.t == "OrderedList" or blk.t == "BulletList" then
        for j = 1, #blk.content do
          blk.content[j] = walk_list(blk.content[j])
        end
      elseif blk.t == "Div" then
        if blk.classes and blk.classes:includes("formulawhere") then
          blk.content = admonitions.strip_outer_emph(blk.content)
          blk = blk:walk({
            Span = pass1_span,
            Math = pass1_math,
            Str = context.process_str,
          })
          if #ctx.formula_registry > 0 then
            local w_md = pandoc.write(pandoc.Pandoc(blk.content), context.MD_FORMAT, { wrap_text = "wrap-none" }):gsub("^%s+", ""):gsub("%s+$", "")
            ctx.formula_registry[#ctx.formula_registry].where_md = w_md
          end
        else
          admonitions.pass1_div(blk, ctx)
          blk.content = walk_list(blk.content)
        end
      else
        blk = blk:walk({
          Span = pass1_span,
          Math = pass1_math,
          Str = context.process_str,
        })
      end

      if blk.t == "Header" and blk.level == 1 then
        ctx.current_ch_title = pandoc.write(pandoc.Pandoc({ pandoc.Plain(blk.content) }), context.MD_FORMAT, { wrap_text = "wrap-none" }):gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", "")
        ctx.current_sec_title = ""
      elseif blk.t == "Header" and blk.level == 2 then
        ctx.current_sec_title = pandoc.write(pandoc.Pandoc({ pandoc.Plain(blk.content) }), context.MD_FORMAT, { wrap_text = "wrap-none" }):gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", "")
      end
      blks[i] = blk
    end
    return blks
  end

  return walk_list(blocks)
end

local function write_formula_index(split_out_dir, ctx)
  if #ctx.formula_registry == 0 then
    return
  end
  local f_lines = {}
  if ctx.doc_lang == "en" then
    table.insert(f_lines, "# Formula Index")
    table.insert(f_lines, "")
    table.insert(f_lines, string.format("Complete index of all **%d** numbered equations in this volume (`Index -> Context -> Formula`). Click any equation number to jump directly to its derivation in the text.", #ctx.formula_registry))
  else
    table.insert(f_lines, "# Указатель формул")
    table.insert(f_lines, "")
    table.insert(f_lines, string.format("Полный указатель всех **%d** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.", #ctx.formula_registry))
  end
  table.insert(f_lines, "")

  local last_ch = -999
  local last_sec = -999
  for _, entry in ipairs(ctx.formula_registry) do
    if entry.ch ~= last_ch then
      last_ch = entry.ch
      last_sec = -999
      local ch_file = string.format("ch%02d.md", entry.ch)
      local ch_heading = entry.ch_title ~= "" and entry.ch_title or string.format("Chapter %d", entry.ch)
      table.insert(f_lines, string.format("## [%s](%s)", ch_heading, ch_file))
      table.insert(f_lines, "")
    end
    if entry.sec ~= last_sec and entry.sec > 0 then
      last_sec = entry.sec
      local sec_heading = entry.sec_title ~= "" and string.format("§%d.%d. %s", entry.ch, entry.sec, entry.sec_title) or string.format("§%d.%d", entry.ch, entry.sec)
      table.insert(f_lines, string.format("### %s", sec_heading))
      table.insert(f_lines, "")
    end
    local ch_file = string.format("ch%02d.md", entry.ch)
    local sec_badge = entry.sec > 0 and string.format("§%d.%d", entry.ch, entry.sec) or string.format("Ch. %d", entry.ch)
    table.insert(
      f_lines,
      string.format(
        "**[(%d)](%s#%s)** · %s · `%s`",
        entry.num,
        ch_file,
        entry.label,
        sec_badge,
        entry.all_labels
      )
    )
    table.insert(f_lines, "")
    table.insert(f_lines, "$$" .. entry.math_tex .. "$$")
    if entry.where_md and entry.where_md ~= "" then
      table.insert(f_lines, "")
      table.insert(f_lines, ctx.doc_lang == "en" and "*where:*" or "*где:*")
      table.insert(f_lines, "")
      table.insert(f_lines, entry.where_md)
    end
    table.insert(f_lines, "")
    table.insert(f_lines, "---")
    table.insert(f_lines, "")
  end

  local f_path = string.format("%s/formulas.md", split_out_dir)
  local ff = assert(io.open(f_path, "w"))
  ff:write(table.concat(f_lines, "\n"))
  ff:close()
end

function M.export_document(doc, ctx)
  local split_out_dir = doc.meta.split_out_dir and pandoc.utils.stringify(doc.meta.split_out_dir) or nil
  ctx.is_multi_chapter = (split_out_dir ~= nil and split_out_dir ~= "")
  local pass2_cite = references.make_pass2_cite(ctx)
  local pass2_link = references.make_pass2_link(ctx)
  local pass2_div = admonitions.make_pass2_div(ctx)
  local pass1_math = math_blocks.make_pass1_math(ctx)

  if ctx.is_multi_chapter then
    local chapters = {}
    local cur_blocks = nil
    for _, blk in ipairs(doc.blocks) do
      if blk.t == "Header" and blk.level == 1 then
        cur_blocks = pandoc.List({ blk })
        table.insert(chapters, cur_blocks)
      else
        if not cur_blocks then
          cur_blocks = pandoc.List()
          table.insert(chapters, cur_blocks)
        end
        cur_blocks:insert(blk)
      end
    end

    local start_idx = tonumber(doc.meta.start_ch_index and pandoc.utils.stringify(doc.meta.start_ch_index)) or 1
    for idx, ch_blocks in ipairs(chapters) do
      local ch_idx = start_idx + idx - 1
      ctx.active_ch = ch_idx
      local ch_doc = pandoc.Pandoc(ch_blocks):walk({
        Cite = pass2_cite,
        Link = pass2_link,
        Span = references.pass2_span,
        Table = references.pass2_table,
        Div = pass2_div,
      })
      local ch_md = pandoc.write(ch_doc, context.MD_FORMAT, { wrap_text = "wrap-none" })
      local out_path = string.format("%s/ch%02d.md", split_out_dir, ch_idx)
      local f = assert(io.open(out_path, "w"))
      f:write(ch_md)
      f:close()
    end

    write_formula_index(split_out_dir, ctx)
    return pandoc.Pandoc({})
  else
    ctx.active_ch = 1
    doc = doc:walk({
      Cite = pass2_cite,
      Link = pass2_link,
      Span = references.pass2_span,
      Table = references.pass2_table,
      Div = pass2_div,
    })

    local prefix_blocks = pandoc.List()
    if doc.meta.title then
      local title_doc = pandoc.Pandoc({ pandoc.Para(doc.meta.title) }):walk({ Str = context.process_str, Math = pass1_math })
      local title_inlines = pandoc.utils.blocks_to_inlines(title_doc.blocks)
      prefix_blocks:insert(pandoc.Header(1, title_inlines))
    end
    if doc.meta.abstract then
      local abs_doc = pandoc.Pandoc(doc.meta.abstract):walk({ Str = context.process_str, Math = pass1_math, Cite = pass2_cite, Link = pass2_link })
      local abs_md = pandoc.write(abs_doc, context.MD_FORMAT, { wrap_text = "wrap-none" })
      local indented = {}
      for line in (abs_md .. "\n"):gmatch("(.-)\n") do
        if line:match("^%s*$") then
          table.insert(indented, "")
        else
          table.insert(indented, "    " .. line)
        end
      end
      local raw_abs = string.format('!!! abstract "Аннотация / Abstract"\n\n%s\n', table.concat(indented, "\n"))
      prefix_blocks:insert(pandoc.RawBlock("markdown", raw_abs))
    end

    if #prefix_blocks > 0 then
      doc.blocks = doc.blocks:walk({
        Header = function(h)
          h.level = math.min(6, h.level + 1)
          return h
        end,
      })
      prefix_blocks:extend(doc.blocks)
      doc.blocks = prefix_blocks
    end

    return doc
  end
end

return M
