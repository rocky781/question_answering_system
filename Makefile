.PHONY: install test clean run docker-build docker-run

install:
	pip install -r requirements.txt

install-dev:
	pip install -r requirements.txt -r requirements-dev.txt

test:
	pytest tests/ -v

clean:
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

run:
	python main.py

run-batch:
	python examples/batch_processing.py

web:
	streamlit run web_app.py

docker-build:
	docker build -t qa-system .

docker-run:
	docker run -it qa-system

lint:
	flake8 qa_system/ tests/

format:
	black qa_system/ tests/
