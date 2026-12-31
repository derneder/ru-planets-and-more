-- Переводим только знакомые подписи. Если другой мод уже изменил исходную
-- строку, оставляем его вариант. При отсутствии перевода Factorio выберет
-- исходный текст через оператор «?».
local function replace_key(kind, name, field, original, translation)
  local prototype = data.raw[kind] and data.raw[kind][name]
  local old = prototype and prototype[field]
  if type(old) == "table" and #old == 1 and old[1] == original then
    prototype[field] = {"?", {translation}, old}
  end
end

-- Два разных предмета ссылаются на одно и то же описание.
local function equipment(name)
  replace_key("item", name, "localised_description",
    "equipment-description.energy-absorber-equipment", "equipment-description." .. name)
end

if mods.Krastorio2 then equipment("kr-energy-absorber-equipment") end
if mods["Krastorio2-spaced-out"] then equipment("kr-cargo-expansion-equipment") end

if mods.pipe_plus then
  local function control(name, text)
    local input = data.raw["custom-input"] and data.raw["custom-input"][name]
    local old = input and input.localised_name
    if type(old) == "table" and #old == 2 and old[1] == "" and old[2] == text then
      input.localised_name = {"?", {"controls." .. name}, old}
    end
  end
  control("pipeplus-rotate-right", "Rotate Clockwise")
  control("pipeplus-rotate-left", "Rotate CounterClockwise")
  control("pipeplus-rotate-underground-right", "Rotate Underground Clockwise")
  control("pipeplus-rotate-underground-left", "Rotate Underground CounterClockwise")
  control("pipeplus-add-connection", "Add Connection")
  control("pipeplus-remove-connection", "Remove Connection")
end

if mods.Construction_Drones_Forked then
  local function shortcut(name, text)
    local button = data.raw.shortcut and data.raw.shortcut[name]
    if button and button.localised_name == text then
      button.localised_name = {"?", {"rpam-shortcut." .. name}, text}
    end
  end
  shortcut("construction-drone-toggle", "Toggle Construction drones")
  shortcut("drone-repair-toggle", "Toggle Construction Drone Repairs")
end

-- У этих вариантов прототипов ссылка ведёт на отсутствующее описание.
-- Не добавляем ключи в общие разделы базовой игры.
if mods["Cerys-Moon-of-Fulgora"] then
  replace_key("tile", "cerys-foundation", "localised_description",
    "tile-description.foundation", "item-description.foundation")
  replace_key("tile", "cerys-ice-platform", "localised_description",
    "tile-description.ice-platform", "item-description.ice-platform")
end
if mods.PlanetsLib then
  replace_key("tile", "planetslib-empty-space", "localised_description",
    "tile-description.empty-space", "rpam-description.planetslib-empty-space")
end
for _, owner in ipairs({"maraxsis", "rubia"}) do
  if mods[owner] then
    local name = owner .. "-rocket-silo-rocket"
    replace_key("rocket-silo-rocket", name, "localised_name",
      "entity-name.rocket-silo-rocket", "rpam-name." .. name)
    replace_key("rocket-silo-rocket", name, "localised_description",
      "entity-description.rocket-silo-rocket", "rpam-description." .. name)
  end
end

local function recipe_description(name, old_item)
  replace_key("recipe", name, "localised_description",
    "item-description." .. old_item, "rpam-description." .. name)
end

if mods["planetaris-arig"] then
  replace_key("item", "planetaris-arig-roboport", "localised_description",
    "item-description.roboport", "entity-description.roboport")
  recipe_description("planetaris-sulfur", "sulfur")
  recipe_description("planetaris-plastic-bar", "plastic-bar")
  recipe_description("planetaris-carbon", "carbon")
  recipe_description("planetaris-arig-rocket-part", "rocket-part")
end
if mods["planetaris-hyarion"] then
  recipe_description("planetaris-hyarion-rocket-part", "rocket-part")
  recipe_description("planetaris-promethium-science-pack", "promethium-science-pack")
end
if mods["planetaris-tellus"] then
  recipe_description("planetaris-tellus-rocket-part", "rocket-part")
  recipe_description("planetaris-copper-bacteria", "copper-description")
end
if mods.rubia then
  recipe_description("rubia-bio-utility-science-pack", "utility-science-pack")
end

