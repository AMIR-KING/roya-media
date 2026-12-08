#!/usr/bin/env python3
"""Roya Media 1.2.10.18 (code 160) — ITEM #268: isValidMedia content filter.

Adds a non-movie content filter (isValidMedia) and applies it to every data
entry: feed, IndexedDB cache, search, favorites, history, new-content
notifications. Keywords come from blocklist.json (embedded default +
best-effort fetch at boot, merged). On a new app version, rmPurgeInvalidMedia
runs once in rmBoot and removes invalid items already stored in the cache
and the user's lists.

Invalid item: title/desc/poster contains a blocklist keyword, OR an
announcement poster, OR no media signal at all (no year, no genre, no
rating, no valid video source).
"""
import os

P = "/home/hatch/workspace/roya/fixed/index.html"
h = open(P, encoding="utf-8").read()

def rep(old, new, expect=1):
    global h
    n = h.count(old)
    assert n == expect, f"expected {expect} x {old[:80]!r}, found {n}"
    h = h.replace(old, new)

ZWNJ = "\u200c"   # U+200C (نیم‌فاصله)
ZWJ = "\u200d"    # U+200D

# ---------------------------------------------------------------- A: core
# Insert after isSpamCatalogItem, before isBlockedId.
A_OLD = (
    '  if (/نصب\\s*(کنید|نمایید|کن)\\b/.test(d) && /(تلگرام|کانال|ویندوز|windows)/i.test(d)) return true;\n'
    '  return false;\n'
    '}\n'
    'function isBlockedId(id){'
)
A_NEW = (
    '  if (/نصب\\s*(کنید|نمایید|کن)\\b/.test(d) && /(تلگرام|کانال|ویندوز|windows)/i.test(d)) return true;\n'
    '  return false;\n'
    '}\n'
    '/* ===== ITEM #268: isValidMedia — non-movie content filter =====\n'
    '   An item is NOT a movie/series when: (a) its title/description/poster\n'
    '   contains a blocklist keyword (اطلاعیه، به‌روزرسانی، بروزرسانی، آپدیت،\n'
    '   نصب کنار نسخه، …), (b) its poster is an announcement poster, or\n'
    '   (c) it has NO media signal at all: no year, no genre, no rating and\n'
    '   no valid video source. Keywords come from blocklist.json (embedded\n'
    '   default below + best-effort fetch at boot, merged over it).\n'
    '   Applied at every data entry: rmNormItem, dnParseItem, suParseTitle,\n'
    '   rmFeedMergeItems, dnIdbPut/dnIdbRestoreAll, rmRestoreCatCache,\n'
    '   rmSaveCatCache, rmRenderFavs, rmRenderHistory. rmPurgeInvalidMedia\n'
    '   runs once per app version in rmBoot and removes invalid items already\n'
    '   stored in the cache and the user lists. */\n'
    'var RM_BLOCKLIST_DEFAULT=["اطلاعیه","به' + ZWNJ + 'روزرسانی","بروزرسانی","به روز رسانی","بروزرسانی","آپدیت","نصب کنار نسخه","نصب نسخه"];\n'
    'var RM_BLOCKLIST=RM_BLOCKLIST_DEFAULT.slice();\n'
    'var RM_BLOCKLIST_RE=null;\n'
    'function rmNormBlockText(s){try{return String(s||"").replace(/[' + ZWNJ + ZWJ + ']/g,"").replace(/\\s+/g," ").trim().toLowerCase();}catch(e){return "";}}\n'
    'function rmBuildBlocklistRe(list){var parts=[];(list||[]).forEach(function(k){var n=rmNormBlockText(k);if(!n)return;parts.push(n.replace(/[.*+?^${}()|[\\]\\\\]/g,"\\\\$&").replace(/ /g,"\\\\s*"));});if(!parts.length)return /$^/;return new RegExp(parts.join("|"),"i");}\n'
    'function rmBlocklistRe(){if(!RM_BLOCKLIST_RE)RM_BLOCKLIST_RE=rmBuildBlocklistRe(RM_BLOCKLIST);return RM_BLOCKLIST_RE;}\n'
    'function rmIsBlockedText(s){var t=rmNormBlockText(s);if(!t)return false;try{return rmBlocklistRe().test(t);}catch(e){return false;}}\n'
    'function rmIsAnnouncementPoster(poster){return rmIsBlockedText(poster);}\n'
    'function rmHasVideoSource(m){try{var srcs=m.sources||m.source||[];if(Array.isArray(srcs))for(var i=0;i<srcs.length;i++){var u=String((srcs[i]&&(srcs[i].url||srcs[i].src||srcs[i].file))||srcs[i]||"");if(/^https?:\\/\\//i.test(u)&&(/\\.(mp4|mkv|webm|m3u8)(\\?|#|$)/i.test(u)||/video|stream|cdn|dl\\./i.test(u)))return true;}var v=String(m.video||m.file||m.url||m.streamUrl||"");if(/^https?:\\/\\//i.test(v))return true;}catch(e){}return false;}\n'
    'function isValidMedia(m){if(!m||typeof m!=="object")return false;var title=String(m.fa||m.en||m.title||m.name||"");var desc=String(m.desc||m.descEn||m.overview||"");var poster=String(m.img||m.cover||m.poster||m.image||"");if(rmIsBlockedText(title)||rmIsBlockedText(desc)||rmIsBlockedText(poster))return false;try{if(typeof isSpamCatalogItem==="function"&&isSpamCatalogItem(m.fa||"",m.en||"",desc))return false;}catch(e){}if(rmIsAnnouncementPoster(poster))return false;var hasYear=(+m.year||0)>0;var hasGenre=(Array.isArray(m.genres)&&m.genres.length>0)||!!String(m.genre||"").trim();var hasRate=(+m.rate||+m.vote_average||0)>0;if(!hasYear&&!hasGenre&&!hasRate&&!rmHasVideoSource(m))return false;return true;}\n'
    'function rmLoadBlocklist(){try{fetch("blocklist.json",{cache:"no-store"}).then(function(r){if(!r.ok)throw new Error("http"+r.status);return r.json();}).then(function(j){if(j&&Array.isArray(j.keywords)&&j.keywords.length){var seen={},merged=RM_BLOCKLIST_DEFAULT.slice();merged.forEach(function(k){seen[rmNormBlockText(k)]=1;});j.keywords.forEach(function(k){var n=rmNormBlockText(k);if(n&&!seen[n]){seen[n]=1;merged.push(k);}});RM_BLOCKLIST=merged;RM_BLOCKLIST_RE=null;}}).catch(function(){});}catch(e){}}\n'
    'function rmPurgeInvalidMedia(){var VER_KEY="rellmedia.mediafilter.v1";var cur=0;try{cur=(typeof APP_VER!=="undefined"&&APP_VER)?+APP_VER.code||0:0;}catch(e){}var last=0;try{last=+localStorage.getItem(VER_KEY)||0;}catch(e){}if(cur&&last===cur)return 0;var removed=0;try{var keep=function(list){return list.filter(function(m){if(isValidMedia(m))return true;removed++;return false;});};if(Array.isArray(RM_MOVIES))RM_MOVIES=keep(RM_MOVIES);if(Array.isArray(RM_SERIES))RM_SERIES=keep(RM_SERIES);var byId={};RM_ALL.length=0;(RM_MOVIES.concat(RM_SERIES)).forEach(function(m){if(!m||!m.id)return;if(!byId[m.id])RM_ALL.push(m);byId[m.id]=m;});RM_BY_ID=byId;RM_ALL_VER++;var favs=loadFavs();Object.keys(favs).forEach(function(id){var m=rmById(id);if(m&&!isValidMedia(m)){delete favs[id];removed++;}});saveFavs(favs);var wl=loadWatchlist().filter(function(id){var m=rmByIdAny(id);if(m&&!isValidMedia(m)){removed++;return false;}return true;});saveWatchlist(wl);var hist=loadHistoryIds().filter(function(id){var m=rmById(id);if(m&&!isValidMedia(m)){removed++;return false;}return true;});saveHistoryIds(hist);try{dnIdbOpen(function(db){if(!db)return;try{var st=db.transaction("titles","readwrite").objectStore("titles");var rq=st.getAll();rq.onsuccess=function(){(rq.result||[]).forEach(function(it){if(!isValidMedia(it)){try{st.delete(it.id);}catch(e){}}});};}catch(e){}});}catch(e){}try{rmSaveCatCache();}catch(e){}}catch(e){}try{localStorage.setItem(VER_KEY,String(cur));}catch(e){}return removed;}\n'
    'function isBlockedId(id){'
)
rep(A_OLD, A_NEW)
print("A: isValidMedia + blocklist core added")

