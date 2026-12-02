-- Pandoc AST Lua filter for MkDocs Material
-- 1. Reads \newglossaryentry definitions from Pandoc AST (`glsdef:<id>` links) and resolves `\gls{<id>}` inside Math nodes.
-- 2. Numbers equations, tables, sections, and theorems across the entire document AST (all chapters of a book or a paper).
-- 3. Resolves cross-chapter and same-page references (`\ref`, `\eqref`, `\cref`) to `chXX.md#anchor` or `#anchor`.
-- 4. Converts theorem/lemma/proposition/corollary/definition/remark/proof/abstract Divs into MkDocs Material admonitions.
-- 5. When `split_out_dir` metadata is passed (`-M split_out_dir=...`), writes each top-level chapter (`Header(1, ...)`) to `ch01.md`, `ch02.md`, ...

local MD_FORMAT = "markdown-raw_attribute-smart-multiline_tables-simple_tables-grid_tables"
local gls_symbols = {}
local current_ch = 0
local current_sec = 0
local current_ch_title = ""
local current_sec_title = ""
local eq_counter = 0
local tab_counter = 0
local doc_lang = "ru"
local formula_registry = {}

local EN_HEADWORD_MAP = {
  ["Теорема"] = "Theorem",
  ["Лемма"] = "Lemma",
  ["Предложение"] = "Proposition",
  ["Следствие"] = "Corollary",
  ["Определение"] = "Definition",
  ["Условие"] = "Condition",
  ["Замечание"] = "Remark",
  ["Доказательство"] = "Proof",
}

local function localize_headword(s)
  if doc_lang ~= "en" then
    return s
  end
  for ru, en in pairs(EN_HEADWORD_MAP) do
    s = s:gsub("^" .. ru, en)
  end
  return s
end

-- Global label registry across the entire document AST:
-- labels[id] = { ch = int, text = string }
local labels = {}

local function register_label(id, text)
  if id and id ~= "" then
    labels[id] = {
      ch = current_ch,
      text = text,
    }
  end
end

local function collect_gls_link(el)
  local id = el.target:match("^glsdef:(.+)$")
  if id then
    for _, inl in ipairs(el.content) do
      if inl.t == "Math" then
        gls_symbols[id] = inl.text
      end
    end
    return {}
  end
  return nil
end

local function clean_para_if_empty(el)
  for _, inl in ipairs(el.content) do
    if inl.t ~= "SoftBreak" and inl.t ~= "Space" then
      return nil
    end
  end
  return {}
end

local function process_str(el)
  el.text = el.text:gsub("%-%-%-", "—"):gsub("%-%-", "–")
  return el
end

local function expand_gls_and_ensuremath(s)
  local changed = true
  while changed do
    changed = false
    local next_s, n1 = s:gsub("{\\GLS{([^}]+)}}", function(id)
      return " " .. (gls_symbols[id] or id) .. " "
    end)
    s = next_s
    local next_s2, n2 = s:gsub("\\GLS{([^}]+)}", function(id)
      return " " .. (gls_symbols[id] or id) .. " "
    end)
    s = next_s2
    local next_s3, n3 = s:gsub("\\ensuremath(%b{})", function(b)
      return b:sub(2, -2)
    end)
    s = next_s3
    if (n1 + n2 + n3) > 0 then
      changed = true
    end
  end
  s = s:gsub("^%s+", ""):gsub("%s+$", "")
  return s
end

local function pass1_header(el)
  if el.level == 1 then
    current_ch = current_ch + 1
    current_sec = 0
    register_label(el.identifier, "Гл. " .. tostring(current_ch))
  else
    if el.level == 2 then
      current_sec = current_sec + 1
    end
    local sec_txt = current_ch > 0 and string.format("§%d.%d", current_ch, current_sec) or string.format("§%d", current_sec)
    register_label(el.identifier, sec_txt)
  end
  return nil
end

