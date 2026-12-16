import { PRESETS, COUNTRY_CATEGORIES } from "./style_presets.js";

const coreCategories = [
    ["all","🎵","All presets"],
    ["solo","🎹","Solo instruments"],
    ["combo","🎸","Instrument combinations"],
    ["percussion","🥁","Percussion"],
    ["choir","🎙️","Choir & vocals"],
    ["Orchestral","🎻","Orchestral"],
    ["Electronic","🎛️","Electronic"],
    ["Rock","⚡","Rock & metal"],
    ["Jazz","🎷","Jazz"],
    ["Acoustic","🪕","Acoustic & folk"],
    ["Soundtrack","🎬","Soundtracks"],
    ["Anime","✨","Anime & JRPG"],
];
const regionalCategories = [
    ["World","🌏","All world styles"],
    ["Indian","🇮🇳","India"],
    ["Japanese","🇯🇵","Japan"],
    ["Chinese","🇨🇳","China"],
    ["Korean","🇰🇷","Korea"],
    ["South Asian","🌏","South Asia"],
    ["Southeast Asian","🌏","Southeast Asia"],
    ["Central and Northern Asian","🌏","Central & East Asia"],
    ["Middle Eastern","🪕","Middle East"],
    ["African","🌍","Africa"],
    ["Latin American","🌎","Latin America"],
    ["Caribbean","🏝️","Caribbean"],
    ["European","🌍","Europe"],
    ["North American","🌎","North America"],
    ["Oceania","🌊","Oceania"],
];
const countryCategories = COUNTRY_CATEGORIES.map(c=>[c.name,c.flag,c.name]);
const categories = [...coreCategories, ...regionalCategories, ...countryCategories, ["custom","✎","Custom"]];
const countryKeys = new Set(COUNTRY_CATEGORIES.map(c=>c.name));
const worldGroups = [
    ["Asia", ["Indian","Japanese","Chinese","Korean","South Asian","Southeast Asian","Central and Northern Asian"]],
    ["Europe", ["European"]],
    ["North America", ["North American"]],
    ["Latin America & Caribbean", ["Latin American","Caribbean"]],
    ["Middle East", ["Middle Eastern"]],
    ["Africa", ["African"]],
    ["Oceania", ["Oceania"]],
];
const regionKeys = regionalCategories.slice(1).map(c=>c[0]);
const legacyRegional = {
    Indian: ["World - Indian Classical", "Sitar Only", "Bansuri Only", "Sitar + Tabla", "Bansuri + Tabla", "Percussion - Tabla Only"],
    Japanese: ["World - Japanese Traditional", "Koto Only", "Shakuhachi Only", "Koto + Shakuhachi", "Percussion - Taiko Only"],
    Chinese: ["World - Chinese Traditional", "Erhu Only"],
    European: ["Acoustic - Celtic", "World - Flamenco"],
    "Latin American": ["World - Latin"],
    Anime: ["Soundtrack - Anime Piano", "Soundtrack - JRPG"],
};
function countryFor(name) {
    return COUNTRY_CATEGORIES.find(c=>name.startsWith(c.name+" - "));
}
function regionFor(name) {
    const country = countryFor(name);
    if (country) return country.region;
    return regionKeys.find(key=>name.startsWith(key+" - ") || legacyRegional[key]?.includes(name));
}
function searchTerms(name) {
    const region = regionFor(name);
    const regionLabel = regionalCategories.find(c=>c[0]===region)?.[2] || "";
    const country = countryFor(name);
    return (name+" "+PRESETS[name]+" "+regionLabel+" "+(country?country.name+" "+country.aliases:"")+" "+(region?"world regional":"")).toLowerCase();
}
const percussionSolo = /^(Handpan|Marimba|Glockenspiel|Kalimba) Only$/;
export function matchesCategory(name, category) {
    if (category === "all") return true;
    if (category === "solo") return name.endsWith(" Only");
    if (category === "combo") return name.includes(" + ") && !name.includes(" - ");
    if (category === "percussion") return name.startsWith("Percussion - ") || percussionSolo.test(name) || (!name.includes(" - ") && /Percussion|Tabla|\+ Drums/.test(name));
    if (category === "choir") return name.startsWith("Choir - ");
    if (category === "custom") return name.startsWith("Custom");
    if (category === "World") return name.startsWith("World - ") || !!regionFor(name);
    if (category === "Anime") return name.startsWith("Anime - ") || legacyRegional.Anime.includes(name);
    if (category === "Soundtrack") return name.startsWith("Soundtrack - ") || name.startsWith("Anime - ");
    if (countryKeys.has(category)) return name.startsWith(category+" - ");
    if (category === "South Asian") return regionFor(name)==="South Asian" || matchesCategory(name,"Indian");
    if (category === "Central and Northern Asian") return regionFor(name)==="Central and Northern Asian" || ["Japanese","Chinese","Korean"].some(r=>matchesCategory(name,r));
    if (regionKeys.includes(category)) return regionFor(name)===category || name.startsWith(category+" - ") || !!legacyRegional[category]?.includes(name);
    return name.startsWith(category + " - ");
}
function iconFor(name) {
    if (name.startsWith("Anime - ")) return "✨";
    const country = countryFor(name);
    if (country) return country.flag;
    const regional = regionalCategories.find(c=>c[0]===regionFor(name));
    if (regional && name.includes(" - ")) return regional[1];
    if (name.startsWith("Choir - ")) return "🎙️";
    if (name.startsWith("Orchestral - ")) return "🎻";
    if (name.startsWith("Percussion - ") || /Handpan|Marimba|Glockenspiel|Kalimba/.test(name)) return "🥁";
    if (/Music Box/.test(name)) return "🎶";
    if (/Piano|Organ|Accordion/.test(name)) return "🎹";
    if (/Guitar|Ukulele|Rock|Metal/.test(name)) return "🎸";
    if (/Violin|Cello|Erhu|Strings/.test(name)) return "🎻";
    if (/Flute|Bansuri|Shakuhachi/.test(name)) return "🪈";
    if (/Saxophone|Jazz/.test(name)) return "🎷";
    if (/Trumpet/.test(name)) return "🎺";
    if (/Harp|Sitar|Koto/.test(name)) return "🪕";
    if (name.startsWith("Electronic") || name.startsWith("Synth")) return "🎛️";
    if (name.startsWith("Soundtrack")) return "🎬";
    if (name.startsWith("World")) return "🌏";
    if (name.startsWith("Custom")) return "✎";
    return "🎵";
}
const names = Object.keys(PRESETS);
function make(tag, cls, text) {
    const element = document.createElement(tag);
    if (cls) element.className = cls;
    if (text != null) element.textContent = text;
    return element;
}
function button(cls,text) {
    const b=make("button",cls,text); b.type="button"; return b;
}
let activeDialog;
export function openPresetBrowser(currentPreset, onSelect, makePreview = name => PRESETS[name]) {
    if (activeDialog?.open) activeDialog.close();
    if (!document.getElementById("yue2-preset-browser-css")) {
        const css = make("link");
        css.id = "yue2-preset-browser-css";
        css.rel = "stylesheet";
        css.href = new URL("./preset_browser.css", import.meta.url).href;
        document.head.append(css);
    }
    const dialog=make("dialog","yue2-browser");
    activeDialog=dialog;
    dialog.setAttribute("aria-label","YuE2 preset browser");
    let selected = Object.hasOwn(PRESETS,currentPreset) ? currentPreset : names[0];
    let category=countryFor(selected)?.name || "all";
    const heading=make("header","yue2-head");
    const title=make("div","yue2-title");
    title.append(make("span","yue2-brand","♫"),make("div","", "Style Library"));
    const count=make("span","yue2-count",`${names.length-1} presets`);
    const close=button("yue2-close","×");
    close.setAttribute("aria-label","Close preset browser");
    close.onclick=()=>dialog.close();
    heading.append(title,count,close);
    const layout=make("div","yue2-layout");
    const nav=make("nav","yue2-nav");
    nav.setAttribute("aria-label","Preset categories");
    const navButtons=new Map();
    const main=make("section","yue2-main");
    const searchBar=make("div","yue2-search");
    searchBar.append(make("span","","⌕"));
    const search=make("input","yue2-search-input");
    search.type="search"; search.placeholder="Search all presets…";
    search.setAttribute("aria-label","Search all presets");
    searchBar.append(search);
    const top=make("div","yue2-list-head");
    const sub=make("strong");
    const resultsCount=make("span","yue2-muted");
    top.append(sub,resultsCount);
    const cards=make("div","yue2-cards");
    main.append(searchBar,top,cards);
    const detail=make("aside","yue2-detail");
    const detailLabel=make("div","yue2-muted","SELECTED PRESET");
    const emblem=make("div","yue2-emblem");
    const detailName=make("h3");
    const previewLabel=make("div","yue2-muted","STYLE PROMPT");
    const preview=make("p","yue2-preview");
    const hint=make("p","yue2-hint","You can edit the full prompt in the node after applying a preset.");
    const apply=button("yue2-apply","Use preset");
    apply.onclick=()=>{onSelect(selected);dialog.close();};
    detail.append(detailLabel,emblem,detailName,previewLabel,preview,hint,apply);
    function renderDetail() {
        emblem.textContent = iconFor(selected);
        detailName.textContent = selected;
        preview.textContent = makePreview(selected) || "Write your own style prompt in the node.";
    }
    function render() {
        const query=search.value.trim().toLowerCase();
        const words=query.split(/\s+/).filter(Boolean);
        const filtered=names.filter(name => (query || matchesCategory(name,category)) &&
            words.every(word => searchTerms(name).includes(word)));
        sub.textContent=query?"Search results":categories.find(c=>c[0]===category)?.[2] || "Presets";
        resultsCount.textContent=`${filtered.length} results`;
        for(const [id,b] of navButtons) b.setAttribute("aria-pressed",String(!query&&id===category));
        cards.replaceChildren();
        if (!filtered.length) cards.append(make("div","yue2-empty","No matching presets. Try another instrument or genre."));
        for (const name of filtered) {
            const tile=button("yue2-tile","");
            tile.setAttribute("aria-pressed",String(name===selected));
            tile.title=name;
            tile.append(make("span","yue2-tile-icon",iconFor(name)),make("span","yue2-tile-name",(!query && category!=="all" && category!=="World" && name.startsWith((category==="choir"?"Choir":category==="percussion"?"Percussion":category)+" - ")) ? name.split(" - ").slice(1).join(" - ") : name));
            tile.onclick=()=>{
                selected=name;
                for(const item of cards.children) item.setAttribute("aria-pressed",String(item===tile));
                renderDetail();
            };
            tile.ondblclick=()=>{selected=name;apply.click();};
            cards.append(tile);
        }
        cards.scrollTop=0;
    }
    function addCategory(container, [id,icon,label]) {
        const b=button("yue2-category","");
        b.append(make("span","yue2-cat-icon",icon),make("span","yue2-cat-name",label),make("span","yue2-cat-count",String(names.filter(n=>matchesCategory(n,id)).length)));
        b.onclick=()=>{category=id;search.value="";render();};
        navButtons.set(id,b);container.append(b);
    }
    for (const item of coreCategories) addCategory(nav,item);
    nav.append(make("div","yue2-nav-section","AROUND THE WORLD"));
    addCategory(nav,regionalCategories[0]);
    for(const [groupLabel,parents] of worldGroups) {
        const group=make("details","yue2-country-group");
        const summary=make("summary","yue2-group-summary",groupLabel);
        const body=make("div","yue2-group-content");
        group.append(summary,body);
        for(const parent of parents) {
            const item=regionalCategories.find(c=>c[0]===parent);
            if(item) addCategory(body,item);
            const children=COUNTRY_CATEGORIES.filter(c=>c.region===parent).sort((a,b)=>a.name.localeCompare(b.name));
            for(const country of children) addCategory(body,[country.name,country.flag,country.name]);
        }
        group.open=parents.includes(regionFor(selected));
        nav.append(group);
    }
    addCategory(nav,["custom","✎","Custom"]);
    search.addEventListener("input",render);
    search.addEventListener("keydown",e=>{if(e.key==="Enter" && cards.children.length===1 && cards.firstElementChild.tagName==="BUTTON"){e.preventDefault();cards.firstElementChild.click();}});
    layout.append(nav,main,detail);
    dialog.append(heading,layout);
    dialog.addEventListener("close",()=>{dialog.remove();if(activeDialog===dialog) activeDialog=null;});
    dialog.addEventListener("click",e=>{if(e.target===dialog){const r=dialog.getBoundingClientRect();if(e.clientX<r.left||e.clientX>r.right||e.clientY<r.top||e.clientY>r.bottom)dialog.close();}});
    // Keep typing shortcuts from bubbling into the ComfyUI canvas.
    dialog.addEventListener("keydown",e=>{if(e.key!=="Escape")e.stopPropagation();});
    dialog.addEventListener("keyup",e=>e.stopPropagation());
    document.body.append(dialog);
    render();renderDetail();
    dialog.showModal();
    search.focus();
    return dialog;
}
