/* Pmd website — nav toggle, client-side search, copy buttons, workbench demo. No dependencies. */
(function(){
  "use strict";
  var doc=document;

  /* Theme toggle: the inline head script already set data-theme before
     first paint (localStorage "pmd-theme", else prefers-color-scheme). */
  var themeBtn=doc.querySelector(".theme-toggle");
  function syncThemeMeta(){
    var light=doc.documentElement.getAttribute("data-theme")==="light";
    var meta=doc.querySelector('meta[name="theme-color"]');
    if(meta){meta.setAttribute("content",light?"#f8fafc":"#040812");}
    if(themeBtn){themeBtn.setAttribute("aria-pressed",light?"true":"false");}
  }
  if(themeBtn){
    themeBtn.addEventListener("click",function(){
      var next=doc.documentElement.getAttribute("data-theme")==="light"?"dark":"light";
      doc.documentElement.setAttribute("data-theme",next);
      try{localStorage.setItem("pmd-theme",next);}catch(e){}
      syncThemeMeta();
    });
  }
  syncThemeMeta();

  /* Mobile nav */
  var toggle=doc.querySelector(".nav-toggle");
  var nav=doc.querySelector(".nav nav");
  if(toggle&&nav){toggle.addEventListener("click",function(){nav.classList.toggle("open");});}

  /* Language switcher: custom two-column dropdown */
  var langdrop=doc.querySelector(".langdrop");
  if(langdrop){
    var langBtn=langdrop.querySelector(".langdrop-btn");
    langBtn.addEventListener("click",function(e){
      e.stopPropagation();
      var open=langdrop.classList.toggle("open");
      langBtn.setAttribute("aria-expanded",open?"true":"false");
    });
    doc.addEventListener("click",function(e){
      if(!langdrop.contains(e.target)){langdrop.classList.remove("open");langBtn.setAttribute("aria-expanded","false");}
    });
    doc.addEventListener("keydown",function(e){
      if(e.key==="Escape"){langdrop.classList.remove("open");langBtn.setAttribute("aria-expanded","false");}
    });
  }

  /* UI strings per locale (fallback: English) */
  var LC=(doc.documentElement.lang||"en").slice(0,2);
  var STR={
    en:{copy:"Copy",copied:"Copied!",noresults:"No results found."},
    vi:{copy:"Sao chép",copied:"Đã sao chép!",noresults:"Không tìm thấy kết quả."},
    zh:{copy:"复制",copied:"已复制！",noresults:"未找到结果。"},
    ja:{copy:"コピー",copied:"コピーしました！",noresults:"結果が見つかりませんでした。"},
    ko:{copy:"복사",copied:"복사됨!",noresults:"결과를 찾을 수 없습니다."},
    ru:{copy:"Копировать",copied:"Скопировано!",noresults:"Ничего не найдено."},
    de:{copy:"Kopieren",copied:"Kopiert!",noresults:"Keine Ergebnisse gefunden."},
    fr:{copy:"Copier",copied:"Copié !",noresults:"Aucun résultat trouvé."},
    es:{copy:"Copiar",copied:"¡Copiado!",noresults:"No se encontraron resultados."},
    pt:{copy:"Copiar",copied:"Copiado!",noresults:"Nenhum resultado encontrado."},
    it:{copy:"Copia",copied:"Copiato!",noresults:"Nessun risultato trovato."},
    nl:{copy:"Kopiëren",copied:"Gekopieerd!",noresults:"Geen resultaten gevonden."}
  };
  var S=STR[LC]||STR.en;

  /* Copy buttons for code blocks */
  doc.querySelectorAll("pre").forEach(function(pre){
    if(pre.querySelector(".copy-btn"))return;
    var b=doc.createElement("button");b.className="copy-btn";b.type="button";b.textContent=S.copy;
    b.addEventListener("click",function(){
      var t=pre.innerText.replace(new RegExp("^"+S.copy+"\n?"),"");
      (navigator.clipboard?navigator.clipboard.writeText(t):Promise.reject()).then(function(){b.textContent=S.copied;setTimeout(function(){b.textContent=S.copy;},1500);},function(){b.textContent="Select + Ctrl+C";});
    });
    pre.insertBefore(b,pre.firstChild);
  });

  /* Client-side search: loads ../assets/search-<lang>.json */
  var input=doc.getElementById("site-search");
  var box=doc.getElementById("search-results");
  if(input&&box){
    var langCode=(doc.documentElement.lang||"en").slice(0,2);
    var index=null,loaded=false;
    function show(q){
      if(!index){return;}
      q=q.trim().toLowerCase();if(q.length<2){box.style.display="none";return;}
      var hits=index.filter(function(e){return (e.t+" "+e.d+" "+e.k).toLowerCase().indexOf(q)>=0;}).slice(0,8);
      if(!hits.length){box.innerHTML='<a href="#">'+S.noresults+"</a>";box.style.display="block";return;}
      box.innerHTML=hits.map(function(e){return '<a href="'+e.u+'">'+e.t+"<small>"+e.d+"</small></a>";}).join("");
      box.style.display="block";
    }
    input.addEventListener("focus",function(){
      if(loaded){return;}loaded=true;
      fetch(input.getAttribute("data-index")).then(function(r){return r.json();}).then(function(j){index=j;show(input.value);}).catch(function(){index=[];});
    });
    input.addEventListener("input",function(){show(input.value);});
    doc.addEventListener("click",function(e){if(!box.contains(e.target)&&e.target!==input){box.style.display="none";}});
    input.addEventListener("keydown",function(e){if(e.key==="Escape"){box.style.display="none";input.blur();}});
  }

  /* Interactive 16-byte workbench (homepage): click a frame to decode it */
  var frames=doc.querySelectorAll(".wb-frame");
  var detail=doc.getElementById("wb-detail");
  if(frames.length&&detail){
    var DATA=null;
    var wbEl=doc.getElementById("wb-data");
    if(wbEl){try{DATA=JSON.parse(wbEl.textContent);}catch(e){DATA=null;}}
    if(!DATA){DATA={
      0:{t:"Frame #0 — const_i64 10",b:"opcode 0x02 \u00b7 lane i64 \u00b7 immediate = constant index\nLoads the i64 constant 10 from the constant pool."},
      1:{t:"Frame #1 — call fact",b:"opcode 0x0a \u00b7 lane i64 \u00b7 immediate = function index\nCalls fact with the argument list built by arg/arg_push; depth and budget are bounded by the header limits."},
      2:{t:"Frame #2 — print_i",b:"opcode 0x52 \u00b7 lane i64 \u00b7 capability stdio\nPrints the result. The verifier proved the stdio capability was declared before anything ran."}
    };}
    frames.forEach(function(f){
      f.addEventListener("click",function(){
        frames.forEach(function(x){x.classList.remove("sel");});
        f.classList.add("sel");
        var d=DATA[f.getAttribute("data-node")]||{t:"Node",b:""};
        detail.textContent=d.t+"\n"+d.b;
      });
    });
  }

  /* Footer year */
  var y=doc.getElementById("year");if(y){y.textContent=new Date().getFullYear();}
})();