# ---------------------------------------------------------------- B: dnParseItem
rep(
    '     rmFeedCategory (feed/notifications only). */\n'
    '  return _it;\n'
    '}',
    '     rmFeedCategory (feed/notifications only). */\n'
    '  if(!isValidMedia(_it))return null; /* ITEM #268: non-movie filter */\n'
    '  return _it;\n'
    '}'
)
print("B: dnParseItem filters invalid items")

# ---------------------------------------------------------------- C: suParseTitle
rep(
    '  return { id: "s" + t.id, suId: t.id, suSlug: t.slug || "", src: "su", type: type,',
    '  var _m = { id: "s" + t.id, suId: t.id, suSlug: t.slug || "", src: "su", type: type,'
)
rep(
    '    sources: [], subs: [], trailer: "", trailers: [], crew: { country: "" }, page: "" };\n'
    '}',
    '    sources: [], subs: [], trailer: "", trailers: [], crew: { country: "" }, page: "" };\n'
    '  if(!isValidMedia(_m))return null; /* ITEM #268: non-movie filter */\n'
    '  return _m;\n'
    '}'
)
print("C: suParseTitle filters invalid items")

# ---------------------------------------------------------------- D: rmNormItem
rep(
    'function rmNormItem(raw,src){\n'
    '  if(src==="su")return rmNormSU(raw);\n'
    '  try{if(typeof dnParseItem==="function"){var n=dnParseItem(raw);if(n)return n;}}catch(e){}\n'
    '  return rmNormDNLocal(raw);\n'
    '}',
    'function rmNormItem(raw,src){\n'
    '  var out=null;\n'
    '  if(src==="su")out=rmNormSU(raw);\n'
    '  else{try{if(typeof dnParseItem==="function"){var n=dnParseItem(raw);if(n)out=n;}}catch(e){} if(!out){try{out=rmNormDNLocal(raw);}catch(e){}}}\n'
    '  if(!out)return null;\n'
    '  if(!isValidMedia(out))return null; /* ITEM #268: non-movie filter */\n'
    '  return out;\n'
    '}'
)
print("D: rmNormItem filters invalid items")

