# Preklad a publikace ucebniho textu Aplikovana matematika
SCRIPTS = scripts
BUILD   = _build

# Tag se zafixovanou verzi textu pro cil html-am-2026
TAG     = am-2026

# Conda prostredi se Sphinxem. Jine prostredi: make html SPHINXENV=/cesta/k/prostredi
SPHINXENV ?= $(HOME)/miniforge3/envs/sphinx
export PATH := $(SPHINXENV)/bin:$(PATH)

.PHONY: help all html html-am-2026 pdf upload serve clean

help:
	@echo "make html    - preklad webu do $(BUILD)/html"
	@echo "make html-am-2026 - preklad webu ve verzi z tagu $(TAG) do $(BUILD)/html-$(TAG)"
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

# Verze z tagu se rozbali do pomocneho adresare a prelozi se vlastnim skriptem.
# Pracovni kopie ani $(BUILD)/html se nemeni.
html-am-2026:
	rm -rf $(BUILD)/zdroj-$(TAG)
	mkdir -p $(BUILD)/zdroj-$(TAG)
	git archive --format=tar -o $(BUILD)/zdroj-$(TAG)/zdroj.tar refs/tags/$(TAG)
	cd $(BUILD)/zdroj-$(TAG) && tar -xf zdroj.tar && rm zdroj.tar
	cd $(BUILD)/zdroj-$(TAG)/$(SCRIPTS) && bash -e build.sh
	rm -rf $(BUILD)/html-$(TAG)
	mv $(BUILD)/zdroj-$(TAG)/_build/html $(BUILD)/html-$(TAG)
	rm -rf $(BUILD)/zdroj-$(TAG)
	@echo "Hotovy web je v $(BUILD)/html-$(TAG)"

pdf:
	cd $(SCRIPTS) && bash build_latex.sh

upload: html
	cd $(SCRIPTS) && bash upload.sh

serve:
	python3 -m http.server -d $(BUILD)/html 8000

clean:
	rm -rf $(BUILD)
