-- Pipe Plus задаёт подпись прямо в Lua. Сохраняем значок и исходный текст
-- для остальных языков. Значения настройки и порядок вариантов не меняются.
if mods.pipe_plus then
  local settings = data.raw["string-setting"]
  local setting = settings and settings["direct-placement"]
  local old = setting and setting.localised_name
  if type(old) == "table" and #old == 3 and old[1] == ""
      and old[2] == "[item=pipe-to-ground]" and old[3] == " Use mode:" then
    setting.localised_name = {"?", {"mod-setting-name.direct-placement"}, old}
  end
end