# ---------------------------------------------------------------- E: feed merge
rep(
    '  feedItems.forEach(function(f){\n'
    '    if(!f||f.dnId==null)return;\n',
    '  feedItems.forEach(function(f){\n'
    '    if(!f||f.dnId==null)return;\n'
    '    if(rmIsBlockedText(String(f.fa||"")+" "+String(f.en||""))||rmIsBlockedText(String(f.poster||f.cover||"")))return; /* ITEM #268: spam feed item never merges */\n'
)
rep(
    '      m=rmFeedBuildItem(f);\n'
    '      if(!m)return;\n',
    '      m=rmFeedBuildItem(f);\n'
    '      if(!m||!isValidMedia(m))return; /* ITEM #268: non-movie feed item never merges */\n'
)
print("E: rmFeedMergeItems filters spam feed items")

# ---------------------------------------------------------------- F: IndexedDB put
rep(
    'function dnIdbPut(item){\n'
    '  if (!item || !item.id) return;\n',
    'function dnIdbPut(item){\n'
    '  if (!item || !item.id) return;\n'
    '  if(!isValidMedia(item))return; /* ITEM #268: never cache a non-movie item */\n'
)
print("F: dnIdbPut filters invalid items")

# ---------------------------------------------------------------- G: IndexedDB restore
rep(
    '      rq.onsuccess = function(){\n'
    '        var list = rq.result || [];\n',
    '      rq.onsuccess = function(){\n'
    '        var list = (rq.result || []).filter(isValidMedia); /* ITEM #268: drop cached non-movie items */\n'
)
print("G: dnIdbRestoreAll filters invalid cached items")

