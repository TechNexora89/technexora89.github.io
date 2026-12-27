(function(root){
const orders=[
{id:"PO-2401",vendor:"Aster Office Supply",item:"Ergonomic chairs",qty:20,unit:185},{id:"PO-2402",vendor:"Meridian Components",item:"Industrial sensors",qty:40,unit:120},{id:"PO-2403",vendor:"Northwind Packaging",item:"Shipping cartons",qty:500,unit:8},{id:"PO-2404",vendor:"Forma Systems",item:"Network switches",qty:12,unit:420},{id:"PO-2405",vendor:"Cobalt Logistics",item:"Freight pallets",qty:30,unit:92},{id:"PO-2406",vendor:"Aster Office Supply",item:"Desk lamps",qty:50,unit:48},{id:"PO-2407",vendor:"Meridian Components",item:"Control modules",qty:16,unit:260},{id:"PO-2408",vendor:"Northwind Packaging",item:"Protective inserts",qty:200,unit:12},{id:"PO-2409",vendor:"Forma Systems",item:"Access points",qty:20,unit:310}];
const receipts=orders.filter(o=>o.id!=="PO-2407").map((o,i)=>({id:"GR-"+(7101+i),po:o.id,qty:o.id==="PO-2402"?32:o.qty}));
const invoices=orders.map((o,i)=>({id:"INV-"+(8101+i),po:o.id,vendor:o.vendor,qty:o.qty,unit:o.id==="PO-2404"?475:o.unit,date:"2026-12-"+String(14+i).padStart(2,"0")})); invoices.push({...invoices[0],id:"INV-8110",date:"2026-12-24"}); invoices.push({id:"INV-8111",po:"PO-9999",vendor:"Delta Services",qty:1,unit:1800,date:"2026-12-25"}); invoices.push({...invoices[5],id:"INV-8112",qty:48,date:"2026-12-26"});
const sample=()=>JSON.parse(JSON.stringify({orders,receipts,invoices}));
function match(data,tolerance=0){
 const seen=new Set();
 return data.invoices.map(inv=>{
  const po=data.orders.find(o=>o.id===inv.po), gr=data.receipts.filter(r=>r.po===inv.po), received=gr.reduce((n,r)=>n+r.qty,0), total=Math.round(inv.qty*inv.unit*100)/100, issues=[];
  const fingerprint=[inv.po,inv.vendor.toLowerCase(),inv.qty,inv.unit].join("|");
  if(seen.has(fingerprint))issues.push({code:"DUPLICATE",label:"Possible duplicate invoice",severity:"high",amount:total,detail:"An earlier invoice has the same purchase order, vendor, quantity and unit price."}); seen.add(fingerprint);
  if(!po)issues.push({code:"NO_PO",label:"Purchase order missing",severity:"high",amount:total,detail:"No purchase order matches the referenced ID."});
  else{
   if(po.vendor.toLowerCase()!==inv.vendor.toLowerCase())issues.push({code:"VENDOR",label:"Vendor mismatch",severity:"high",amount:total,detail:"Invoice vendor differs from the purchase order."});
   if(!gr.length)issues.push({code:"NO_RECEIPT",label:"Receipt missing",severity:"high",amount:total,detail:"No receiving record was provided."});
   else if(inv.qty>received)issues.push({code:"RECEIPT_QTY",label:"Quantity not received",severity:"high",amount:(inv.qty-received)*inv.unit,detail:"Invoiced quantity exceeds documented received quantity."});
   if(inv.qty!==po.qty)issues.push({code:"PO_QTY",label:"Ordered quantity mismatch",severity:inv.qty>po.qty?"high":"medium",amount:Math.max(0,inv.qty-po.qty)*inv.unit,detail:"Invoiced quantity differs from ordered quantity."});
   if(Math.abs(inv.unit-po.unit)>po.unit*tolerance/100+1e-8)issues.push({code:"PRICE",label:"Unit price variance",severity:"medium",amount:Math.max(0,inv.unit-po.unit)*inv.qty,detail:"Invoice unit price exceeds the allowed variance or differs below it."});
  }
  return {inv,po,gr,received,total,issues,status:issues.length?(issues.some(i=>i.severity==="high")?"High risk":"Review"):"Matched",exposure:Math.round(Math.min(total,Math.max(0,...issues.map(i=>i.amount)))*100)/100};
 });
}
function parseCSV(s){let rows=[],row=[],field="",q=false;for(let i=0;i<s.length;i++){let c=s[i];if(c==='"'){if(q&&s[i+1]==='"'){field+='"';i++;}else q=!q;}else if(c===","&&!q){row.push(field);field="";}else if((c==="\n"||c==="\r")&&!q){if(c==="\r"&&s[i+1]==="\n")i++;row.push(field);if(row.some(Boolean))rows.push(row);row=[];field="";}else field+=c;}if(q)throw Error("Unclosed CSV quote");row.push(field);if(row.some(Boolean))rows.push(row);if(rows.length<2)throw Error("CSV needs header and data");const headers=rows.shift().map(x=>x.trim().replace(/^\uFEFF/,""));return rows.map(r=>{if(r.length!==headers.length)throw Error("CSV column count mismatch");return Object.fromEntries(headers.map((h,i)=>[h,r[i].trim()]));});}
const schemas={orders:["id","vendor","item","qty","unit"],receipts:["id","po","qty"],invoices:["id","po","vendor","qty","unit","date"]};
function validate(kind,rows){if(!schemas[kind])throw Error("Unknown source");let ids=new Set();return rows.map((r,i)=>{let o={};for(let k of schemas[kind]){if(r[k]===undefined||String(r[k]).trim()==="")throw Error("Row "+(i+2)+": missing "+k);o[k]=["qty","unit"].includes(k)?Number(r[k]):String(r[k]).trim();if(typeof o[k]==="number"&&(!Number.isFinite(o[k])||o[k]<0|| (k==="qty"&&(!Number.isInteger(o[k])||o[k]===0))))throw Error("Row "+(i+2)+": invalid "+k);}if(ids.has(o.id))throw Error("Duplicate ID "+o.id);ids.add(o.id);return o;});}
function csv(rows,keys){return [keys.join(","),...rows.map(r=>keys.map(k=>'"'+String(r[k]??"").replace(/"/g,'""')+'"').join(","))].join("\n");}
const api={sample,match,parseCSV,validate,csv,schemas};if(typeof module!=="undefined")module.exports=api;else root.Proof=api;
})(globalThis);
