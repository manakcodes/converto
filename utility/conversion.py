from typing import Dict, Any

UNITS = {
    # LENGTH — base: meter
    "length": {
        "base": "meter",
        "units": {
            "meter": 1,
            "kilometer": 1000,
            "centimeter": 0.01,
            "millimeter": 0.001,
            "micrometer": 0.000001,
            "nanometer": 0.000000001,
            "mile": 1609.344,
            "yard": 0.9144,
            "foot": 0.3048,
            "inch": 0.0254,
            "nautical_mile": 1852,
            "light_year": 9.461e15,
            "astronomical_unit": 1.496e11,
            "parsec": 3.086e16,
            "furlong": 201.168,
            "chain": 20.1168,
            "fathom": 1.8288,
            "league": 4828.032,
        },
    },
    # WEIGHT / MASS — base: gram
    "weight": {
        "base": "gram",
        "units": {
            "gram": 1,
            "kilogram": 1000,
            "milligram": 0.001,
            "microgram": 0.000001,
            "tonne": 1_000_000,
            "pound": 453.592,
            "ounce": 28.3495,
            "stone": 6350.293,
            "short_ton": 907184.74,
            "long_ton": 1016046.9,
            "carat": 0.2,
            "grain": 0.06479891,
            "troy_ounce": 31.1034768,
            "troy_pound": 373.2417216,
        },
    },
    # AREA — base: square_meter
    "area": {
        "base": "square_meter",
        "units": {
            "square_meter": 1,
            "square_kilometer": 1_000_000,
            "square_centimeter": 0.0001,
            "square_millimeter": 0.000001,
            "square_mile": 2_589_988.11,
            "square_yard": 0.836127,
            "square_foot": 0.092903,
            "square_inch": 0.00064516,
            "hectare": 10_000,
            "acre": 4046.856,
            "square_furlong": 40468.564,
        },
    },
    # VOLUME — base: liter
    "volume": {
        "base": "liter",
        "units": {
            "liter": 1,
            "milliliter": 0.001,
            "cubic_meter": 1000,
            "cubic_centimeter": 0.001,
            "cubic_inch": 0.016387,
            "cubic_foot": 28.3168,
            "cubic_yard": 764.555,
            "us_teaspoon": 0.00492892,
            "us_tablespoon": 0.0147868,
            "us_fluid_ounce": 0.0295735,
            "us_cup": 0.236588,
            "us_pint": 0.473176,
            "us_quart": 0.946353,
            "us_gallon": 3.78541,
            "uk_teaspoon": 0.00591939,
            "uk_tablespoon": 0.0177582,
            "uk_fluid_ounce": 0.0284131,
            "uk_cup": 0.284131,
            "uk_pint": 0.568261,
            "uk_quart": 1.13652,
            "uk_gallon": 4.54609,
            "drop": 0.00005,
            "dash": 0.0006161,
            "pinch": 0.000308,
        },
    },
    # SPEED — base: meter_per_second
    "speed": {
        "base": "meter_per_second",
        "units": {
            "meter_per_second": 1,
            "kilometer_per_hour": 0.277778,
            "mile_per_hour": 0.44704,
            "foot_per_second": 0.3048,
            "knot": 0.514444,
            "mach": 340.29,
            "speed_of_light": 299_792_458,
        },
    },
    # TIME — base: second
    "time": {
        "base": "second",
        "units": {
            "second": 1,
            "millisecond": 0.001,
            "microsecond": 0.000001,
            "nanosecond": 0.000000001,
            "minute": 60,
            "hour": 3600,
            "day": 86400,
            "week": 604800,
            "fortnight": 1_209_600,
            "month": 2_628_000,
            "year": 31_536_000,
            "leap_year": 31_622_400,
            "decade": 315_360_000,
            "century": 3_153_600_000,
            "millennium": 31_536_000_000,
        },
    },
    # DIGITAL STORAGE — base: byte
    "digital_storage": {
        "base": "byte",
        "units": {
            "bit": 0.125,
            "byte": 1,
            "kilobyte": 1_000,
            "megabyte": 1_000_000,
            "gigabyte": 1_000_000_000,
            "terabyte": 1_000_000_000_000,
            "petabyte": 1_000_000_000_000_000,
            "exabyte": 1_000_000_000_000_000_000,
            "kibibyte": 1_024,
            "mebibyte": 1_048_576,
            "gibibyte": 1_073_741_824,
            "tebibyte": 1_099_511_627_776,
            "pebibyte": 1_125_899_906_842_624,
        },
    },
    # ENERGY — base: joule
    "energy": {
        "base": "joule",
        "units": {
            "joule": 1,
            "kilojoule": 1000,
            "megajoule": 1_000_000,
            "calorie": 4.184,
            "kilocalorie": 4184,
            "watt_hour": 3600,
            "kilowatt_hour": 3_600_000,
            "megawatt_hour": 3_600_000_000,
            "btu": 1055.06,
            "electronvolt": 1.602e-19,
            "foot_pound": 1.35582,
            "erg": 0.0000001,
            "therm": 105_480_400,
        },
    },
    # POWER — base: watt
    "power": {
        "base": "watt",
        "units": {
            "watt": 1,
            "kilowatt": 1000,
            "megawatt": 1_000_000,
            "gigawatt": 1_000_000_000,
            "milliwatt": 0.001,
            "horsepower_mechanical": 745.7,
            "horsepower_metric": 735.499,
            "btu_per_hour": 0.29307,
            "foot_pound_per_second": 1.35582,
            "calorie_per_second": 4.184,
        },
    },
    # PRESSURE — base: pascal
    "pressure": {
        "base": "pascal",
        "units": {
            "pascal": 1,
            "kilopascal": 1000,
            "megapascal": 1_000_000,
            "bar": 100_000,
            "millibar": 100,
            "psi": 6894.76,
            "atmosphere": 101_325,
            "torr": 133.322,
            "mmhg": 133.322,
            "inhg": 3386.39,
            "kgf_per_cm2": 98066.5,
        },
    },
    # FREQUENCY — base: hertz
    "frequency": {
        "base": "hertz",
        "units": {
            "hertz": 1,
            "kilohertz": 1_000,
            "megahertz": 1_000_000,
            "gigahertz": 1_000_000_000,
            "terahertz": 1_000_000_000_000,
            "rpm": 0.016667,
            "rps": 1,
            "millihertz": 0.001,
        },
    },
    # ANGLE — base: degree
    "angle": {
        "base": "degree",
        "units": {
            "degree": 1,
            "radian": 57.2958,
            "gradian": 0.9,
            "arcminute": 0.016667,
            "arcsecond": 0.000278,
            "turn": 360,
            "milliradian": 0.057296,
        },
    },
    # FORCE — base: newton
    "force": {
        "base": "newton",
        "units": {
            "newton": 1,
            "kilonewton": 1000,
            "pound_force": 4.44822,
            "ounce_force": 0.278014,
            "dyne": 0.00001,
            "kgf": 9.80665,
            "poundal": 0.138255,
        },
    },
    # LUMINANCE — base: candela_per_m2
    "luminance": {
        "base": "candela_per_m2",
        "units": {
            "candela_per_m2": 1,
            "nit": 1,
            "foot_lambert": 3.42626,
            "lambert": 3183.099,
            "stilb": 10_000,
            "apostilb": 0.31831,
        },
    },
}


