# Preklad a publikace ucebniho textu Aplikovana matematika
SCRIPTS = scripts
BUILD   = _build

# Conda prostredi se Sphinxem. Jine prostredi: make html SPHINXENV=/cesta/k/prostredi
SPHINXENV ?= $(HOME)/miniforge3/envs/sphinx
export PATH := $(SPHINXENV)/bin:$(PATH)

.PHONY: help all html pdf upload serve clean

help:
	@echo "make html    - preklad webu do $(BUILD)/html"
	@echo "make pdf     - preklad PDF ($(SCRIPTS)/Aplikovana_matematika.pdf)"
	@echo "make all     - html + pdf"
	@echo "make upload  - html a publikace na GitHub Pages (gh-pages)"
	@echo "make serve   - lokalni nahled webu na http://localhost:8000"
	@echo "make clean   - smazani $(BUILD)"

all: html pdf

# Skripty se spousteji z adresare scripts (pouzivaji relativni cesty).
# Volba -e zastavi preklad pri prvni chybe, aby se nepublikoval nedokonceny web.
html:
	cd $(SCRIPTS) && bash -e build.sh

pdf:
	cd $(SCRIPTS) && bash build_latex.sh

upload: html
	cd $(SCRIPTS) && bash upload.sh

serve:
	python3 -m http.server -d $(BUILD)/html 8000

clean:
	rm -rf $(BUILD)