local function pass1_div(el)
  if el.classes and el.classes:includes("formulawhere") and #formula_registry > 0 then
    local w_doc = pandoc.Pandoc(el.content):walk({
      Math = pass1_math,
      Str = process_str,
    })
    local w_md = pandoc.write(w_doc, MD_FORMAT, { wrap_text = "wrap-none" }):gsub("^%s+", ""):gsub("%s+$", "")
    formula_registry[#formula_registry].where_md = w_md
  end
  if el.identifier and el.identifier ~= "" then
    local lbl_txt = el.identifier
    if #el.content > 0 and (el.content[1].t == "Para" or el.content[1].t == "Plain") then
      local first_inlines = el.content[1].content
      if #first_inlines >= 1 and first_inlines[1].t == "Strong" then
        local strong_txt = localize_headword(pandoc.utils.stringify(first_inlines[1]))
        if strong_txt ~= "" then
          lbl_txt = strong_txt
        end
      end
    end
    register_label(el.identifier, lbl_txt)
  end
  return nil
end

local function pass1_table(el)
  if el.identifier and el.identifier ~= "" then
    tab_counter = tab_counter + 1
    register_label(el.identifier, tostring(tab_counter))
  end
  return nil
end

local function pass1_span(el)
  if el.identifier and el.identifier ~= "" and not labels[el.identifier] then
    local lbl = el.attributes and el.attributes["label"]
    register_label(el.identifier, (lbl and lbl ~= "") and lbl or "§")
  end
  return nil
end

local function pass2_span(el)
  if el.identifier and el.identifier ~= "" then
    return { pandoc.RawInline("html", string.format('<a id="%s"></a>', el.identifier)), el }
  end
  return nil
end

local function pass1_math(el)
  el.text = expand_gls_and_ensuremath(el.text)
  if el.mathtype == "DisplayMath" then
    local clean = el.text:gsub("^\n+", ""):gsub("\n+$", "")
    clean = clean:gsub("^\\begin{equation%*?}%s*", ""):gsub("%s*\\end{equation%*?}$", "")
    clean = clean:gsub("^\\begin{align%*?}", "\\begin{aligned}"):gsub("\\end{align%*?}$", "\\end{aligned}")

    local found_num = nil
    local first_lbl = nil
    local all_lbls = {}
    local anchors = pandoc.List()
    for lbl in clean:gmatch("\\label{([^}]+)}") do
      if not found_num then
        eq_counter = eq_counter + 1
        found_num = eq_counter
        first_lbl = lbl
      end
      table.insert(all_lbls, lbl)
      register_label(lbl, string.format("(%d)", found_num))
      anchors:insert(pandoc.RawInline("html", string.format('<a id="%s"></a>', lbl)))
    end
    clean = clean:gsub("\\label{[^}]+}%s*", "")
    if found_num and not clean:find("\\tag{") then
      clean = clean .. string.format(" \\tag{%d}", found_num)
    end

    local lines = {}
    for line in (clean .. "\n"):gmatch("(.-)\n") do
      if not line:match("^%s*$") then
        table.insert(lines, line)
      end
    end
    local formatted_math = "\n" .. table.concat(lines, "\n") .. "\n"
    el.text = formatted_math
    if found_num and first_lbl then
      table.insert(formula_registry, {
        num = found_num,
        label = first_lbl,
        all_labels = table.concat(all_lbls, ", "),
        ch = current_ch,
        sec = current_sec,
        ch_title = current_ch_title,
        sec_title = current_sec_title,
        math_tex = formatted_math,
      })
    end
    if #anchors > 0 then
      anchors:insert(el)
      return anchors
    end
    return el
  end
  return el
end

local active_ch = 1
local is_multi_chapter = false

local function resolve_ref_id(ref_id)
  local info = labels[ref_id]
  if not info then
    local ax_num = ref_id:match("^ax:A(%d+)$")
    if ax_num then
      return pandoc.Math("InlineMath", "A_{" .. ax_num .. "}")
    end
    return pandoc.Str("§")
  end
  local target_url = "#" .. ref_id
  if is_multi_chapter and info.ch ~= active_ch then
    target_url = string.format("ch%02d.md#%s", info.ch, ref_id)
  end
  return pandoc.Link({ pandoc.Str(info.text) }, target_url)
end

local function pass2_cite(el)
  local parts = pandoc.List()
  parts:insert(pandoc.Str("["))
  for i, c in ipairs(el.citations) do
    if i > 1 then
      parts:insert(pandoc.Str(", "))
    end
    local target = labels["bib:" .. c.id] and ("#bib:" .. c.id) or nil
    if target then
      parts:insert(pandoc.Link({ pandoc.Str(c.id) }, target))
    else
      parts:insert(pandoc.Str(c.id))
    end
  end
  parts:insert(pandoc.Str("]"))
  return parts
end

local function pass2_link(el)
  local ref_id = el.attributes and el.attributes["reference"]
  if ref_id and ref_id ~= "" then
    if ref_id:find(",") then
      local out = pandoc.List()
      local first = true
      for part in ref_id:gmatch("([^,%s]+)") do
        if not first then
          out:insert(pandoc.Str(", "))
        end
        out:insert(resolve_ref_id(part))
        first = false
      end
      return out
    end
    return resolve_ref_id(ref_id)
  end
  return nil
end

local function pass2_table(el)
  local id_attr = el.identifier
  el = el:walk({
    LineBreak = function()
      return pandoc.RawInline("html", "<br>")
    end,
  })
  if id_attr and id_attr ~= "" then
    local anchor = pandoc.RawBlock("markdown", string.format('<a id="%s"></a>', id_attr))
    return { anchor, el }
  end
  return el
end

local function strip_outer_emph(blocks)
  local out = pandoc.List()
  for _, b in ipairs(blocks) do
    if b.t == "Para" or b.t == "Plain" then
      local new_inlines = pandoc.List()
      for _, inl in ipairs(b.content) do
        if inl.t == "Emph" then
          new_inlines:extend(inl.content)
        else
          new_inlines:insert(inl)
        end
      end
      b.content = new_inlines
      out:insert(b)
    elseif b.t == "OrderedList" or b.t == "BulletList" then
      for i, item in ipairs(b.content) do
        b.content[i] = strip_outer_emph(item)
      end
      out:insert(b)
    else
      out:insert(b)
    end
  end
  return out
end

local function pass2_div(el)
  local classes = el.classes
  local adm_kind = nil
  local marker = "!!!"
  local default_title = "Теорема"

  if classes:includes("theorem") then
    adm_kind = "note"
    default_title = "Теорема"
  elseif classes:includes("lemma") then
    adm_kind = "note"
    default_title = "Лемма"
  elseif classes:includes("proposition") then
    adm_kind = "note"
    default_title = "Предложение"
  elseif classes:includes("corollary") then
    adm_kind = "note"
    default_title = "Следствие"
  elseif classes:includes("definition") then
    adm_kind = "info"
    default_title = "Определение"
  elseif classes:includes("axiom") then
    adm_kind = "info"
    default_title = "Условие"
  elseif classes:includes("remark") then
    adm_kind = "tip"
    default_title = "Замечание"
  elseif classes:includes("proof") then
    adm_kind = "success"
    marker = "???+"
    default_title = "Доказательство"
  elseif classes:includes("abstract") then
    adm_kind = "abstract"
    default_title = "Аннотация / Abstract"
  elseif classes:includes("thebibliography") then
    local items = pandoc.List()
    for _, blk in ipairs(el.content) do
      if blk.t == "Para" or blk.t == "Plain" then
        local inlines = blk.content
        local cur = pandoc.List()
        for idx, inl in ipairs(inlines) do
          if idx == 1 and inl.t == "Span" then
            -- skip the {9} width argument of \begin{thebibliography}{9}
          elseif inl.t == "SoftBreak" or inl.t == "LineBreak" then
            if #cur > 0 then
              items:insert({ pandoc.Plain(cur) })
              cur = pandoc.List()
            end
          else
            cur:insert(inl)
          end
        end
        if #cur > 0 then
          items:insert({ pandoc.Plain(cur) })
        end
      end
    end
    return {
      pandoc.Header(2, { pandoc.Str("Литература / References") }),
      pandoc.OrderedList(items),
    }
  elseif classes:includes("center") or classes:includes("description") or classes:includes("minipage") then
    return el.content
  elseif classes:includes("formulawhere") then
    local where_label = doc_lang == "en" and "*where:*" or "*где:*"
    local out_blocks = pandoc.List({ pandoc.Para({ pandoc.RawInline("markdown", where_label) }) })
    out_blocks:extend(el.content)
    return out_blocks
  elseif classes:includes("flushright") then
    local inner_html = pandoc.write(pandoc.Pandoc(el.content), "html")
    local wrapped = string.format(
      '<div style="text-align: right; margin: 1.5rem 0 2rem auto; max-width: 22rem; font-style: italic; line-height: 1.7;">\n%s\n</div>',
      inner_html
    )
    return pandoc.RawBlock("markdown", wrapped)
  elseif classes:includes("refsection") then
    return {}
  end

  if not adm_kind then
    return nil
  end

  local raw_blocks = pandoc.Pandoc(el.content):walk({
    Cite = pass2_cite,
    Link = pass2_link,
    Span = pass2_span,
    Str = process_str,
  }).blocks

  local header_title = default_title
  if #raw_blocks > 0 and (raw_blocks[1].t == "Para" or raw_blocks[1].t == "Plain") then
    local first_inlines = raw_blocks[1].content
    if #first_inlines >= 1 and first_inlines[1].t == "Strong" then
      local title_inlines = pandoc.List()
      title_inlines:extend(first_inlines[1].content)
      table.remove(first_inlines, 1)

      if not (classes:includes("definition") or classes:includes("axiom") or classes:includes("remark")) then
        -- Theorem/Lemma/Proposition/Corollary: body is wrapped in Emph, so any inlines before Emph belong to the optional [Title]
        while #first_inlines >= 1 and first_inlines[1].t ~= "Emph" do
          local inl = table.remove(first_inlines, 1)
          title_inlines:insert(inl)
        end
      else
        -- Definition/Axiom/Remark: body is plain text; if an optional [Title] is present, it starts with "(" right after Strong
        if #first_inlines >= 1 and first_inlines[1].t == "Space" then
          table.remove(first_inlines, 1)
        end
        if #first_inlines >= 1 and first_inlines[1].t == "Str" and first_inlines[1].text:match("^%(") then
          title_inlines:insert(pandoc.Space())
          local depth = 0
          while #first_inlines >= 1 do
            local inl = table.remove(first_inlines, 1)
            local s = pandoc.utils.stringify(inl)
            for _ in s:gmatch("%(") do depth = depth + 1 end
            for _ in s:gmatch("%)") do depth = depth - 1 end
            if depth <= 0 and inl.t == "Str" and inl.text:match("%)%.$") then
              inl.text = inl.text:gsub("%.$", "")
              title_inlines:insert(inl)
              break
            end
            title_inlines:insert(inl)
            if depth <= 0 then break end
          end
          if #first_inlines >= 1 and first_inlines[1].t == "Space" then
            table.remove(first_inlines, 1)
          end
        end
      end

      local title_md = pandoc.write(pandoc.Pandoc({ pandoc.Plain(title_inlines) }), MD_FORMAT, { wrap_text = "wrap-none" })
      title_md = localize_headword(title_md:gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", ""):gsub("%.$", ""))
      if title_md ~= "" then
        header_title = title_md
      end
    elseif classes:includes("proof") and #first_inlines >= 1 then
      local first_txt = pandoc.utils.stringify(first_inlines[1])
      if first_txt == "Proof." or first_txt == "Доказательство." then
        table.remove(first_inlines, 1)
        if #first_inlines >= 1 and first_inlines[1].t == "Space" then
          table.remove(first_inlines, 1)
        end
      end
    end
  end

  local clean_blocks = strip_outer_emph(raw_blocks)

  local id_anchor = ""
  if el.identifier and el.identifier ~= "" then
    id_anchor = string.format('<a id="%s"></a>\n', el.identifier)
  end

  local body_md = pandoc.write(pandoc.Pandoc(clean_blocks), MD_FORMAT, { wrap_text = "wrap-none" })
  local indented_lines = {}
  for line in (body_md .. "\n"):gmatch("(.-)\n") do
    if line:match("^%s*$") then
      table.insert(indented_lines, "")
    else
      table.insert(indented_lines, "    " .. line)
    end
  end

  local raw = string.format(
    '%s%s %s "%s"\n\n%s\n',
    id_anchor,
    marker,
    adm_kind,
    localize_headword(header_title):gsub('"', "'"),
    table.concat(indented_lines, "\n")
  )
  return pandoc.RawBlock("markdown", raw)
end

function Pandoc(doc)
  if doc.meta.lang then
    doc_lang = pandoc.utils.stringify(doc.meta.lang)
  elseif doc.meta.split_out_dir then
    local out_dir_str = pandoc.utils.stringify(doc.meta.split_out_dir)
    if out_dir_str:find("/en/") or out_dir_str:find("\\en\\") then
      doc_lang = "en"
    end
  end

  -- Step 1: Collect \gls definitions from Pandoc AST links
  doc = doc:walk({ Link = collect_gls_link })
  doc = doc:walk({ Para = clean_para_if_empty })

  -- Step 2: Traverse full book/paper AST in document reading order to number equations/tables and collect all labels
  current_ch = (tonumber(doc.meta.start_ch_index and pandoc.utils.stringify(doc.meta.start_ch_index)) or 1) - 1
  current_sec = 0
  current_ch_title = ""
  current_sec_title = ""

  local function walk_blocks_in_order(blocks)
    for i = 1, #blocks do
      local blk = blocks[i]
      if blk.t == "Header" then
        if blk.identifier and not (blk.identifier:match("^ch:") or blk.identifier:match("^sec:") or blk.identifier:match("^subsec:")) then
          blk.identifier = ""
        end
      end
      if blk.t == "Header" and blk.level == 1 then
        current_ch = current_ch + 1
        current_sec = 0
        register_label(blk.identifier, (doc_lang == "en" and "Ch. " or "Гл. ") .. tostring(current_ch))
      elseif blk.t == "Header" then
        if blk.level == 2 then
          current_sec = current_sec + 1
        end
        local sec_txt = current_ch > 0 and string.format("§%d.%d", current_ch, current_sec) or string.format("§%d", current_sec)
        register_label(blk.identifier, sec_txt)
      elseif blk.t == "Table" then
        pass1_table(blk)
      end

      if blk.t == "OrderedList" or blk.t == "BulletList" then
        for j = 1, #blk.content do
          blk.content[j] = walk_blocks_in_order(blk.content[j])
        end
      elseif blk.t == "Div" then
        if blk.classes and blk.classes:includes("formulawhere") then
          blk.content = strip_outer_emph(blk.content)
          blk = blk:walk({
            Span = pass1_span,
            Math = pass1_math,
            Str = process_str,
          })
          if #formula_registry > 0 then
            local w_md = pandoc.write(pandoc.Pandoc(blk.content), MD_FORMAT, { wrap_text = "wrap-none" }):gsub("^%s+", ""):gsub("%s+$", "")
            formula_registry[#formula_registry].where_md = w_md
          end
        else
          pass1_div(blk)
          blk.content = walk_blocks_in_order(blk.content)
        end
      else
        blk = blk:walk({
          Span = pass1_span,
          Math = pass1_math,
          Str = process_str,
        })
      end

      if blk.t == "Header" and blk.level == 1 then
        current_ch_title = pandoc.write(pandoc.Pandoc({ pandoc.Plain(blk.content) }), MD_FORMAT, { wrap_text = "wrap-none" }):gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", "")
        current_sec_title = ""
      elseif blk.t == "Header" and blk.level == 2 then
        current_sec_title = pandoc.write(pandoc.Pandoc({ pandoc.Plain(blk.content) }), MD_FORMAT, { wrap_text = "wrap-none" }):gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", "")
      end
      blocks[i] = blk
    end
    return blocks
  end

  doc.blocks = walk_blocks_in_order(doc.blocks)

  local split_out_dir = doc.meta.split_out_dir and pandoc.utils.stringify(doc.meta.split_out_dir) or nil
  is_multi_chapter = (split_out_dir ~= nil and split_out_dir ~= "")

  if is_multi_chapter then
    -- Split book AST by top-level chapters (`Header(1, ...)`) and resolve links per chapter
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
      active_ch = ch_idx
      local ch_doc = pandoc.Pandoc(ch_blocks):walk({
        Cite = pass2_cite,
        Link = pass2_link,
        Span = pass2_span,
        Table = pass2_table,
        Div = pass2_div,
      })
      local ch_md = pandoc.write(ch_doc, MD_FORMAT, { wrap_text = "wrap-none" })
      local out_path = string.format("%s/ch%02d.md", split_out_dir, ch_idx)
      local f = assert(io.open(out_path, "w"))
      f:write(ch_md)
      f:close()
    end

    -- Write standalone Formula Index (`formulas.md`) for this book
    if #formula_registry > 0 then
      local f_lines = {}
      if doc_lang == "en" then
        table.insert(f_lines, "# Formula Index")
        table.insert(f_lines, "")
        table.insert(f_lines, string.format("Complete index of all **%d** numbered equations in this volume (`Index -> Context -> Formula`). Click any equation number to jump directly to its derivation in the text.", #formula_registry))
      else
        table.insert(f_lines, "# Указатель формул")
        table.insert(f_lines, "")
        table.insert(f_lines, string.format("Полный указатель всех **%d** нумерованных формул тома (`Индекс -> Контекст -> Формула`). Нажмите на номер любой формулы, чтобы перейти непосредственно к её выводу в тексте главы.", #formula_registry))
      end
      table.insert(f_lines, "")

      local last_ch = -999
      for _, entry in ipairs(formula_registry) do
        if entry.ch ~= last_ch then
          last_ch = entry.ch
          local ch_file = string.format("ch%02d.md", entry.ch)
          local ch_heading = entry.ch_title ~= "" and entry.ch_title or string.format("Chapter %d", entry.ch)
          table.insert(f_lines, string.format("## [%s](%s)", ch_heading, ch_file))
          table.insert(f_lines, "")
        end
        local ch_file = string.format("ch%02d.md", entry.ch)
        local sec_badge = entry.sec > 0 and string.format("§%d.%d", entry.ch, entry.sec) or string.format("Ch. %d", entry.ch)
        local sec_desc = entry.sec_title ~= "" and (" — *" .. entry.sec_title .. "*") or ""
        table.insert(
          f_lines,
          string.format(
            "**[(%d)](%s#%s)** · %s%s · `%s`",
            entry.num,
            ch_file,
            entry.label,
            sec_badge,
            sec_desc,
            entry.all_labels
          )
        )
        table.insert(f_lines, "")
        table.insert(f_lines, "$$" .. entry.math_tex .. "$$")
        if entry.where_md and entry.where_md ~= "" then
          table.insert(f_lines, "")
          table.insert(f_lines, doc_lang == "en" and "*where:*" or "*где:*")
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
    return pandoc.Pandoc({})
  else
    active_ch = 1
    doc = doc:walk({
      Cite = pass2_cite,
      Link = pass2_link,
      Span = pass2_span,
      Table = pass2_table,
      Div = pass2_div,
    })

    local prefix_blocks = pandoc.List()
    if doc.meta.title then
      local title_doc = pandoc.Pandoc({ pandoc.Para(doc.meta.title) }):walk({ Str = process_str, Math = pass1_math })
      local title_inlines = pandoc.utils.blocks_to_inlines(title_doc.blocks)
      prefix_blocks:insert(pandoc.Header(1, title_inlines))
    end
    if doc.meta.abstract then
      local abs_doc = pandoc.Pandoc(doc.meta.abstract):walk({ Str = process_str, Math = pass1_math, Cite = pass2_cite, Link = pass2_link })
      local abs_md = pandoc.write(abs_doc, MD_FORMAT, { wrap_text = "wrap-none" })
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
