const assert=require("node:assert/strict"),p=require("./engine");
const d=p.sample(),r=p.run(d);assert.deepEqual(r.stats,{input:50,catalog:6,normalized:7,joined:49,accepted:42,rejected:8,skipped:0,total:8021,quality:84});assert.equal(r.reasons["Duplicate order ID"],1);assert.equal(r.reasons["Quantity outside rule"],2);assert.equal(r.clean.reduce((s,x)=>s+x.net_amount,0),8021);
const scoped=p.run(d,{region:"EU"});assert.equal(scoped.stats.input,scoped.stats.accepted+scoped.stats.rejected+scoped.stats.skipped);assert(scoped.stats.skipped>0);
const permissive=p.run(d,{requireEmail:false,dedupe:false,maxQty:200,strictPrice:false});assert.equal(permissive.stats.accepted,46);assert.equal(p.run(d,{normalize:false}).reasons["Unknown SKU"],8);
assert.throws(()=>p.validateSource("catalog",[d.catalog[0],d.catalog[0]]));assert.throws(()=>p.validateConfig({minQty:10,maxQty:1}));assert.throws(()=>p.parseCSV("a,b\n\"unclosed"));assert.equal(p.parseCSV('a,b\n"quoted, text",2')[0].a,"quoted, text");assert(p.csv([{v:"=1+1"}],["v"]).includes("'=1+1"));
console.log("JS engine tests passed");