TEMPERATURE_TO_CELSIUS = {
    "celsius": lambda x: x,
    "fahrenheit": lambda x: (x - 32) * 5 / 9,
    "kelvin": lambda x: x - 273.15,
    "rankine": lambda x: (x - 491.67) * 5 / 9,
}

TEMPERATURE_FROM_CELSIUS = {
    "celsius": lambda x: x,
    "fahrenheit": lambda x: (x * 9 / 5) + 32,
    "kelvin": lambda x: x + 273.15,
    "rankine": lambda x: (x + 273.15) * 9 / 5,
}

TEMPERATURE_TO_CELSIUS = {
    "celsius": lambda x: x,
    "fahrenheit": lambda x: (x - 32) * 5 / 9,
    "kelvin": lambda x: x - 273.15,
    "rankine": lambda x: (x - 491.67) * 5 / 9,
}

TEMPERATURE_FROM_CELSIUS = {
    "celsius": lambda x: x,
    "fahrenheit": lambda x: (x * 9 / 5) + 32,
    "kelvin": lambda x: x + 273.15,
    "rankine": lambda x: (x + 273.15) * 9 / 5,
}


ABSOLUTE_ZERO = {
    "celsius": -273.15,
    "fahrenheit": -459.67,
    "kelvin": 0,
    "rankine": 0,
}

