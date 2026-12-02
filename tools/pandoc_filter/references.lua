-- Cross-references, citations, spans, and tables (`tools/pandoc_filter/references.lua`)
-- Single Responsibility: resolves `\ref`/`\eqref`/`\cref` links across chapters, citations, and HTML anchors.

local M = {}

function M.pass1_table(el, ctx)
  if el.identifier and el.identifier ~= "" then
    ctx.tab_counter = ctx.tab_counter + 1
    ctx:register_label(el.identifier, tostring(ctx.tab_counter))
  end
  return nil
end

function M.make_pass1_span(ctx)
  return function(el)
    if el.identifier and el.identifier ~= "" and not ctx.labels[el.identifier] then
      local lbl = el.attributes and el.attributes["label"]
      ctx:register_label(el.identifier, (lbl and lbl ~= "") and lbl or "§")
    end
    return nil
  end
end

function M.pass2_span(el)
  if el.identifier and el.identifier ~= "" then
    return { pandoc.RawInline("html", string.format('<a id="%s"></a>', el.identifier)), el }
  end
  return nil
end

function M.resolve_ref_id(ref_id, ctx)
  local info = ctx.labels[ref_id]
  if not info then
    local ax_num = ref_id:match("^ax:A(%d+)$")
    if ax_num then
      return pandoc.Math("InlineMath", "A_{" .. ax_num .. "}")
    end
    return pandoc.Str("§")
  end
  local target_url = "#" .. ref_id
  if ctx.is_multi_chapter and info.ch ~= ctx.active_ch then
    target_url = string.format("ch%02d.md#%s", info.ch, ref_id)
  end
  return pandoc.Link({ pandoc.Str(info.text) }, target_url)
end

function M.make_pass2_cite(ctx)
  return function(el)
    local parts = pandoc.List()
    parts:insert(pandoc.Str("["))
    for i, c in ipairs(el.citations) do
      if i > 1 then
        parts:insert(pandoc.Str(", "))
      end
      local target = ctx.labels["bib:" .. c.id] and ("#bib:" .. c.id) or nil
      if target then
        parts:insert(pandoc.Link({ pandoc.Str(c.id) }, target))
      else
        parts:insert(pandoc.Str(c.id))
      end
    end
    parts:insert(pandoc.Str("]"))
    return parts
  end
end

function M.make_pass2_link(ctx)
  return function(el)
    local ref_id = el.attributes and el.attributes["reference"]
    if ref_id and ref_id ~= "" then
      if ref_id:find(",") then
        local out = pandoc.List()
        local first = true
        for part in ref_id:gmatch("([^,%s]+)") do
          if not first then
            out:insert(pandoc.Str(", "))
          end
          out:insert(M.resolve_ref_id(part, ctx))
          first = false
        end
        return out
      end
      return M.resolve_ref_id(ref_id, ctx)
    end
    return nil
  end
end

function M.pass2_table(el)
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

return M
