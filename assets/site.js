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

/* Interactive frame workbench: hero rows + byte decoder + assembly/tracer sync.
   Every frame row, assembly line, tracer line and byte box is clickable and
   keyboard-operable; selection syncs highlight + decoder across all panels. */
(function(){
  var el=document.getElementById("wb-frames"); if(!el) return;
  var frames; try{frames=JSON.parse(el.textContent);}catch(e){return;}
  var detail=document.getElementById("wb-detail"), name=document.getElementById("wb-sel-name"), hex=document.getElementById("wb-sel-hex");
  var rows=[].slice.call(document.querySelectorAll(".frame-row,.duo-row"));
  var byteGrid=document.querySelector(".byte-grid");
  var byteBoxes=[].slice.call(document.querySelectorAll(".byte-grid .byte"));
  var cur=8, curByte=-1, previewByte=-1, previewFrame=-1;
  function lane(n){return ["void","i64","f64","bool","str","bytes","array","json"][n]||("lane "+n);}
  function fieldOf(b){return b<1?"opcode":b<2?"lane":b<3?"flags":b<4?"reserved":b<8?"src A":b<12?"src B":"immediate";}
  /* Byte range of the field a byte belongs to (src A = B4-B7, etc.). */
  function fieldRange(b){return b<4?[b,b]:b<8?[4,7]:b<12?[8,11]:[12,15];}
  function fieldVal(f,b){
    if(b===0)return f.op+" ("+f.hex+")";
    if(b===1)return lane(f.lane);
    if(b===2)return String(f.flags);
    if(b===3)return "0";
    if(b<8)return String(f.a);
    if(b<12)return String(f.b);
    return String(f.imm);
  }
  var reduceMotion=window.matchMedia&&window.matchMedia("(prefers-reduced-motion: reduce)").matches;
  /* Center the selected row inside its own scrollable panel only
     (.frame-list hero, .duo-body assembly/tracer) — never scrolls the page,
     and the row lands mid-panel instead of clipped at the panel edge. */
  function centerInPanel(r){
    var p=r.parentNode;
    while(p&&p!==document.body){
      if(p.classList&&(p.classList.contains("frame-list")||p.classList.contains("duo-body")))break;
      p=p.parentNode;
    }
    if(!p||!p.getBoundingClientRect||!r.getBoundingClientRect)return;
    var pr=p.getBoundingClientRect(), rr=r.getBoundingClientRect();
    var top=p.scrollTop+(rr.top-pr.top)-(p.clientHeight-rr.height)/2;
    if(p.scrollTo)p.scrollTo({top:Math.max(0,top),behavior:reduceMotion?"auto":"smooth"});
    else p.scrollTop=Math.max(0,top);
  }
  /* Coalesce hover renders into one paint per animation frame: moving
     row-to-row or byte-to-byte fires leave+enter back to back, and
     painting the intermediate "restored" state is the visible flicker.
     Only the final hover state of the frame is ever drawn. */
  var rafId=0, pendingScroll=false;
  function scheduleRender(scroll){
    if(scroll)pendingScroll=true;
    if(rafId)return;
    if(!window.requestAnimationFrame){var s0=pendingScroll;pendingScroll=false;render(s0);return;}
    rafId=window.requestAnimationFrame(function(){
      rafId=0;var s=pendingScroll;pendingScroll=false;render(s);
    });
  }
  function setText(el,t){if(el&&el.textContent!==t)el.textContent=t;}
  function setPressed(el,on){var v=on?"true":"false";
    if(el.getAttribute("aria-pressed")!==v)el.setAttribute("aria-pressed",v);}
  function render(scroll){
    /* Hovering a row below previews that frame in the byte grid + decoder;
       hovering a byte highlights the shown frame's assembly/tracer lines
       and emphasizes the whole field the byte belongs to. Leaving restores
       the committed selection. Hover never scrolls anything. */
    var shown=previewFrame>=0?previewFrame:cur;
    var f=frames[shown]; if(!f) return;
    var activeByte=previewByte>=0?previewByte:curByte;
    var range=activeByte>=0?fieldRange(activeByte):null;
    rows.forEach(function(r){
      var line=+r.getAttribute("data-line");
      var on=line===cur;
      r.classList.toggle("sel",on);
      r.classList.toggle("preview",line===previewFrame&&previewFrame!==cur);
      r.classList.toggle("field-link",line===shown&&activeByte>=0);
      setPressed(r,on);
      if(on&&scroll)centerInPanel(r);
    });
    if(byteGrid)byteGrid.classList.toggle("frame-preview",previewFrame>=0&&previewFrame!==cur);
    byteBoxes.forEach(function(box,b){
      var val=box.querySelector("[data-byte]");
      setText(val,f.bytes[b].toString(16).padStart(2,"0"));
      box.classList.toggle("sel",b===curByte);
      box.classList.toggle("preview",b===previewByte&&b!==curByte);
      box.classList.toggle("field-preview",!!range&&b>=range[0]&&b<=range[1]&&b!==activeByte);
      setPressed(box,b===curByte);
    });
    setText(name,"#"+shown+" "+f.op);
    setText(hex,f.hex);
    if(detail){
      var t="#"+shown+" "+f.op+" ("+f.hex+") · lane "+lane(f.lane)+" · flags "+f.flags+"\n"+
        "src A = "+f.a+" · src B = "+f.b+" · immediate = "+f.imm+"\n"+
        f.asm+"\n"+f.trace;
      var showByte=previewByte>=0?previewByte:curByte;
      if(showByte>=0)t+="\nB"+showByte+" · "+fieldOf(showByte)+" = 0x"+
        f.bytes[showByte].toString(16).padStart(2,"0")+" ("+f.bytes[showByte]+") → "+fieldVal(f,showByte);
      setText(detail,t);
    }
  }
  function select(i,scroll){ if(frames[i]){cur=i;previewFrame=-1;scheduleRender(scroll);} }
  /* Focus without letting the browser scroll the page to the element. */
  function focusNoScroll(el){ if(!el||!el.focus)return;
    try{el.focus({preventScroll:true});}catch(e){el.focus();} }
  /* Hover/focus on a frame/assembly/tracer row previews that frame in
     every panel: its bytes in the grid, its decode, its synced lines. */
  function preview(i,on){
    /* Leaving a row only clears the preview if it is still that row's,
       so an enter on the next row can never be undone by a late leave. */
    var next=on?i:(previewFrame===i?-1:previewFrame);
    if(next===previewFrame)return;
    previewFrame=next;
    scheduleRender(false);
  }
  rows.forEach(function(r){
    if(!r.hasAttribute("tabindex"))r.setAttribute("tabindex","0");
    var line=+r.getAttribute("data-line");
    r.addEventListener("mouseenter",function(){preview(line,true);});
    r.addEventListener("mouseleave",function(){preview(line,false);});
    r.addEventListener("focus",function(){preview(line,true);});
    r.addEventListener("blur",function(){preview(line,false);});
    /* preventDefault on mousedown stops click-focus from scrolling the page;
       the click handler still fires and only panels scroll. */
    r.addEventListener("mousedown",function(e){e.preventDefault();});
    r.addEventListener("click",function(e){e.preventDefault();preview(line,false);select(line,true);});
    r.addEventListener("keydown",function(e){
      var i=+r.getAttribute("data-line");
      if(e.key==="Enter"||e.key===" "){e.preventDefault();select(i,true);}
      else if(e.key==="ArrowDown"||e.key==="ArrowUp"){
        e.preventDefault();
        var n=i+(e.key==="ArrowDown"?1:-1);
        if(frames[n]){select(n,true);
          var same=rows.filter(function(x){return x.className===r.className&&+x.getAttribute("data-line")===n;})[0];
          focusNoScroll(same);}
      }
    });
  });
  byteBoxes.forEach(function(box,b){
    var field=box.querySelector(".byte-field");
    box.setAttribute("tabindex","0");
    box.setAttribute("role","button");
    box.setAttribute("aria-label","B"+b+" "+(field?field.textContent:fieldOf(b)));
    function pick(){curByte=(curByte===b?-1:b);previewByte=-1;scheduleRender(false);}
    function bytePreview(on){
      var next=on?b:(previewByte===b?-1:previewByte);
      if(next===previewByte)return;
      previewByte=next;scheduleRender(false);
    }
    /* Hover/focus previews the decode instantly; leaving restores the
       committed selection; only click/Enter commits. No page scroll. */
    box.addEventListener("mouseenter",function(){bytePreview(true);});
    box.addEventListener("mouseleave",function(){bytePreview(false);});
    box.addEventListener("focus",function(){bytePreview(true);});
    box.addEventListener("blur",function(){bytePreview(false);});
    box.addEventListener("mousedown",function(e){e.preventDefault();});
    box.addEventListener("click",function(e){e.preventDefault();pick();});
    box.addEventListener("keydown",function(e){
      if(e.key==="Enter"||e.key===" "){e.preventDefault();pick();}
      else if(e.key==="ArrowRight"||e.key==="ArrowLeft"){
        e.preventDefault();
        var n=b+(e.key==="ArrowRight"?1:-1);
        if(byteBoxes[n]){curByte=n;scheduleRender(false);focusNoScroll(byteBoxes[n]);}
      }
    });
  });
  render(true);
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

/* Tables: wrap each content table in its own horizontal scroll box so a
   table whose minimum content width exceeds the container (e.g. the
   11-column benchmark table at intermediate widths) scrolls inside the
   container instead of escaping/clipping at the viewport edge. Tables
   already inside a scroll wrapper (.bench-wrap) are left alone. */
(function(){
  document.querySelectorAll("main table").forEach(function(t){
    if(t.closest(".bench-wrap,.table-scroll")) return;
    var w=document.createElement("div");
    w.className="table-scroll";
    t.parentNode.insertBefore(w,t);
    w.appendChild(t);
  });
})();
