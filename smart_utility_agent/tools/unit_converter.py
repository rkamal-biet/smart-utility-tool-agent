from langchain_core.tools import tool

# a small lookup table: unit name -> (category, factor to convert into the BASE unit of that category)
# e.g. for length, the base unit is metre. 1 km = 1000 m, so km's factor is 1000.
_unit_factors = {
    # length (base unit = metre)
    "km": ("length", 1000), "kilometer": ("length", 1000), "kilometers": ("length", 1000),
    "kilometre": ("length", 1000), "kilometres": ("length", 1000),
    "m": ("length", 1), "meter": ("length", 1), "meters": ("length", 1),
    "metre": ("length", 1), "metres": ("length", 1),
    "cm": ("length", 0.01), "centimeter": ("length", 0.01), "centimeters": ("length", 0.01),
    "mile": ("length", 1609.34), "miles": ("length", 1609.34),
    "yard": ("length", 0.9144), "yards": ("length", 0.9144),
    "foot": ("length", 0.3048), "feet": ("length", 0.3048), "ft": ("length", 0.3048),
    "inch": ("length", 0.0254), "inches": ("length", 0.0254),

    # weight (base unit = kilogram)
    "kg": ("weight", 1), "kilogram": ("weight", 1), "kilograms": ("weight", 1),
    "g": ("weight", 0.001), "gram": ("weight", 0.001), "grams": ("weight", 0.001),
    "lb": ("weight", 0.453592), "lbs": ("weight", 0.453592),
    "pound": ("weight", 0.453592), "pounds": ("weight", 0.453592),

    # volume (base unit = litre)
    "l": ("volume", 1), "liter": ("volume", 1), "liters": ("volume", 1),
    "litre": ("volume", 1), "litres": ("volume", 1),
    "ml": ("volume", 0.001), "milliliter": ("volume", 0.001), "milliliters": ("volume", 0.001),
    "gallon": ("volume", 3.78541), "gallons": ("volume", 3.78541),
}


@tool
def convert_units(value: float, from_unit: str, to_unit: str) -> str:
    """Use this tool whenever the user wants to convert a value from one
    unit to another - length (km, miles, meters, feet...), weight
    (kg, lb, gram...), volume (liter, gallon...) or temperature
    (Celsius <-> Fahrenheit). Never do a unit conversion in your head -
    always call this tool.
    """
    f, t = from_unit.strip().lower(), to_unit.strip().lower()

    # temperature is handled separately because it's not just a multiply
    temperature_units = {"celsius", "c", "fahrenheit", "f"}
    if f in temperature_units and t in temperature_units:
        if f.startswith("c") and t.startswith("f"):
            result = (value * 9 / 5) + 32
        elif f.startswith("f") and t.startswith("c"):
            result = (value - 32) * 5 / 9
        else:
            result = value
        return f"{value} {from_unit} = {round(result, 2)} {to_unit}"

    if f not in _unit_factors or t not in _unit_factors:
        return f"Sorry, I don't know how to convert '{from_unit}' to '{to_unit}'."

    from_category, from_factor = _unit_factors[f]
    to_category, to_factor = _unit_factors[t]

    if from_category != to_category:
        return f"'{from_unit}' and '{to_unit}' measure different things, I can't convert between them."

    # step 1: turn the value into the base unit
    # step 2: turn the base unit value into the target unit
    value_in_base_unit = value * from_factor
    result = value_in_base_unit / to_factor

    return f"{value} {from_unit} = {round(result, 4)} {to_unit}"
