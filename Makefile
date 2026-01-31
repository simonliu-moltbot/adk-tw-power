IMAGE_NAME := adk-tw-power
CONTAINER_NAME := adk-tw-power-inst

.PHONY: build run dev stop clean

build:
	docker build -t $(IMAGE_NAME) .

run:
	docker run -d --name $(CONTAINER_NAME) -p 8000:8000 --env-file .env $(IMAGE_NAME)

dev:
	# Run local ADK web with reload
	adk web tw_power --reload-agents

stop:
	docker stop $(CONTAINER_NAME) || true
	docker rm $(CONTAINER_NAME) || true

clean: stop
	docker rmi $(IMAGE_NAME) || true
