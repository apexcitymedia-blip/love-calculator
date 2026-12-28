# Love Calculator ❤️

A simple Flask-based Love Calculator application containerized with Docker and deployed using Docker Compose.

## Features

- Calculate a random love compatibility score.
- Display a compatibility message.
- Store calculation history using SQLite.
- Persistent database storage using Docker volumes.
- Health check endpoint.
- Production-ready application server using Gunicorn.
- Runs as a non-root user inside Docker.

## Technologies Used

- Python
- Flask
- SQLite
- Docker
- Docker Compose
- Gunicorn
- Git and GitHub

## Run with Docker Compose

Clone the repository:

```bash
git clone https://github.com/apexcitymedia-blip/love-calculator.git
cd love-calculator
```

Start the application:

```bash
docker compose up -d
```

Open in your browser:

http://localhost:5003

## Health Check

Visit:

http://localhost:5003/health

Expected response:

```json
{"status": "healthy"}
```

## Stop the application

```bash
docker compose down
```

The named Docker volume preserves calculation history when the container is stopped or recreated.

## Docker Hub

Image: `chapatti/love-calculator:2.3`

## Author

GitHub: [apexcitymedia-blip](https://github.com/apexcitymedia-blip)
