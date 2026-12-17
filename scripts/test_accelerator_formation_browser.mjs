import {chromium} from 'playwright';
import {createServer} from 'node:http';
import {readFile} from 'node:fs/promises';
import assert from 'node:assert/strict';

const root=new URL('../',import.meta.url);
const files={'/accelerator-formation.html':['accelerator-formation.html','text/html; charset=utf-8'],
  '/accelerator-formation-explorer.mjs':['accelerator-formation-explorer.mjs','text/javascript; charset=utf-8']};
const server=createServer(async(req,res)=>{
  const match=files[req.url];
  if (!match) {res.writeHead(404).end();return;}
  try {res.writeHead(200,{'Content-Type':match[1]});res.end(await readFile(new URL(match[0],root)));}
  catch {res.writeHead(500).end();}
});
await new Promise((resolve,reject)=>{server.once('error',reject);server.listen(0,'127.0.0.1',resolve);});
let browser;
try {
  browser=await chromium.launch({headless:true});
  for(const viewport of [{width:1440,height:900},{width:390,height:844}]){
    const page=await browser.newPage({viewport});
    const errors=[];page.on('pageerror',error=>errors.push(error.message));
    await page.goto('http://127.0.0.1:'+server.address().port+'/accelerator-formation.html');
    await page.waitForSelector('#examiner-output h3');
    let output=page.locator('#examiner-output');
    assert.match(await output.innerText(),/Arithmetic conditions satisfied/);
    await page.locator('#capacity-limit').fill('8');
    await page.locator('#examiner-form button[type=submit]').click();
    assert.match(await output.innerText(),/Arithmetic conditions not satisfied/);
    await page.locator('#reset-examiner').click();
    assert.match(await output.innerText(),/Arithmetic conditions satisfied/);
    await page.locator('#discrepancy').fill('1');
    await page.locator('#examiner-form button[type=submit]').click();
    assert.match(await output.innerText(),/Aggregate conservation: match/);
    assert.match(await output.innerText(),/Exact local correspondence: mismatch/);
    assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth>innerWidth),false);
    assert.deepEqual(errors,[]);
    await page.locator('a.entrance[href="#amd"]').click();
    assert.equal(await page.evaluate(()=>location.hash),'#amd');
    await page.close();
    console.log(viewport.width+'px: navigation, live arithmetic, changed conditions, reset and layout PASS');
  }
} finally {if(browser) await browser.close();await new Promise(resolve=>server.close(resolve));}
