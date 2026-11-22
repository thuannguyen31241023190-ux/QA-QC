const fs=require('fs'),vm=require('vm'),assert=require('assert');
const html=fs.readFileSync(require('path').resolve(__dirname,'../dashboard.html'),'utf8');
const data=JSON.parse(html.match(/<script id="data" type="application\/json">([\s\S]*?)<\/script>/)[1]);
const source=html.match(/<\/script><script>([\s\S]*?)<\/script>/)[1];
const elements=new Map();let download;
function element(){return {value:'',textContent:'',innerHTML:'',children:[],events:{},append(x){this.children.push(x)},addEventListener(e,f){this.events[e]=f},click(){download=this}}}
const get=id=>{if(!elements.has(id))elements.set(id,element());return elements.get(id)};get('data').textContent=JSON.stringify(data);
const urls=new Map();const ctx=vm.createContext({document:{getElementById:get,createElement:element},Blob,URL:{createObjectURL(b){urls.set('blob:test',b);return 'blob:test'},revokeObjectURL(){}},setTimeout(){}});
vm.runInContext(source,ctx);
assert.equal(get('total').textContent,108);assert.equal(get('pass').textContent,108);assert.equal(get('shown').textContent,'108 / 108 phép kiểm');
get('group').value='Input';get('group').events.input();assert.equal(get('shown').textContent,'21 / 108 phép kiểm');
get('group').value='';get('search').value='KH-085';get('search').events.input();assert.equal(get('shown').textContent,'1 / 108 phép kiểm');assert(get('rows').innerHTML.includes('RT-002'));
get('search').value='';get('result').value='FAIL';get('result').events.input();assert.equal(get('shown').textContent,'0 / 108 phép kiểm');
get('result').value='';get('role').value='OWNER';get('role').events.input();assert(get('rows').innerHTML.includes('OWNER'));
get('csv').onclick();assert(download.download.endsWith('.csv'));
Promise.all([urls.get('blob:test').text(),urls.get('blob:test').arrayBuffer()]).then(([text,buf])=>{assert.deepEqual(Array.from(new Uint8Array(buf).slice(0,3)),[239,187,191]);assert(text.includes('\r\n'));assert(!text.includes('\\r\\n'));console.log('PASS dashboard data, filtering, retest link and CSV BOM/newlines');});
