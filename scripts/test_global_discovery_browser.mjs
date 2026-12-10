import assert from "node:assert/strict";
import {createServer} from "node:http";
import {readFile} from "node:fs/promises";
import {resolve, extname} from "node:path";
import {chromium} from "playwright";

const root=resolve(process.cwd());
const types={".html":"text/html; charset=utf-8",".js":"text/javascript; charset=utf-8",".css":"text/css; charset=utf-8",".json":"application/json"};
const server=createServer(async(req,res)=>{
  try{
    const u=new URL(req.url,"http://localhost"), path=resolve(root,"."+decodeURIComponent(u.pathname));
    assert(path.startsWith(root+"/"));
    const body=await readFile(path);
    res.writeHead(200,{"Content-Type":types[extname(path)]||"application/octet-stream"});
    res.end(body);
  }catch{res.writeHead(404);res.end();}
});
await new Promise(r=>server.listen(0,"127.0.0.1",r));
const base="http://127.0.0.1:"+server.address().port;
let browser;
try{
  browser=await chromium.launch({headless:true});
  const context=await browser.newContext({viewport:{width:1280,height:900},permissions:["clipboard-read","clipboard-write"]});
  const page=await context.newPage();
  const errors=[];
  page.on("pageerror",e=>errors.push(e.message));
  await page.goto(base+"/global-discovery.html");
  await page.waitForFunction(()=>document.querySelector("#parity .status").textContent.includes("Every pair"));
  assert.equal(await page.locator(".exhibit").count(),10);
  const ids=await page.locator(".exhibit").evaluateAll(a=>a.map(x=>x.id));
  for(const language of ["en","es","fr","pt"]){
    await page.locator("#language").selectOption(language);
    assert.equal(await page.locator("html").getAttribute("lang"),language);
    for(const id of ids){
      const card=page.locator("#"+id),input=card.locator("input[type=range]");
      const min=await input.getAttribute("min"),max=await input.getAttribute("max");
      for(const value of [min,max]){
        await input.evaluate((el,v)=>{el.value=v;el.dispatchEvent(new Event("input",{bubbles:true}));},value);
        assert.equal(await card.locator("output").textContent(),value+(id==="parity"?"%":""));
        assert((await card.locator(".status").textContent()).trim().length>0);
        assert((await card.locator(".formula").textContent()).trim().length>0);
        if(id==="parity"){
          assert((await card.locator("[data-pair]").allTextContents()).every(x=>x==="25%"));
          const sum=(await card.locator(".prob").allTextContents()).reduce((n,x)=>n+parseFloat(x),0);
          assert.equal(sum,100);
          assert.equal(await card.locator(".even-value").textContent(),value+"%");
        }
      }
      for(const button of await card.locator("[data-preset]").all()){
        const value=await button.getAttribute("data-preset");
        await button.click();
        assert.equal(await input.inputValue(),value);
        assert.equal(await button.getAttribute("aria-pressed"),"true");
      }
      await card.locator(".reset").click();
      assert.equal(await input.inputValue(),await input.getAttribute("value"));
    }
  }
  await page.locator("#language").selectOption("fr");
  await page.locator('#parity [data-preset="100"]').click();
  await page.locator("#parity .share").click();
  await page.waitForFunction(()=>document.querySelector("#parity .copied").textContent.length>0);
  const shared=await page.evaluate(()=>navigator.clipboard.readText());
  const url=new URL(shared);
  assert.equal(url.searchParams.get("lang"),"fr");
  assert.equal(url.searchParams.get("v"),"100");
  assert.equal(url.hash,"#parity");
  await page.goto(shared);
  assert.equal(await page.locator("#language").inputValue(),"fr");
  assert.equal(await page.locator("#v-parity").inputValue(),"100");
  await page.goto(base+"/global-discovery.html?lang=bogus&v=101#parity");
  assert.equal(await page.locator("#language").inputValue(),"en");
  assert.equal(await page.locator("#v-parity").inputValue(),"50");
  await page.setViewportSize({width:360,height:800});
  for(const language of ["en","es","fr","pt"]){
    await page.locator("#language").selectOption(language);
    const overflow=await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth);
    assert.equal(overflow,false,"mobile overflow "+language);
  }
  assert.deepEqual(errors,[]);
  console.log("PASS real Chromium: 10 exhibits, four languages, endpoint controls, presets, resets, exact shared state, invalid-state refusal and mobile overflow.");
  await context.close();
}finally{
  if(browser)await browser.close();
  await new Promise(r=>server.close(r));
}