/* Duo panels: sync selected line between assembly and tracer */
(function(){var rows=document.querySelectorAll(".duo-row");rows.forEach(function(r){r.addEventListener("click",function(){var n=r.getAttribute("data-line");rows.forEach(function(x){x.classList.toggle("sel",x.getAttribute("data-line")===n);});});});})();

/* Interactive frame workbench: hero rows + byte decoder + assembly/tracer sync */
(function(){
  var el=document.getElementById("wb-frames"); if(!el) return;
  var frames; try{frames=JSON.parse(el.textContent);}catch(e){return;}
  var detail=document.getElementById("wb-detail"), name=document.getElementById("wb-sel-name"), hex=document.getElementById("wb-sel-hex");
  function lane(n){return ["void","i64","f64","bool","str","bytes","array","json"][n]||("lane "+n);}
  function select(i){
    var f=frames[i]; if(!f) return;
    document.querySelectorAll(".frame-row,.duo-row").forEach(function(r){
      r.classList.toggle("sel", +r.getAttribute("data-line")===i);});
    document.querySelectorAll("[data-byte]").forEach(function(c){
      c.textContent=f.bytes[+c.getAttribute("data-byte")].toString(16).padStart(2,"0");});
    if(name) name.textContent="#"+i+" "+f.op;
    if(hex) hex.textContent=f.hex;
    if(detail) detail.textContent=
      "#"+i+" "+f.op+" ("+f.hex+") · lane "+lane(f.lane)+" · flags "+f.flags+"\n"+
      "src A = "+f.a+" · src B = "+f.b+" · immediate = "+f.imm+"\n"+
      f.asm+"\n"+f.trace;
  }
  document.querySelectorAll(".frame-row,.duo-row").forEach(function(r){
    r.addEventListener("click",function(){select(+r.getAttribute("data-line"));});
    r.addEventListener("keydown",function(e){if(e.key==="Enter"||e.key===" "){e.preventDefault();select(+r.getAttribute("data-line"));}});
  });
  select(8);
})();

/* Nav More dropdown */
(function(){var m=document.querySelector(".nav-more");if(!m)return;var b=m.querySelector(".nav-more-btn");
b.addEventListener("click",function(e){e.stopPropagation();var o=m.classList.toggle("open");b.setAttribute("aria-expanded",o?"true":"false");});
document.addEventListener("click",function(e){if(!m.contains(e.target)){m.classList.remove("open");b.setAttribute("aria-expanded","false");}});
document.addEventListener("keydown",function(e){if(e.key==="Escape"){m.classList.remove("open");b.setAttribute("aria-expanded","false");}});})();

/* FAQ accordion: smooth height animation, native details fallback without JS */
(function(){
  var items=document.querySelectorAll(".faq-item");
  if(!items.length) return;
  var reduce=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  items.forEach(function(d){
    var s=d.querySelector("summary"), a=d.querySelector(".faq-a");
    if(!s||!a) return;
    s.setAttribute("aria-expanded", d.open?"true":"false");
    s.addEventListener("click", function(e){
      if(reduce||!a.animate){ requestAnimationFrame(function(){s.setAttribute("aria-expanded",d.open?"true":"false");}); return; }
      e.preventDefault();
      if(d.dataset.animating) return;
      d.dataset.animating="1";
      var opening=!d.open;
      if(opening){ d.open=true; }
      var h=a.offsetHeight;
      var anim=a.animate(
        [{height:(opening?0:h)+"px",opacity:opening?0:1},{height:(opening?h:0)+"px",opacity:opening?1:0}],
        {duration:280,easing:"ease-in-out"});
      anim.onfinish=function(){
        if(!opening){ d.open=false; }
        s.setAttribute("aria-expanded",d.open?"true":"false");
        delete d.dataset.animating;
      };
    });
  });
})();
