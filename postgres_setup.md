# PostgreSQL Setup with Docker

This guide helps you set up a PostgreSQL database using Docker and create the `products` table for your FastAPI project.

## 1. Run the PostgreSQL Container

Open a terminal in your project directory and run:

```sh
docker run -d -p 5432:5432 --name postgres-container -e POSTGRES_PASSWORD=postgres123 -e POSTGRES_DB=productsdb postgres:latest
```

This will start a PostgreSQL server accessible on port 5432.

## 2. Create the `products` Table

After the container is running, connect to the database (e.g., using `psql` or a GUI like DBeaver) and run:

```sql
CREATE TABLE IF NOT EXISTS products (
    id SERIAL PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    price DECIMAL(10,2) NOT NULL,
    description TEXT
);
```

You can connect using:
- Host: `localhost` (or your WSL IP, see below)
- Port: `5432`
- User: `admin`
- Password: `admin123`
- Database: `productsdb`

**Note:**
If you are using WSL, you may need to use your WSL IP address instead of `localhost` to connect to PostgreSQL from Windows. To find your WSL IP, run:

```sh
hostname -I
```

Use the displayed IP address as your host when connecting from Windows tools.

---

You now have a PostgreSQL database ready for your FastAPI app!
