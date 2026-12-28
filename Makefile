.PHONY: install test lint coverage

install:
	pip install -r requirements.txt flake8 coverage

test:
	python manage.py test

lint:
	flake8 product bookstore --max-line-length=140 --exclude=*/migrations/*

coverage:
	coverage run manage.py test && coverage report