VALID_UNITS = list(TEMPERATURE_TO_CELSIUS.keys())


def convert_to(
    unit_category: str, value_to_be_converted: float, from_unit: str, to_unit: str
) -> Dict[Any, Any]:

    if unit_category not in UNITS:
        raise ValueError(f"UNKNOWN CATEGORY: {unit_category}")

    if unit_category == "temperature":
        if from_unit not in TEMPERATURE_TO_CELSIUS:
            raise ValueError(f"UNKNOWN TEMPERATURE UNIT: {from_unit}")
        if to_unit not in TEMPERATURE_FROM_CELSIUS:
            raise ValueError(f"UNKNOWN TEMPERATURE UNIT: {to_unit}")

        in_celsius = TEMPERATURE_TO_CELSIUS[from_unit](value_to_be_converted)
        return round(TEMPERATURE_FROM_CELSIUS[to_unit](in_celsius), 6)

    units = UNITS[unit_category]["units"]

    if from_unit not in units:
        return {
            "result": None,
            "message": f"UNKNOWN UNIT '{from_unit}' IN CATEGORY '{unit_category}'",
        }
    if to_unit not in units:
        return {
            "result": None,
            "message": f"UNKNOWN UNIT '{to_unit}' IN CATEGORY '{unit_category}'",
        }

    value_in_base = value_to_be_converted * units[from_unit]
    result = value_in_base / units[to_unit]

    return {"result": round(result, 4), "message": "SUCCESS"}


def convert_temperature(
    temperature_value: float, temperature_from_unit: str, temperature_to_unit: str
) -> Dict[Any, Any]:

    if temperature_from_unit not in VALID_UNITS:
        return {
            "result": None,
            "message": f"UNKNOWN TEMPERATURE UNIT: '{temperature_from_unit}'",
        }

    if temperature_to_unit not in VALID_UNITS:
        return {
            "result": None,
            "message": f"UNKNOWN TEMPERATURE UNIT: '{temperature_to_unit}'",
        }

    if temperature_value < ABSOLUTE_ZERO[temperature_from_unit]:
        return {
            "result": None,
            "message": f"VALUE {temperature_value} IS BELOW ABSOLUTE ZERO FOR {temperature_from_unit.upper()} ({ABSOLUTE_ZERO[temperature_from_unit]})",
        }

    in_celsius = TEMPERATURE_TO_CELSIUS[temperature_from_unit](temperature_value)
    result = round(TEMPERATURE_FROM_CELSIUS[temperature_to_unit](in_celsius), 6)

    if result < ABSOLUTE_ZERO[temperature_to_unit]:
        return {
            "result": None,
            "message": f"RESULT {result} IS BELOW ABSOLUTE ZERO FOR {temperature_to_unit.upper()} ({ABSOLUTE_ZERO[temperature_to_unit]})",
        }

    return {
        "result": result,
        "message": "SUCCESS",
    }