# ---------------------------------------------------------------- H: catalog cache restore
rep(
    '  RM_MOVIES=rmSortAmericanFirst(rmDedupe(c.movies.filter(Boolean)));\n'
    '  RM_SERIES=rmSortAmericanFirst(rmDedupe(c.series.filter(Boolean)));\n',
    '  RM_MOVIES=rmSortAmericanFirst(rmDedupe(c.movies.filter(Boolean).filter(isValidMedia))); /* ITEM #268 */\n'
    '  RM_SERIES=rmSortAmericanFirst(rmDedupe(c.series.filter(Boolean).filter(isValidMedia))); /* ITEM #268 */\n'
)
print("H: rmRestoreCatCache filters invalid cached items")

# ---------------------------------------------------------------- I: catalog cache save
rep(
    '  var run=function(){ RM_CAT_SAVE_T=null; try{rmSyncCapCatalog();saveCatCacheMeta({t:Date.now(),movies:RM_MOVIES,series:RM_SERIES});}catch(e){} };',
    '  var run=function(){ RM_CAT_SAVE_T=null; try{rmSyncCapCatalog();saveCatCacheMeta({t:Date.now(),movies:RM_MOVIES.filter(isValidMedia),series:RM_SERIES.filter(isValidMedia)});}catch(e){} }; /* ITEM #268: never persist a non-movie item */'
)
print("I: rmSaveCatCache filters invalid items")

# ---------------------------------------------------------------- J: favorites
rep(
    '  var favItems=ids.map(rmById).filter(Boolean);\n',
    '  var favItems=ids.map(rmById).filter(Boolean).filter(isValidMedia); /* ITEM #268 */\n'
)
rep(
    '  var wl=loadWatchlist().map(rmByIdAny).filter(Boolean);\n',
    '  var wl=loadWatchlist().map(rmByIdAny).filter(Boolean).filter(isValidMedia); /* ITEM #268 */\n'
)
print("J: rmRenderFavs filters invalid items")

# ---------------------------------------------------------------- K: history
rep(
    'function rmRenderHistory(){\n'
    '  var host=$("#favHistoryGrid");if(!host)return;\n'
    '  var ids=loadHistoryIds();\n'
    '  var items=ids.map(rmById).filter(Boolean);\n',
    'function rmRenderHistory(){\n'
    '  var host=$("#favHistoryGrid");if(!host)return;\n'
    '  var ids=loadHistoryIds();\n'
    '  var items=ids.map(rmById).filter(Boolean).filter(isValidMedia); /* ITEM #268 */\n'
)
print("K: rmRenderHistory filters invalid items")

# ---------------------------------------------------------------- L: boot hooks
rep(
    '  rmRestoreCatCache(); /* RF1: cached catalog renders instantly, before any network */\n',
    '  rmRestoreCatCache(); /* RF1: cached catalog renders instantly, before any network */\n'
    '  try{rmLoadBlocklist();}catch(e){} /* ITEM #268: refresh keywords from blocklist.json */\n'
    '  try{rmPurgeInvalidMedia();}catch(e){} /* ITEM #268: once per version, purge stored non-movie items */\n'
)
print("L: rmBoot loads blocklist + purges invalid items once per version")

# ---------------------------------------------------------------- M: version bump (real change)
rep('var APP_VER = { code: 159, name: "1.2.10.17" };',
    'var APP_VER = { code: 160, name: "1.2.10.18" };')
rep('ROYA MEDIA&nbsp;&nbsp;v1.2.10.17', 'ROYA MEDIA&nbsp;&nbsp;v1.2.10.18')
print("M: version bumped to 1.2.10.18 (code 160)")

open(P, "w", encoding="utf-8").write(h)
print("patch_268 OK")

# blocklist.json into the APK assets (so fetch("blocklist.json") can work)
import shutil
shutil.copy("/home/hatch/workspace/roya/fixed/blocklist.json",
            "/home/hatch/workspace/roya/build/apk-1.2.10.10/assets/blocklist.json")
print("blocklist.json copied to APK assets")
