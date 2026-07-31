# User and Product Management API

## Overview

This project is a small e-commerce-style backend built with Python, FastAPI, and SQLite. It demonstrates a layered architecture with user registration, bcrypt password verification, JWT login, and token-protected product CRUD operations.

## Features

- Create and list users through protected endpoints
- Hash new passwords with bcrypt
- Authenticate users by username and password
- Issue JWT bearer tokens after login
- Protect every `/products` endpoint with JWT validation
- Create, list, retrieve, update, and delete products
- Validate request bodies with Pydantic
- Persist users and products in SQLite
- Generate interactive OpenAPI documentation through FastAPI

## Technology Stack

- Python 3.10+
- FastAPI
- Uvicorn
- Pydantic
- SQLite
- bcrypt
- PyJWT

## Architecture

```mermaid
flowchart TD
    Client[API Client / Swagger UI]
    UserAPI[Protected User API<br/>/users]
    LoginAPI[Public Login API<br/>/users/login]
    ProductAPI[Protected Product API<br/>/products]
    Auth[JWT Authentication]
    UserService[User Service]
    ProductService[Product Service]
    UserRepo[User Repository]
    ProductRepo[Product Repository]
    DB[(SQLite<br/>database/product.db)]

    Client --> LoginAPI
    Client -->|Bearer token| UserAPI
    Client -->|Bearer token| ProductAPI
    ProductAPI --> Auth
    LoginAPI --> UserService
    UserAPI --> UserService
    ProductAPI --> ProductService
    UserService --> UserRepo
    ProductService --> ProductRepo
    UserRepo --> DB
    ProductRepo --> DB
```

The layers have separate responsibilities:

- **API:** Routes requests, validates input, and returns HTTP responses.
- **Service:** Implements password hashing, authentication, UUID generation, and domain operations.
- **Repository/DAO:** Executes parameterized SQL statements.
- **Model/DTO:** Represents domain objects and validated request bodies.
- **Database:** Provides the SQLite connection shared by the repositories.

## Project Structure

```text
.
├── main.py                         FastAPI application entry point
├── requirements.txt                Python dependencies
├── api/
│   ├── user_api.py                 Registration, user list, and login routes
│   └── product_api.py              JWT-protected product routes
├── dao/
│   ├── user_repository.py          User SQL operations
│   └── product_repository.py       Product SQL operations
├── db/
│   └── database.py                 Shared SQLite connection
├── database/
│   └── product.db                  SQLite database file
├── model/
│   ├── user.py                     User domain model
│   ├── product.py                  Product domain model
│   └── dto/
│       ├── auth_dto.py             Login and token schemas
│       ├── user_dto.py             User request schema
│       └── product_dto.py          Product request schema
└── service/
    ├── auth_service.py             JWT creation and validation
    ├── user_service.py             User logic and bcrypt verification
    └── product_service.py          Product business logic
```

## Installation

Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

On Windows, activate it with:

```powershell
.venv\Scripts\activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Set a strong JWT signing secret before starting the application:

```bash
export JWT_SECRET_KEY="replace-with-a-long-random-secret"
```

PowerShell:

```powershell
$env:JWT_SECRET_KEY="replace-with-a-long-random-secret"
```

If the variable is absent, the application uses a development fallback. The fallback must not be used in production.

JWT settings are defined in `service/auth_service.py`:

| Setting | Value |
|---|---|
| Algorithm | HS256 |
| Token lifetime | 30 minutes |
| Identity claim | `sub` containing the user ID |

## Running the API

```bash
python main.py
```

Alternatively:

```bash
uvicorn main:app --host 0.0.0.0 --port 7300 --reload
```

Open:

- API: `http://localhost:7300`
- Swagger UI: `http://localhost:7300/docs`
- ReDoc: `http://localhost:7300/redoc`

## Authentication Flow

```mermaid
sequenceDiagram
    actor Client
    participant API as User API
    participant Service as User Service
    participant Repo as User Repository
    participant DB as SQLite
    participant JWT as JWT Service

    Client->>API: POST /users/login<br/>{username, password}
    API->>Service: verify_user()
    Service->>Repo: get_user_by_username()
    Repo->>DB: SELECT user
    DB-->>Repo: User row
    Repo-->>Service: User
    Service->>Service: bcrypt.checkpw()

    alt Valid credentials
        Service-->>API: Authenticated user
        API->>JWT: create_access_token()
        JWT-->>API: Signed token
        API-->>Client: 200 access_token
    else Invalid credentials
        Service-->>API: None
        API-->>Client: 401 Unauthorized
    end
```

