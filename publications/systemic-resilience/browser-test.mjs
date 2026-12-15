import { chromium } from "playwright";
import { createServer } from "node:http";
import { readFile } from "node:fs/promises";
import { resolve,extname,sep } from "node:path";
import assert from "node:assert/strict";
const root=process.cwd(),types={".html":"text/html",".js":"text/javascript",".mjs":"text/javascript",".css":"text/css",".png":"image/png"};
const server=createServer(async(req,res)=>{try{const p=resolve(root,"."+new URL(req.url,"http://localhost").pathname);if(!p.startsWith(root+sep))throw Error();res.setHeader("Content-Type",types[extname(p)]||"text/plain");res.end(await readFile(p))}catch{res.writeHead(404);res.end()}});
await new Promise(r=>server.listen(0,"127.0.0.1",r));
const b=await chromium.launch({headless:true});try{const page=await b.newPage({viewport:{width:1280,height:900},acceptDownloads:true});const errors=[];page.on("pageerror",e=>errors.push(String(e)));await page.goto("http://127.0.0.1:"+server.address().port+"/systemic-resilience.html");await page.waitForFunction(()=>document.querySelector("#status").textContent==="REFUSE");
await page.getByRole("button",{name:"Balanced continuation",exact:true}).click();assert.equal(await page.locator("#status").textContent(),"LAWFUL CONTINUANCE");
await page.locator("#auth-0-0").uncheck();assert.equal(await page.locator("#status").textContent(),"REFUSE");
await page.locator("#auth-0-0").check();assert.equal(await page.locator("#status").textContent(),"REQUIRES NEW FORMATION");
await page.locator("#fresh").click();assert.equal(await page.locator("#status").textContent(),"NEW CANDIDATE");
const dl=page.waitForEvent("download");await page.locator("#export").click();assert.equal((await dl).suggestedFilename(),"va-systemic-resilience-receipt.json");
for(const width of [1280,390,320]){await page.setViewportSize({width,height:850});assert(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+1),"horizontal overflow")}
assert.deepEqual(errors,[]);console.log("PASS browser scenario, authority removal, non-resumption, fresh candidate, export, responsive layout");}finally{await b.close();server.close()}
