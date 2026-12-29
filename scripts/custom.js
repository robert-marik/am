function otevrit(co)
{
    seed=Math.round(Math.random()*1000);
    window.open("http://um.mendelu.cz/webwork2/render_rpc?&answersSubmitted=0&sourceFilePath="+co+"&problemSeed="+seed+"&displayMode=MathJax&courseID=daemon&user=demon&passwd=demonek&outputformat=simpleM&language=cs_CZ", "_blank");
};

/* document.onload = function(){
	document.querySelector(".bd-toc").classList.remove("show");
    };
window.onload = function(){
	document.querySelector(".bd-toc").classList.remove("show");
    }; */


/* Tlacitko pro schovani praveho sidebaru na sirokem okne. Volba se pamatuje
   i pro dalsi stranky. Na uzsim okne funguje tlacitko podle sablony. */
(function () {
    const trida = "bez-praveho-sidebaru";
    const koren = document.documentElement;
    try {
        if (localStorage.getItem(trida) === "1") koren.classList.add(trida);
    } catch (e) {}
    document.addEventListener("DOMContentLoaded", function () {
        const tlacitko = document.querySelector(".bd-header-article .secondary-toggle");
        if (!tlacitko) return;
        tlacitko.addEventListener("click", function (udalost) {
            if (!window.matchMedia("(min-width: 1200px)").matches) return;
            udalost.preventDefault();
            udalost.stopImmediatePropagation();
            const schovany = koren.classList.toggle(trida);
            try { localStorage.setItem(trida, schovany ? "1" : "0"); } catch (e) {}
        }, true);
    });
})();
