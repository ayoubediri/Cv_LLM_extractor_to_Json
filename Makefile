

# # get all Docker images for that project
# IMGS= 

.PHONY: build up down logs clean restart

# Build all Docker images
build:
	docker compose build

# Start all services in detached mode
up:
	docker compose up -d

# Stop all services
down:
	docker compose down

# View logs from all services (follow mode)
logs:
	docker compose logs -f

# Restart all services
restart:
	docker compose down
	docker compose up -d

# Clean up containers, images, and volumes
# clean:
# 	docker compose down --rmi 

# Build and start
run: build up
	@echo ""
	@echo "============================================"
	@echo "  CV Parser is running!"
	@echo "  Frontend:  http://localhost:3000"
	@echo "  Backend:   http://localhost:8000"
	@echo "  API Docs:  http://localhost:8000/docs"
	@echo "============================================"
	@echo ""
