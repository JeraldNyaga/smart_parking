# Smart Parking Slot Allocation API

A rule-driven REST API built with **FastAPI**, **SQLAlchemy**, and **SQLite** to manage parking slots and vehicles while enforcing real-world constraints, state transitions, and strict API contracts.

---

## Overview

This project is intentionally **not a CRUD tutorial**. It focuses on:

- Separation of concerns between API contracts, persistence, and business rules
- Rule-driven logic and state-based operations
- Strong validation and explicit error handling
- Testable services independent of FastAPI

Tech stack:

- FastAPI
- Pydantic v2
- SQLAlchemy ORM
- SQLite
- Uvicorn
- OpenAPI / Swagger

---

## Table of Contents

- [Problem Statement](#problem-statement)  
- [Key Design Principles](#key-design-principles)  
- [Domain Rules](#domain-rules)  
- [API Endpoints](#api-endpoints)  
- [Project Structure](#project-structure)  
- [Run Locally](#run-locally)  
- [Possible Extensions](#possible-extensions)  
- [Author & License](#author--license)

---

## Problem Statement

Design an API for a smart parking system that can:

- Register parking slots (small / medium / large)
- Automatically assign the best available slot to a vehicle
- Prevent invalid state transitions (double parking, exiting twice, deleting occupied slots)
- Track vehicle entry and exit times
- Expose a clear, validated REST API with proper HTTP semantics

---

## Key Design Principles

- Separation of concerns:
  - `schemas` → API contracts & validation
  - `models` → database persistence
  - `services` → business logic (framework-agnostic)
  - `routes` → HTTP orchestration
- Rule-driven logic (not naive CRUD)
- Strict request/response validation
- Explicit domain exceptions and HTTP mapping
- Testable services that do not depend on FastAPI

---

## Domain Rules

### Slot rules
- Slot IDs follow the format `A-01`, `B-12` (validated)
- Sizes: `small`, `medium`, `large`
- Occupied slots cannot be deleted

### Vehicle rules
- Vehicles identified by `plate_number` (uppercase + regex validation)
- A vehicle:
  - Cannot be parked twice
  - Must be assigned a compatible slot
  - Cannot exit more than once

### Compatibility matrix

| Vehicle | Allowed Slot Sizes        |
|--------:|--------------------------|
| bike    | small, medium, large     |
| car     | medium, large            |
| truck   | large                    |

---

## API Endpoints (high level)

Parking slots
- `POST /slots` — create a parking slot
- `GET /slots` — list slots (filter by availability & size)
- `DELETE /slots/{slot_id}` — delete a slot (only if free)

Parking flow
- `POST /parking/park` — park a vehicle (auto-assign best slot)
- `PUT /parking/exit/{plate_number}` — exit a vehicle and free its slot

Interactive docs:
- Swagger UI: `/docs`
- ReDoc: `/redoc`

A static OpenAPI spec is included as `openapi.json`.

---

## Project Structure

app/
- main.py — application entry point
- database.py — DB engine & session management
- models.py — SQLAlchemy ORM models
- schemas.py — Pydantic v2 schemas
- services.py — business logic (framework-agnostic)
- exceptions.py — domain exceptions
- routes/
  - parking.py — parking & exit routes
  - slots.py — parking slot routes

openapi.json — exported OpenAPI specification

---

## Run locally

1. Clone and enter repo
```bash
git clone https://github.com/yourusername/smart-parking-api.git
cd smart-parking-api
```

2. Create & activate virtualenv
```bash
python -m venv venv
source venv/bin/activate
```

3. Install deps
```bash
pip install -r requirements.txt
```

4. Run
```bash
uvicorn app.main:app --reload
```

5. Open docs
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

---

## Example workflow

1. Create parking slots
2. Park a vehicle (auto-assigned slot)
3. Verify slot is occupied
4. Exit the vehicle
5. Verify slot is freed
6. Delete the slot

All steps enforce validation and return appropriate HTTP status codes.

---

## Possible extensions

- Parking fee calculation
- Analytics endpoint (`/stats`)
- Authentication & roles
- PostgreSQL + migrations
- Async SQLAlchemy
- Automated tests with pytest

---

## Author

Jerald Nyaga — Backend / Full-Stack Developer

---

## License

## MIT License

Copyright (c) 2026 Jerald Nyaga

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
