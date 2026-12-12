/* Pmd website — nav toggle, client-side search, copy buttons, workbench demo. No dependencies. */
(function(){
  "use strict";
  var doc=document;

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
    b.style.cssText="float:right;background:#16203a;color:#f8fafc;border:1px solid #1e293b;border-radius:6px;padding:3px 8px;font-size:12px;cursor:pointer";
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
      0:{t:"Node #0 — ArenaInput f64x8",b:"opcode 0x01 · type_lane f64x8 · schedule simd (fg=1) · proof 0 · tok=read(0,1)\nLoads the 4,096-element f64 column from arena 0. Pure columnar input; no bounds check needed (shape-proven)."},
      1:{t:"Node #1 — ConstF64 100.0",b:"opcode 0x02 · type_lane f64x1 · schedule simd · proof 0 · tok=pure\n64-bit IEEE-754 constant 100.0, broadcast to 8 lanes for the comparison."},
      2:{t:"Node #2 — CmpGt maskx8",b:"opcode 0x14 · type_lane maskx8 · schedule simd · proof 0 · tok=pure\nBranchless predicate: mask[i] = (x[i] > 100.0). 2,400 of 4,096 lanes are true."},
      3:{t:"Node #3 — Mul f64x8",b:"opcode 0x12 · type_lane f64x8 · schedule simd · proof 0 · tok=pure\nElementwise square: x[i] * x[i], fused in AVX2 YMM registers. Mutating byte 2 (schedule_hint) from 0x11 SimdStream to 0x12 MultiCore parallelises this node across cores without touching the algorithm."},
      4:{t:"Node #4 — SelectZero f64x8",b:"opcode 0x15 · type_lane f64x8 · schedule simd · proof 0 · tok=pure\nBranchless select: mask ? x² : 0.0. Sum of selected squares = 77,999,800."},
      5:{t:"Node #5 — ReduceSum f64x1",b:"opcode 0x21 · type_lane f64x1 · schedule simd · proof 0 · tok=pure\nCanonical left-paired 8-lane horizontal reduction — bit-identical across Tier 0, Tier 1, Tier 2, x86_64 AVX2 and AArch64 NEON."},
      6:{t:"Node #6 — AssertContract f64x1",b:"opcode 0x40 · type_lane f64x1 · schedule simd · proof 0 · tok=pure\nOutput contract: result must be finite and non-NaN (traps with exit 70 otherwise). Final output: 77,999,800."}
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
