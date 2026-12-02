-- Display math numbering, formula registry, and block isolation (`tools/pandoc_filter/math_blocks.lua`)
-- Single Responsibility: numbers equations, records them in `formula_registry`, and isolates `DisplayMath` into standalone paragraphs so `pymdownx.arithmatex` always parses `$$ ... $$` as display blocks.

local glossary = require("glossary")

local M = {}

function M.make_pass1_math(ctx)
  return function(el)
    el.text = glossary.expand_gls_and_ensuremath(el.text, ctx)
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
          ctx.eq_counter = ctx.eq_counter + 1
          found_num = ctx.eq_counter
          first_lbl = lbl
        end
        table.insert(all_lbls, lbl)
        ctx:register_label(lbl, string.format("(%d)", found_num))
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
        table.insert(ctx.formula_registry, {
          num = found_num,
          label = first_lbl,
          all_labels = table.concat(all_lbls, ", "),
          ch = ctx.current_ch,
          sec = ctx.current_sec,
          ch_title = ctx.current_ch_title,
          sec_title = ctx.current_sec_title,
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
end

local function trim_inlines(inlines)
  local start_i = 1
  local end_i = #inlines
  while start_i <= end_i and (inlines[start_i].t == "Space" or inlines[start_i].t == "SoftBreak" or inlines[start_i].t == "LineBreak") do
    start_i = start_i + 1
  end
  while end_i >= start_i and (inlines[end_i].t == "Space" or inlines[end_i].t == "SoftBreak" or inlines[end_i].t == "LineBreak") do
    end_i = end_i - 1
  end
  local res = pandoc.List()
  for k = start_i, end_i do
    res:insert(inlines[k])
  end
  return res
end

local function is_eq_anchor_inline(inl)
  return inl.t == "RawInline" and inl.format == "html" and inl.text:match('^<a id="[^"]+"></a>$') ~= nil
end

function M.split_display_math_blocks(blocks)
  local out = pandoc.List()
  for _, b in ipairs(blocks) do
    if b.t == "OrderedList" or b.t == "BulletList" then
      for i, item in ipairs(b.content) do
        b.content[i] = M.split_display_math_blocks(item)
      end
      out:insert(b)
    elseif b.t == "Div" or b.t == "BlockQuote" then
      b.content = M.split_display_math_blocks(b.content)
      out:insert(b)
    elseif b.t == "Para" or b.t == "Plain" then
      local has_display = false
      for _, inl in ipairs(b.content) do
        if inl.t == "Math" and inl.mathtype == "DisplayMath" then
          has_display = true
          break
        end
      end
      if not has_display then
        out:insert(b)
      else
        local cur = pandoc.List()
        local anchors = pandoc.List()
        for _, inl in ipairs(b.content) do
          if is_eq_anchor_inline(inl) then
            anchors:insert(inl)
          elseif inl.t == "Math" and inl.mathtype == "DisplayMath" then
            local trimmed = trim_inlines(cur)
            if #trimmed > 0 then
              out:insert(pandoc.Para(trimmed))
            end
            cur = pandoc.List()
            if #anchors > 0 then
              local a_strs = {}
              for _, a in ipairs(anchors) do
                table.insert(a_strs, a.text)
              end
              out:insert(pandoc.RawBlock("markdown", table.concat(a_strs, "")))
              anchors = pandoc.List()
            end
            out:insert(pandoc.Para({ inl }))
          else
            if #anchors > 0 then
              cur:extend(anchors)
              anchors = pandoc.List()
            end
            cur:insert(inl)
          end
        end
        if #anchors > 0 then
          cur:extend(anchors)
        end
        local trimmed = trim_inlines(cur)
        if #trimmed > 0 then
          out:insert(pandoc.Para(trimmed))
        end
      end
    else
      out:insert(b)
    end
  end
  return out
end

return M
