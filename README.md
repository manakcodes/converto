# **`converto`**

A fast, minimal, lightweight and developer-friendly **Unit Conversion API** built with `FastAPI`.  
Supports multiple real-world conversion domains with a **consistent response structure**, robust validation, and scalable architecture.

---

## 🐙 Live Demo

🔗 **Base URL**: https://converto.onrender.com

#### 🚨 **Hosting Note**

**Hosted on Render free tier — if the API hasn't been visited recently, it may take **30–60 seconds** to wake up on the first request.  
Subsequent requests respond instantly.**

---

## 🔗 **Quick Links**

| Link                  | Description                       |
| --------------------- | --------------------------------- |
| 🏠 Index              | Overview of all routes            |
| 🩺 Health Status      | Server health + system info       |
| 🏓 Ping               | Lightweight alive check           |
| 🧪 Response Reference | Success & failure response format |
| 📖 Swagger UI         | Interactive API docs              |

---

## 🛸 **Features**

- ⚡ 100+ unit conversion endpoints across multiple domains
- 📦 Modular router-based architecture
- 📐 Consistent JSON response structure across all endpoints
- 🛡️ Input validation — safe failures, no crashes
- 🔁 Bidirectional conversions (e.g., km ↔ mile)
- 📊 Real-world unit coverage (engineering + daily use)
- 📄 Auto-generated docs via Swagger & ReDoc

---

## 🗂️ Domains

| Domain          | Example Conversion            |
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
| Power           | watt → horsepower             |
| Pressure        | pascal → psi                  |
| Frequency       | hertz → megahertz             |
| Force           | newton → pound_force          |
| Angle           | degree → radian               |
| Luminance       | candela_per_m2 → foot_lambert |
| Fuel Economy    | km_per_liter → mpg_us         |

---

## 🛠️ **Tech Stack Used**

<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/fastapi/fastapi-original.svg" width="60" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/python/python-original.svg" width="60" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/bash/bash-original.svg" width="60" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/vscode/vscode-original.svg" width="60" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/git/git-original.svg" width="60" />
<img src="https://cdn.jsdelivr.net/gh/devicons/devicon/icons/github/github-original.svg" width="60" />

---

# 📦 **Installation**

```bash
# clone repo
git clone https://github.com/manakcodes/converto.git

# move into project
cd converto

# create virtual env
python3 -m venv .venv

# activate (mac/linux)
source .venv/bin/activate

# activate (windows)
.venv\Scripts\activate

# install dependencies
pip install -r requirements.txt

# OR using uv
uv add -r requirements.txt

# run server
uvicorn converto.main:app --reload --port 8000
```

---

## 📑 **API Docs**

Once the server is running visit:

- Index → http://localhost:8000/
- Health → http://localhost:8000/health
- Health Ping → http://localhost:8000/health/ping
- Test → http://localhost:8000/test

---

## 🦭 **API Usage**

Every endpoint returns the same response shape:

### ✅ SUCCESS RESPONSE

```json
{
  "success": true,
  "message": "SUCCESSFULLY CONVERTED centimeter to kilometer",
  "data": [2],
  "error": null,
  "timestamp": "2026-02-28T11:50:17.103862+00:00"
}
```

### ❌ ERROR RESPONSE

```json
{
  "success": false,
  "message": "UNKNOWN UNIT 'centimeterssssssssssss' IN CATEGORY 'length'",
  "data": [null],
  "error": "UNKNOWN UNIT 'centimeterssssssssssss' IN CATEGORY 'length'",
  "timestamp": "2026-02-28T11:50:42.576696+00:00"
}
```

---

## 🪾 **Project Tree**

```bash
.
├── __init__.py
├── __pycache__
│   ├── __init__.cpython-314.pyc
│   └── main.cpython-314.pyc
├── LICENSE
├── main.py
├── pyproject.toml
├── README.md
├── requirements.txt
├── routers
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-314.pyc
│   │   ├── angle.cpython-314.pyc
│   │   ├── area.cpython-314.pyc
│   │   ├── digital_storage.cpython-314.pyc
│   │   ├── energy.cpython-314.pyc
│   │   ├── force.cpython-314.pyc
│   │   ├── frequency.cpython-314.pyc
│   │   ├── health.cpython-314.pyc
│   │   ├── length.cpython-314.pyc
│   │   ├── luminance.cpython-314.pyc
│   │   ├── power.cpython-314.pyc
│   │   ├── pressure.cpython-314.pyc
│   │   ├── speed.cpython-314.pyc
│   │   ├── temperature.cpython-314.pyc
│   │   ├── test.cpython-314.pyc
│   │   ├── time.cpython-314.pyc
│   │   ├── volume.cpython-314.pyc
│   │   └── weight.cpython-314.pyc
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
│   ├── test.py
│   ├── time.py
│   ├── volume.py
│   └── weight.py
├── schemas
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-314.pyc
│   │   └── response_schema.cpython-314.pyc
│   └── response_schema.py
├── utility
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-314.pyc
│   │   ├── conversion.cpython-314.pyc
│   │   └── utility.cpython-314.pyc
│   ├── conversion.py
│   └── utility.py
└── uv.lock

8 directories, 55 files

```

---

## 🪪 [LICENSE](https://github.com/manakcodes/converto/blob/366167276c385c72937a9e517ced967ee0889152/LICENSE)
