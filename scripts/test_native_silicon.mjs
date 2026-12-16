import assert from "node:assert/strict";
import {readFile} from "node:fs/promises";
import {createHash} from "node:crypto";
import {execFileSync} from "node:child_process";
import {createServer} from "node:http";
import {resolve,extname} from "node:path";

const root=resolve(process.cwd());
const manifest=JSON.parse(await readFile("publications/native-silicon/PUBLIC_RELEASE_MANIFEST.json","utf8"));
for(const flag of ["evidence_promoted","protected_source_disclosed","native_execution","physical_validation","equipment_interface"])assert.equal(manifest[flag],false);
assert.equal(manifest.files.length,5);
for(const entry of manifest.files){
  const data=await readFile(entry.path);
  const hash=createHash("sha1").update("blob "+data.length+"\0").update(data).digest("hex");
  assert.equal(hash,entry.git_blob_sha1,entry.path);
}
const html=await readFile("native-silicon.html","utf8");
const script=await readFile("native-silicon.js","utf8");
for(const path of ["index.html","research-publication.html"])assert((await readFile(path,"utf8")).includes('href="native-silicon.html"'));
for(const match of html.matchAll(/(?:href|src)="([^"]+)"/g)){
  const href=match[1];
  if(!href.startsWith("#")&&!href.includes("://")){
    const [path,fragment]=href.split("#",2);
    const bytes=await readFile(path);
    if(fragment&&path.endsWith(".html"))assert(bytes.toString("utf8").includes('id="'+decodeURIComponent(fragment)+'"'),"Missing linked HTML anchor: "+href);
  }
}
assert(!/\b(?:fetch\s*\(|XMLHttpRequest|sendBeacon|WebSocket|EventSource|importScripts|new\s+Image\s*\()/i.test(script));
assert(!/<(?:iframe|object|embed|form|base)\b/i.test(html));
assert.deepEqual([...html.matchAll(/<script\b[^>]*\bsrc="([^"]+)"/g)].map(x=>x[1]),["native-silicon.js"]);
assert(!/\.(?:zip|pptx|pdf)["']/i.test(html));
const node=execFileSync(process.execPath,["native-silicon.js"],{encoding:"utf8"});
assert.deepEqual(JSON.parse(node),{checks:2199,synthetic_triples:729});
console.log("PASS publication identity, source scope, navigation, no known outbound runtime primitives, and 2,199 arithmetic checks.");
if(process.argv.includes("--browser")){
 const {chromium}=await import("playwright");
 const requested=[];
 const types={".html":"text/html; charset=utf-8",".js":"text/javascript; charset=utf-8",".png":"image/png"};
 const server=createServer(async(req,res)=>{
  try{const u=new URL(req.url,"http://localhost"),path=resolve(root,"."+decodeURIComponent(u.pathname));assert(path.startsWith(root+"/"));requested.push(u.pathname);const data=await readFile(path);res.writeHead(200,{"Content-Type":types[extname(path)]||"application/octet-stream"});res.end(data);}catch{res.writeHead(404);res.end();}
 });
 await new Promise(r=>server.listen(0,"127.0.0.1",r));
 const base="http://127.0.0.1:"+server.address().port;
 let browser;
 try{
  browser=await chromium.launch({headless:true});
  const context=await browser.newContext({viewport:{width:1280,height:900},permissions:["clipboard-read","clipboard-write"]});
  const page=await context.newPage(),errors=[],external=[];
  page.on("pageerror",e=>errors.push(e.message));
  page.on("request",r=>{if(!r.url().startsWith(base))external.push(r.url());});
  await page.goto(base+"/native-silicon.html");
  const fixtures={matching:["3","3","MATCH","MATCH",["0","0","0"],["0","0","0"]],compensating:["3","3","MATCH","MISMATCH",["-0.25","0.25","0"],["-0.25","0","0"]],missing:["3","2.5","MISMATCH","MISMATCH",["0","0.5","0"],["0","0.5","0.5"]]};
  for(const [key,expected] of Object.entries(fixtures)){
   await page.locator('[data-case="'+key+'"]').click();
   const observed=[];for(const id of ["expected","reported","endpoint","interval"])observed.push(await page.locator("#"+id).textContent());
   observed.push(await page.locator("td.residual").allTextContents(),await page.locator("td.prefix").allTextContents());
   assert.deepEqual(observed,expected);
   assert.equal(await page.locator('[data-case="'+key+'"]').getAttribute("aria-pressed"),"true");
   assert.equal(await page.locator('[data-case][aria-pressed=true]').count(),1);
   await page.locator("#replay").click();
   assert((await page.locator("#replay-status").textContent()).includes("replay 1"));
   assert.deepEqual(await page.locator("td.prefix").allTextContents(),expected[5]);
   await page.locator("#share").click();
   await page.waitForFunction(()=>document.getElementById("replay-status").textContent.includes("copied"));
   const url=await page.evaluate(()=>navigator.clipboard.readText());
   assert.equal(new URL(url).searchParams.get("case"),key);
   await page.goto(url);
   assert.equal(await page.locator("#reported").textContent(),expected[1]);
  }
  await page.goto(base+"/native-silicon.html?case=__proto__");
  assert.equal(await page.locator("#interval").textContent(),"MISMATCH");
  assert.equal(await page.locator('[data-case="compensating"]').getAttribute("aria-pressed"),"true");
  for(const width of [360,768,1280]){
    await page.setViewportSize({width,height:850});
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false,"document overflow "+width);
  }
  const offline=await browser.newContext({javaScriptEnabled:false});
  const fallback=await offline.newPage();
  await fallback.goto(base+"/native-silicon.html");
  assert.equal(await fallback.locator("#reported").textContent(),"3");
  assert.equal(await fallback.locator("#interval").textContent(),"MISMATCH");
  await offline.close();
  assert.deepEqual(errors,[]);
  assert.deepEqual(external,[]);
  console.log("PASS real Chromium: three cases, replay, shared-state links, malformed-case fallback, mobile layout, static fallback and no external requests.");
  await context.close();
 }finally{if(browser)await browser.close();await new Promise(r=>server.close(r));}
}
