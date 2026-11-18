-- Conserva las ecuaciones en PPTX como texto matemático Unicode completo.
-- El escritor PPTX de Pandoc 3.7 simplifica TeX y puede omitir símbolos.

local commands = {
  alpha = "α", sigma = "σ", partial = "∂", Delta = "Δ",
  approx = "≈", times = "×", to = "→", pm = "±",
  cdot = "·", infty = "∞", sqrt = "√", ln = " ln",
  ldots = "…", vert = "|"
}

local function matching_brace(s, start)
  local depth = 0
  for i = start, #s do
    local ch = s:sub(i, i)
    if ch == "{" then depth = depth + 1 end
    if ch == "}" then
      depth = depth - 1
      if depth == 0 then return i end
    end
  end
  return nil
end

local function unwrap_command(s, command)
  local needle = "\\" .. command .. "{"
  while true do
    local a = s:find(needle, 1, true)
    if not a then break end
    local open = a + #needle - 1
    local close = matching_brace(s, open)
    if not close then break end
    s = s:sub(1, a - 1) .. s:sub(open + 1, close - 1) .. s:sub(close + 1)
  end
  return s
end

local function fractions(s)
  while true do
    local a = s:find("\\frac{", 1, true)
    if not a then break end
    local nopen = a + 5
    local nclose = matching_brace(s, nopen)
    if not nclose or s:sub(nclose + 1, nclose + 1) ~= "{" then break end
    local dopen = nclose + 1
    local dclose = matching_brace(s, dopen)
    if not dclose then break end
    local numerator = s:sub(nopen + 1, nclose - 1)
    local denominator = s:sub(dopen + 1, dclose - 1)
    s = s:sub(1, a - 1) .. "(" .. numerator .. ")/(" .. denominator .. ")" .. s:sub(dclose + 1)
  end
  return s
end

local function convert(tex)
  tex = fractions(tex)
  tex = unwrap_command(tex, "mathrm")
  tex = unwrap_command(tex, "text")
  tex = unwrap_command(tex, "operatorname")
  tex = tex:gsub("\\begin{[^}]+}", "")
  tex = tex:gsub("\\end{[^}]+}", "")
  tex = tex:gsub("\\left%.", ""):gsub("\\right|", "|")
  tex = tex:gsub("\\left", ""):gsub("\\right", "")
  tex = tex:gsub("\\ ", " ")
  tex = tex:gsub("\\!", ""):gsub("\\,", " "):gsub("\\;", " ")
  tex = tex:gsub("\\qquad", "    "):gsub("\\quad", "  ")
  tex = tex:gsub("\\%%", function() return "%" end)
  tex = tex:gsub("\\([A-Za-z]+)", function(name)
    return commands[name] or name
  end)
  tex = tex:gsub("\\\\", " ; ")
  tex = tex:gsub("&", "")
  tex = tex:gsub("%^{([^}]+)}", "^(%1)")
  tex = tex:gsub("_{([^}]+)}", "_(%1)")
  tex = tex:gsub("[{}]", "")
  tex = tex:gsub("%s+", " ")
  return tex
end

function Math(el)
  return pandoc.Str(convert(el.text))
end
