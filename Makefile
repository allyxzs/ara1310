.PHONY: test demo grafico serve assets check clean
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara1310 demo
grafico:
	./bin/ara1310 grafico assets/grafico.svg
serve:
	./bin/ara1310 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara1310 grafico /tmp/ara1310-grafico-check.svg
	diff assets/grafico.svg /tmp/ara1310-grafico-check.svg
	./bin/ara1310 demo > /dev/null
	./bin/ara1310 curate exemplo/acervo.json > /dev/null
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
