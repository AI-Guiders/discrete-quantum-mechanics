-- MkDocs Material Admonitions and Special Divs (`tools/pandoc_filter/admonitions.lua`)
-- Single Responsibility: converts theorem/lemma/definition/proof/formulawhere/flushright/bibliography Divs into MkDocs Material blocks.

local context = require("context")
local math_blocks = require("math_blocks")
local references = require("references")

local M = {}

function M.strip_outer_emph(blocks)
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
        b.content[i] = M.strip_outer_emph(item)
      end
      out:insert(b)
    else
      out:insert(b)
    end
  end
  return out
end

function M.pass1_div(el, ctx)
  if el.identifier and el.identifier ~= "" then
    local lbl_txt = el.identifier
    if #el.content > 0 and (el.content[1].t == "Para" or el.content[1].t == "Plain") then
      local first_inlines = el.content[1].content
      if #first_inlines >= 1 and first_inlines[1].t == "Strong" then
        local strong_txt = ctx:localize_headword(pandoc.utils.stringify(first_inlines[1]))
        if strong_txt ~= "" then
          lbl_txt = strong_txt
        end
      end
    end
    ctx:register_label(el.identifier, lbl_txt)
  end
  return nil
end

local ADMONITION_SPEC = {
  theorem = { kind = "note", marker = "!!!", title = "Теорема" },
  lemma = { kind = "note", marker = "!!!", title = "Лемма" },
  proposition = { kind = "note", marker = "!!!", title = "Предложение" },
  corollary = { kind = "note", marker = "!!!", title = "Следствие" },
  definition = { kind = "info", marker = "!!!", title = "Определение" },
  axiom = { kind = "info", marker = "!!!", title = "Условие" },
  remark = { kind = "tip", marker = "!!!", title = "Замечание" },
  proof = { kind = "success", marker = "???+", title = "Доказательство" },
  abstract = { kind = "abstract", marker = "!!!", title = "Аннотация / Abstract" },
}

function M.make_pass2_div(ctx)
  local pass2_cite = references.make_pass2_cite(ctx)
  local pass2_link = references.make_pass2_link(ctx)

  return function(el)
    local classes = el.classes
    if classes:includes("thebibliography") then
      local items = pandoc.List()
      for _, blk in ipairs(el.content) do
        if blk.t == "Para" or blk.t == "Plain" then
          local cur = pandoc.List()
          for idx, inl in ipairs(blk.content) do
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
      local where_label = ctx.doc_lang == "en" and "*where:*" or "*где:*"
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

    local spec = nil
    for cls_name, s in pairs(ADMONITION_SPEC) do
      if classes:includes(cls_name) then
        spec = s
        break
      end
    end
    if not spec then
      return nil
    end

    local raw_blocks = pandoc.Pandoc(el.content):walk({
      Cite = pass2_cite,
      Link = pass2_link,
      Span = references.pass2_span,
      Str = context.process_str,
    }).blocks

    local header_title = spec.title
    if #raw_blocks > 0 and (raw_blocks[1].t == "Para" or raw_blocks[1].t == "Plain") then
      local first_inlines = raw_blocks[1].content
      if #first_inlines >= 1 and first_inlines[1].t == "Strong" then
        local title_inlines = pandoc.List()
        title_inlines:extend(first_inlines[1].content)
        table.remove(first_inlines, 1)

        if not (classes:includes("definition") or classes:includes("axiom") or classes:includes("remark")) then
          while #first_inlines >= 1 and first_inlines[1].t ~= "Emph" do
            local inl = table.remove(first_inlines, 1)
            title_inlines:insert(inl)
          end
        else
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

        local title_md = pandoc.write(pandoc.Pandoc({ pandoc.Plain(title_inlines) }), context.MD_FORMAT, { wrap_text = "wrap-none" })
        title_md = ctx:localize_headword(title_md:gsub("%s+", " "):gsub("^%s+", ""):gsub("%s+$", ""):gsub("%.$", ""))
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

    local clean_blocks = math_blocks.split_display_math_blocks(M.strip_outer_emph(raw_blocks))
    local id_anchor = (el.identifier and el.identifier ~= "") and string.format('<a id="%s"></a>\n', el.identifier) or ""
    local body_md = pandoc.write(pandoc.Pandoc(clean_blocks), context.MD_FORMAT, { wrap_text = "wrap-none" })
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
      spec.marker,
      spec.kind,
      ctx:localize_headword(header_title):gsub('"', "'"),
      table.concat(indented_lines, "\n")
    )
    return pandoc.RawBlock("markdown", raw)
  end
end

return M