For a protected request, send the token in the HTTP header:

```http
Authorization: Bearer <access_token>
```

```mermaid
flowchart LR
    Request[Request to /products] --> Header{Bearer token present?}
    Header -->|No| Unauthorized[401 Unauthorized]
    Header -->|Yes| Decode{Signature and expiry valid?}
    Decode -->|No| Unauthorized
    Decode -->|Yes| Endpoint[Run product operation]
    Endpoint --> Response[Return response]
```

## API Endpoints

### Users

| Method | Path | Authentication | Description |
|---|---|---|---|
| `GET` | `/users/` | Bearer token | List users |
| `POST` | `/users/` | Bearer token | Create a user |
| `POST` | `/users/login` | No | Authenticate and receive a JWT |

### Products

Every product endpoint requires a valid bearer token.

| Method | Path | Description |
|---|---|---|
| `GET` | `/products/` | List products |
| `GET` | `/products/{product_id}` | Retrieve one product |
| `POST` | `/products/` | Create a product |
| `PUT` | `/products/{product_id}` | Replace a product's editable fields |
| `DELETE` | `/products/{product_id}` | Delete a product |

## Usage Example

### 1. Log in

```bash
curl -X POST http://localhost:7300/users/login \
  -H "Content-Type: application/json" \
  -d '{
    "username": "alex",
    "password": "secret123"
  }'
```

Response:

```json
{
  "access_token": "<signed-jwt>",
  "token_type": "bearer"
}
```

### 2. Create a user

User creation is protected and requires a token from an existing account:

```bash
curl -X POST http://localhost:7300/users/ \
  -H "Authorization: Bearer <signed-jwt>" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "",
    "username": "new-user",
    "name": "New User",
    "password": "secret123",
    "address": "Bengaluru",
    "language": "English",
    "email": "new-user@example.com",
    "number": "9876543210"
  }'
```

The service generates the stored user ID; the incoming `id` value is currently ignored. Because registration is protected, the database must already contain at least one account that can log in.

### 3. Access users

```bash
curl http://localhost:7300/users/ \
  -H "Authorization: Bearer <signed-jwt>"
```

### 4. Access products

```bash
curl http://localhost:7300/products/ \
  -H "Authorization: Bearer <signed-jwt>"
```

Without a token, or with an invalid or expired token, the server rejects the request.

### 5. Create a product

```bash
curl -X POST http://localhost:7300/products/ \
  -H "Authorization: Bearer <signed-jwt>" \
  -H "Content-Type: application/json" \
  -d '{
    "category": "Electronics",
    "sub_category": "Consumer Electronics",
    "type": "Laptop",
    "brand": "Asus",
    "specification": "16GB RAM, 512GB SSD",
    "price": 150000
  }'
```

## Database Tables

The existing `database/product.db` contains two main tables. The connection path is resolved from the project root in `db/database.py`, so starting the application from another working directory does not create a database in the wrong location.

```mermaid
erDiagram
    USER_DETAILS {
        TEXT id PK
        TEXT name
        TEXT username
        TEXT password
        TEXT address
        TEXT language
        TEXT email
        TEXT number
    }

    PRODUCT {
        TEXT category
        TEXT sub_category
        TEXT type
        TEXT brand
        TEXT specification
        INTEGER id
        INTEGER price
        ANY profile_image
    }
```

SQLite uses dynamic typing, so existing product IDs may be integers while newly created IDs are UUID strings.

## Security Notes

- Plaintext passwords are hashed with bcrypt during user creation.
- Login verifies the submitted password against the stored bcrypt hash.
- User and product endpoints validate the token signature and expiration; login is the only public application endpoint.
- JWT secrets must be provided through `JWT_SECRET_KEY` in production.
- `.env` files are ignored by Git to reduce the risk of committing secrets.
- HTTPS should be used when deploying the API.

## Current Limitations

- `UserDTO` still requires an `id` even though creation generates a UUID.
- User creation currently returns no response object.
- The user-list response can expose password hashes and should use a safe response DTO.
- User update and delete operations exist in the service but do not have routes.
- The product database schema includes `profile_image`, but the domain model does not yet expose it.
- There are no uniqueness constraints for usernames or emails.
- There are no automated tests or database migrations.
- JWT revocation and refresh tokens are not implemented.

## Recommended Next Steps

1. Add safe user response models that exclude passwords.
2. Make usernames and emails unique.
3. Add refresh-token rotation and logout/revocation if required.
4. Move database configuration and all secrets into environment-based settings.
5. Add automated API, authentication, and repository tests.
6. Introduce schema migrations with Alembic or an equivalent tool.
