-- Glossary symbol collection and macro expansion (`tools/pandoc_filter/glossary.lua`)
-- Single Responsibility: collects `\newnotationentry` definitions (`glsdef:<id>`) and expands `\GLS{<id>}` / `\ensuremath{...}`.

local M = {}

function M.collect_gls_links(doc, ctx)
  doc = doc:walk({
    Link = function(el)
      local id = el.target:match("^glsdef:(.+)$")
      if id then
        for _, inl in ipairs(el.content) do
          if inl.t == "Math" then
            ctx.gls_symbols[id] = inl.text
          end
        end
        return {}
      end
      return nil
    end,
  })
  doc = doc:walk({
    Para = function(el)
      for _, inl in ipairs(el.content) do
        if inl.t ~= "SoftBreak" and inl.t ~= "Space" then
          return nil
        end
      end
      return {}
    end,
  })
  return doc
end

function M.expand_gls_and_ensuremath(s, ctx)
  local changed = true
  while changed do
    changed = false
    local next_s, n1 = s:gsub("{\\GLS{([^}]+)}}", function(id)
      return " " .. (ctx.gls_symbols[id] or id) .. " "
    end)
    s = next_s
    local next_s2, n2 = s:gsub("\\GLS{([^}]+)}", function(id)
      return " " .. (ctx.gls_symbols[id] or id) .. " "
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
  s = s:gsub("\\boldsymbol", "\\mathbf")
  s = s:gsub("^%s+", ""):gsub("%s+$", "")
  return s
end

return M
