# Aplikovaná matematika

Učební text k předmětu Aplikovaná matematika.

Online verze: <https://robert-marik.github.io/am>

Text je psaný v Markdownu ([MyST](https://myst-parser.readthedocs.io)) a překládá se pomocí [Sphinxu](https://www.sphinx-doc.org) na web a do PDF.

## Překlad

Potřebujete Python s balíčky ze souboru `requirements.txt`. `Makefile` hledá programy v prostředí `~/miniforge3/envs/sphinx`. Jiné umístění zadáte proměnnou `SPHINXENV`, například `make html SPHINXENV=/cesta/k/prostredi`.

Nejčastější postup je upravit text, spustit `make html` a výsledek si prohlédnout pomocí `make serve`.

| Příkaz | Co udělá |
|:---|:---|
| `make help` | vypíše přehled příkazů |
| `make html` | přeloží web do `_build/html` |
| `make serve` | spustí lokální náhled webu, výchozí adresa je <http://localhost:8000> |
| `make pdf` | přeloží PDF do `scripts/Aplikovana_matematika.pdf` |
| `make all` | přeloží web i PDF |
| `make upload` | přeloží web a **zveřejní ho** na GitHub Pages (větev `gh-pages`) |
| `make html-am-2026` | přeloží web ve verzi z tagu `am-2026` do `_build/html-am-2026` |
| `make clean` | smaže adresář `_build` |

Web překládejte přes `make html`, ne přímo příkazem `sphinx-build`. Skript `scripts/build.sh` totiž hotové stránky ještě upravuje, například překládá názvy prostředí do češtiny a vytváří odkazy na videa.

Pro PDF je navíc potřeba XeLaTeX a program `vlna`. Překlad PDF spouští `scripts/build_latex.sh`.

Pokud se po překladu neprojeví změna stylů nebo skriptů, obnovte stránku v prohlížeči pomocí Ctrl+F5.

## Uspořádání souborů

* `01` až `13`: přednášky, vždy soubor `index.md` a obrázky. Některé obrázky vytváří skript `*.py` ve stejném adresáři.
* `cviceni`: cvičení
* `mkp`: případová studie o metodě konečných prvků
* `_toc.yml`: obsah a pořadí kapitol
* `conf.py`: nastavení Sphinxu
* `scripts`: překlad, zveřejnění, styly a skripty webu

Novou kapitolu je nutné přidat do `_toc.yml`, jinak se v obsahu neobjeví.

## Možnosti při psaní textu

### Sbalení kapitoly nebo podkapitoly

Pod nadpis vložte následující řádek. Před ním i za ním musí být prázdný řádek.

```markdown
## Název kapitoly

<div class="sbalit"></div>

Text kapitoly ...
```

* Kapitola je po načtení stránky sbalená a vedle nadpisu má tlačítko *Rozbalit* nebo *Sbalit*.
* Funguje pro nadpisy `##`, `###` a `####`. Sbalené podkapitoly mohou být i uvnitř sbalené kapitoly.
* Odkaz na sbalenou kapitolu, například z obsahu, ji sám rozbalí.
* Na PDF nemá značka vliv, text je tam celý.

Sbalování zajišťují soubory `scripts/custom.js` a `scripts/custom.css`.

### Rozbalovací blok

Pro řešení příkladů a krátké vsuvky slouží volba `dropdown`. Nadpisy kapitol do takového bloku nepatří.

````markdown
```{admonition} Řešení
:class: dropdown

Text řešení ...
```
````

### Obrázek vpravo obtékaný textem

```markdown
<div class="obtekat">

\iffalse

(obrázek)

\fi

</div>
```

Část mezi `\iffalse` a `\fi` se vynechá v PDF. Na webu zůstane.

### Definice, věty a poznámky

Používají se prostředí z balíčku [sphinx-proof](https://sphinx-proof.readthedocs.io), například `prf:definition`, `prf:theorem`, `prf:remark` a `prf:example`. Prostředí `prf:algorithm` se zobrazí s nadpisem *Volitelný obsah*.

### Zkratky

Každá zkratka musí být v samostatném odstavci. Zpracuje je `scripts/build.sh`.

| Zápis | Výsledek na webu |
|:---|:---|
| `https://youtu.be/KOD` | odkaz na video |
| `manimp:Název\|Popis` | náhled a odkaz na prezentaci |
| `manim:Název\|KOD\|Popis` | náhled, odkaz na prezentaci a na video |
| `ww:cesta/k/uloze.pg` | tlačítko s testovou otázkou z WeBWorKu |
