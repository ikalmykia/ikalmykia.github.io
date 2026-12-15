"use strict";
(()=>{
const $=id=>document.getElementById(id),theme=$("theme"),search=$("search"),category=$("category"),cards=[...document.querySelectorAll(".app")];
try{const v=localStorage.getItem("atlas-hub-theme");if(["system","light","dark"].includes(v))theme.value=v}catch{}
function applyTheme(){if(theme.value==="system")delete document.documentElement.dataset.theme;else document.documentElement.dataset.theme=theme.value;try{localStorage.setItem("atlas-hub-theme",theme.value)}catch{}}
function filter(){const q=search.value.trim().toLocaleLowerCase(),cat=category.value;let count=0;for(const card of cards){card.hidden=!(card.textContent.toLocaleLowerCase().includes(q)&&(cat==="all"||card.dataset.category===cat));if(!card.hidden)count++}$("count").textContent=count+" / "+cards.length;$("empty").hidden=count!==0}
theme.addEventListener("change",applyTheme);search.addEventListener("input",filter);category.addEventListener("change",filter);applyTheme();filter();
})();
