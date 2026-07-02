IMAGE_NAME := mirror-service
CONTAINER_NAME := mirror-service
PORT := 5000

.PHONY: build run stop logs clean test

build:
	docker build -t $(IMAGE_NAME) .

run: stop
	docker run -d --name $(CONTAINER_NAME) -p $(PORT):5000 $(IMAGE_NAME)

stop:
	-docker rm -f $(CONTAINER_NAME)

logs:
	docker logs -f $(CONTAINER_NAME)

test:
	curl -s -X POST http://localhost:$(PORT)/test/path -H "X-Foo: bar" -d '{"a":1}'

clean: stop
	-docker rmi $(IMAGE_NAME)
