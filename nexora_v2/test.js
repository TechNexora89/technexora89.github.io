const a=require('./app.js'),assert=require('node:assert/strict');
let r=a.cleanSales(a.sample);assert.equal(r.total,1840);assert.equal(r.clean.length,8);assert.equal(r.reject.length,2);
assert.deepEqual(a.parseCsv('id,category,amount\n1,"Home, Office",12'),[['id','category','amount'],['1','Home, Office','12']]);assert.throws(()=>a.cleanSales('bad,header\n1,2'));
let f=a.runFlow('Urgent login error',{route:true,priority:true,summary:true,draft:true});assert.equal(f.queue,'Technical');assert.equal(f.priority,'High');assert.match(f.draft,/priority review/);
assert.equal(a.flightConflict({plane:'a',start:'2027-01-01T10:00',end:'2027-01-01T12:00',status:'Scheduled'},[{plane:'a',start:'2027-01-01T11:00',end:'2027-01-01T13:00',status:'Scheduled'}]),true);
assert.equal(a.flightConflict({plane:'a',start:'2027-01-01T10:00',end:'2027-01-01T11:00',status:'Scheduled'},[{plane:'a',start:'2027-01-01T11:00',end:'2027-01-01T13:00',status:'Scheduled'}]),false);
console.log('CSV, routing and schedule conflict tests passed.');
