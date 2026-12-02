# make lint    check the lessons
# make app     build app/dist/index.html (one self-contained page)
# make smoke   click through every lesson in a phone-sized browser (needs Playwright)
.PHONY: lint app smoke site
lint:
	python3 tools/lint.py
app:
	python3 tools/build_app.py
smoke: app
	python3 tools/smoke.py
site: app
	python3 tools/site.py _site
