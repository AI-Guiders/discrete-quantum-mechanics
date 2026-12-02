-- FilterContext (`tools/pandoc_filter/context.lua`)
-- Holds document-scoped state, localization map, and label registration.

local M = {}

M.MD_FORMAT = "markdown+four_space_rule-raw_attribute-smart-multiline_tables-simple_tables-grid_tables"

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

function M.new()
  local ctx = {
    gls_symbols = {},
    labels = {},
    formula_registry = {},
    current_ch = 0,
    current_sec = 0,
    current_ch_title = "",
    current_sec_title = "",
    eq_counter = 0,
    tab_counter = 0,
    doc_lang = "ru",
    active_ch = 1,
    is_multi_chapter = false,
  }

  function ctx:localize_headword(s)
    if self.doc_lang ~= "en" then
      return s
    end
    for ru, en in pairs(EN_HEADWORD_MAP) do
      s = s:gsub("^" .. ru, en)
    end
    return s
  end

  function ctx:register_label(id, text)
    if id and id ~= "" then
      self.labels[id] = {
        ch = self.current_ch,
        text = text,
      }
    end
  end

  return ctx
end

function M.process_str(el)
  el.text = el.text:gsub("%-%-%-", "—"):gsub("%-%-", "–")
  return el
end

return M