-- Эти моды записывают в Факториопедию английский текст без ключа.
-- Сверка начала исходной строки защищает от изменений в новых версиях.
-- У альтернативных рецептов и вариантов для Cubium есть общие описания.
local function factoriopedia(name, prefix, key)
  local recipe = data.raw.recipe[name]
  local old = recipe and recipe.factoriopedia_description
  if type(old) == "string" and old:sub(1, #prefix) == prefix then
    recipe.factoriopedia_description = {"?", {"rpam-factoriopedia." .. (key or name)}, old}
  end
end

if mods.corrundum then
  factoriopedia("electrochemical-science-pack", "Sulfur based science")
  factoriopedia("platinum-plate", "Refine platinum from")
  factoriopedia("platinum-plate-production-alt", "Refine platinum from", "platinum-plate")
  factoriopedia("catalytic-chemical-plant", "Produce a chemical")
  factoriopedia("pressurized-acid-neutralization", "Even higher pressures")
  factoriopedia("pressurized-acid-neutralization-alt", "We need more")
  factoriopedia("dilute-acid-neutralization", "We get enough")
  factoriopedia("destructive-dilute-acid-neutralization", "Heat the water,")
  factoriopedia("petroleum-alkylation", "Large amounts of")
  factoriopedia("light-oil-alkylation", "Large amounts of")
  factoriopedia("sulfur-combustion", "Burning sulfur lets")
  factoriopedia("hydrogen-sulfide", "With a platinum")
  factoriopedia("sulfur-reduction", "Sulfur is reduced")
  factoriopedia("sulfurous-oxidation", "In the presence")
  factoriopedia("hydrogen-sulfide-combustion", "Combustion of hydrogen")
  factoriopedia("chalcopyrite-refining", "Chalcopyrite is FeCuS.")
  factoriopedia("reactive-displacement", "Iron is more")
  factoriopedia("super-saturated-displacement", "We can coax")
  factoriopedia("kinetic-reactive-displacement", "More iron to")
  factoriopedia("sulfuric-acid-dilution", "Add acid to")
  factoriopedia("sulfuric-acid-concentration", "We spend alot")
  factoriopedia("sulfuric-acid-concentration-alt", "We spend alot")
  factoriopedia("calcium-sulfate-production-alt", "Sulfur-dioxide and calcium")
  factoriopedia("stone-production", "Stone is represented")
  factoriopedia("asphalt-c", "We condense heavy")
  factoriopedia("asphalt-c-alt", "We can also")
  factoriopedia("concrete-production-from-asphalt", "Asphalt and stone")
  factoriopedia("electrochemical-science-pack-cubic", "Sulfur based science", "electrochemical-science-pack")
  if mods.Igrys then
    factoriopedia("igrys-electrochemical-science-pack-enhanced", "Sulfur based science", "electrochemical-science-pack")
  end
end

if mods.secretas then
  factoriopedia("gold-plate", "Refine gold from")
  factoriopedia("gold-plate-alt", "Refine gold from", "gold-plate")
  factoriopedia("golden-science-pack", "Refine gold into")
  factoriopedia("golden-science-pack-cubic", "Refine gold into", "golden-science-pack")
  if mods.Igrys then
    factoriopedia("igrys-golden-science-pack-enhanced", "Refine gold into", "golden-science-pack")
  end

  -- «Металл и звёзды» заново определяет ту же выплавку, без подписи.
  local gold = data.raw.recipe["gold-plate"]
  if mods["metal-and-stars-beomyo"] and gold and not gold.factoriopedia_description
      and gold.icon == "__metal-and-stars-beomyo-graphics__/graphics/icons/common-prototypes/items/gold-ingot.png"
      and gold.ingredients and gold.ingredients[1] and gold.ingredients[1].name == "gold-ore" then
    gold.factoriopedia_description = {"?", {"rpam-factoriopedia.gold-plate"}, ""}
  end
end

-- Flare Stack создаёт рецепты из списка загруженных объектов, в том числе
-- из других модов. Сверяем подгруппу, ингредиент, имя рецепта и подпись.
if mods["Flare Stack"] then
  for name, recipe in pairs(data.raw.recipe) do
    local group = recipe.subgroup
    local old = recipe.localised_name
    if (group == "flare-incineration-fluid" or group == "flare-incineration-items")
        and type(old) == "string" then
      local input = recipe.ingredients and recipe.ingredients[1]
      local id = input and input.name
      -- Krastorio 2 может заменить ингредиент, оставив исходное имя
      -- рецепта. В подпись подставляем название нового ингредиента.
      local fluid_name = old:match("^(.+) flaring$")
      if id and group == "flare-incineration-fluid" and input.type == "fluid"
          and fluid_name and name == fluid_name .. "-flaring" then
        local fluid = data.raw.fluid[id]
        local label = fluid and fluid.localised_name or {"fluid-name." .. id}
        recipe.localised_name = {"?", {"rpam-flare.flaring", label}, old}
      elseif id and group == "flare-incineration-items" and input.type == "item" then
        local kind, original = old:match("^%(([%w%-]+)%) (.+) incineration$")
        if kind and name == kind .. "-" .. original .. "-incineration" then
          local item = data.raw[kind] and data.raw[kind][id]
          local label = item and item.localised_name or {"?", {"item-name." .. id}, {"entity-name." .. id}, id}
          recipe.localised_name = {"?", {"rpam-flare.incineration", label}, old}
        end
      end
    end
  end
end
