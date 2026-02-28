# **`converto`**

A fast, lightweight, and developer-friendly **Unit Converter API** built with `FastAPI`.
Supports 16 unit categories with a consistent, predictable response structure.

## 🐙 Features

- 16 unit categories — `length`, `weight`, `temperature`, `volume`, `speed`, and more
- Consistent `JSON` response structure across all endpoints
- Temperature validation — absolute zero checks per unit
- `health` check endpoint with system metrics
- Auto-generated API docs via `Swagger UI` and `ReDoc`

## 🛸 Unit Categories

| Category        | Example                       |
| --------------- | ----------------------------- |
| Length          | kilometer → mile              |
| Weight          | kilogram → pound              |
| Temperature     | celsius → fahrenheit          |
| Area            | square_meter → acre           |
| Volume          | liter → us_gallon             |
| Speed           | kilometer_per_hour → knot     |
| Time            | hour → second                 |
| Digital Storage | gigabyte → mebibyte           |
| Energy          | joule → kilocalorie           |
| Power           | watt → horsepower_mechanical  |
| Pressure        | pascal → psi                  |
| Frequency       | hertz → megahertz             |
| Force           | newton → pound_force          |
| Angle           | degree → radian               |
| Luminance       | candela_per_m2 → foot_lambert |
| Fuel Economy    | km_per_liter → mpg_us         |

## 🛠️ Tech Stack

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="60" height="40"/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg" width="60" height="40"/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vscode/vscode-original.svg" width="60" height="40"/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" width="60" height="40"/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" width="60" height="40"/>
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/bash/bash-original.svg" width="60" height="40"/>

## 🖥️ Installation

```bash
# clone the repo
git clone https://github.com/manakcodes/converto.git

# navigate to the repo
cd converto

# create virtual environment
python3 -m venv .venv

# activate venv
source .venv/bin/activate

# windows: .venv\Scripts\activate

# install dependencies via pip
pip3 install -r requirements.txt

# OR

# install via uv
uv add -r requirements.txt

# run the server
uvicorn converto.main:app --reload
```

## 🦺 API Usage

Every endpoint returns the same response shape:

**SUCCESS RESPONSE**

```json
{
  "success": true,
  "message": "SUCCESSFULLY CONVERTED centimeter to kilometer",
  "data": [2],
  "error": null,
  "timestamp": "2026-02-28T11:50:17.103862+00:00"
}
```

**ERROR RESPONSE**

```json
{
  "success": false,
  "message": "UNKNOWN UNIT 'centimeterssssssssssss' IN CATEGORY 'length'",
  "data": [null],
  "error": "UNKNOWN UNIT 'centimeterssssssssssss' IN CATEGORY 'length'",
  "timestamp": "2026-02-28T11:50:42.576696+00:00"
}
```

## 📑 API Docs

Once the server is running visit:

- `Index` → http://localhost:8000/
- `Swagger UI` → http://localhost:8000/docs
- `ReDoc` → http://localhost:8000/redoc
- `Health` → http://localhost:8000/health

## 🪾 Project Structure

```
.
├── __init__.py
├── LICENSE
├── main.py
├── pyproject.toml
├── README.md [→ you are here :)]
├── requirements.txt
├── routers
│   ├── __init__.py
│   ├── angle.py
│   ├── area.py
│   ├── digital_storage.py
│   ├── energy.py
│   ├── force.py
│   ├── frequency.py
│   ├── health.py
│   ├── length.py
│   ├── luminance.py
│   ├── power.py
│   ├── pressure.py
│   ├── speed.py
│   ├── temperature.py
│   ├── time.py
│   ├── volume.py
│   └── weight.py
├── schemas
│   ├── __init__.py
│   └── response_schema.py
├── utility
│   ├── __init__.py
│   ├── conversion.py
│   └── utility.py
└── uv.lock

4 directories, 29 files
```

## 🪪 [License](https://github.com/manakcodes/converto/blob/916a65ab66df33d6ce67703cf65b2d50c6920c6c/LICENSE)

---

<!--
## 🗺️ Roadmap

- [x] 16 unit categories
- [x] Consistent response structure
- [x] Temperature absolute zero validation
- [x] Health check endpoint
- [ ] Natural language conversion — "convert 5 feet to cm"
- [ ] Redis caching
- [ ] Rate limiting
- [ ] Deploy to Railway / Render
```
-->
