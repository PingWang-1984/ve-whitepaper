function runVEFormalChecks() {
  const gates = ["ok","invalid","unauthorized","type_mismatch","ambiguous","review_pending"];
  const anchors = ["ok","failed","pending"];
  const existence = ["supported","excluded","pending","conflict"];
  const witnesses = ["pass","not_complete","unknown"];
  const chains = ["yes","no","unknown"];

  // 1. Coarse product: test algebraic exclusivity and decision-tree agreement.
  function formula648(g,a,e,w,c) {
    const gate=g==="ok", grounded=gate&&a==="ok";
    const pos=grounded&&e==="supported", neg=grounded&&e==="excluded";
    return [
      ["true",pos&&w==="pass"],["false",neg],
      ["unanchored",gate&&a==="failed"],
      ["not_entered",pos&&w==="not_complete"&&c==="no"],
      ["suspended",pos&&w==="not_complete"&&c==="yes"]
    ].filter(v=>v[1]).map(v=>v[0]);
  }
  function decision648(g,a,e,w,c) {
    if(g!=="ok") return "gate:"+g;
    if(a==="failed") return "unanchored";
    if(a==="pending") return "progress:anchor";
    if(e==="pending") return "progress:existence";
    if(e==="conflict") return "progress:conflict";
    if(e==="excluded") return "false";
    if(w==="pass") return "true";
    if(w==="unknown") return "progress:observation";
    if(c==="unknown") return "progress:chain";
    return c==="yes"?"suspended":"not_entered";
  }
  const coarse={total:0,overlap:0,disagree:0,results:{}};
  for(const g of gates) for(const a of anchors)
  for(const e of existence) for(const w of witnesses) for(const c of chains) {
    coarse.total++;
    const f=formula648(g,a,e,w,c), d=decision648(g,a,e,w,c);
    if(f.length>1) coarse.overlap++;
    const ordinary=/^(gate|progress):/.test(d);
    if(f.length!==(ordinary?0:1)||(f.length===1&&f[0]!==d)) coarse.disagree++;
    coarse.results[d]=(coarse.results[d]||0)+1;
  }

  // 2. Strict snapshot schema: NA denotes non-applicability, not unknown.
  function valid(z) {
    const [g,a,e,w,c]=z;
    if(g!=="ok") return [a,e,w,c].every(v=>v==="NA");
    if(a==="NA") return false;
    if(a!=="ok") return [e,w,c].every(v=>v==="NA");
    if(e==="NA") return false;
    if(e!=="supported") return w==="NA"&&c==="NA";
    if(w==="NA") return false;
    return w==="not_complete"?c!=="NA":c==="NA";
  }
  function formal(z) {
    const [g,a,e,w,c]=z, gate=valid(z)&&g==="ok";
    const ground=gate&&a==="ok", pos=ground&&e==="supported";
    return [
      gate&&a==="failed",ground&&e==="excluded",pos&&w==="pass",
      pos&&w==="not_complete"&&c==="no",pos&&w==="not_complete"&&c==="yes"
    ].filter(Boolean).length;
  }
  const strict={total:0,valid:0,reject:0,formal:0,other:0,overlap:0,rejectFormal:0};
  for(const g of gates) for(const a of [...anchors,"NA"])
  for(const e of [...existence,"NA"]) for(const w of [...witnesses,"NA"])
  for(const c of [...chains,"NA"]) {
    const z=[g,a,e,w,c], v=valid(z), f=formal(z);
    strict.total++;
    if(v) {strict.valid++; if(f) strict.formal++; else strict.other++;}
    else {strict.reject++; if(f) strict.rejectFormal++;}
    if(f>1) strict.overlap++;
  }
  strict.examples=[
    ["ok","ok","excluded","pass","NA"],
    ["ambiguous","ok","supported","pass","NA"],
    ["ok","failed","supported","NA","NA"],
    ["ok","ok","conflict","pass","NA"],
    ["ok","ok","supported","unknown","no"],
    ["ok","ok","supported","not_complete","unknown"]
  ].map(z=>({z,valid:valid(z),formal:formal(z)}));

  // 3. Synthetic case vectors. Sufficiency and authenticity are GIVEN
  // review flags; this does not decide whether real documents suffice.
  const keys=q=>JSON.stringify([q.r,q.read,q.relation,q.roles,q.scope,q.te,q.context]);
  const q={r:"E",read:"specified",relation:"on",roles:["cat1","mat1"],
           scope:"room1",te:2025,context:"physical"};
  const ev=(id,opts={})=>({id,key:keys(q),cover:[2025,2025],available:2026,
    valid:true,sufficient:true,polarity:"+",positiveWitness:true,...opts});

  function evaluate(q,records,opts={}) {
    let {gate="ok",anchor="ok",chain="unknown",obsAudited=false,judge=2026}=opts;
    const eligible=records.filter(e=>e.key===keys(q)&&e.valid===true&&
      e.available<=judge&&e.cover[0]<=q.te&&e.cover[1]>=q.te);
    const p=eligible.some(e=>e.polarity==="+"&&e.sufficient===true);
    const n=eligible.some(e=>e.polarity==="-"&&e.sufficient===true);
    const x=p&&n?"conflict":p?"supported":n?"excluded":"pending";
    const w=eligible.some(e=>e.polarity==="+"&&e.sufficient===true&&e.positiveWitness===true)
      ?"pass":obsAudited===true?"not_complete":"unknown";
    if(gate!=="ok")return "gate:"+gate;
    if(anchor==="failed")return "unanchored";
    if(anchor!=="ok")return "progress:anchor";
    if(x==="conflict")return "progress:conflict";
    if(x==="pending")return "progress:existence";
    if(x==="excluded")return "false";
    if(w==="pass")return "true";
    if(w==="unknown")return "progress:observation";
    return chain==="yes"?"suspended":chain==="no"?"not_entered":"progress:chain";
  }

  const plus=ev("plus"),
        minus=ev("minus",{polarity:"-",positiveWitness:false}),
        validDerived=ev("prem",{positiveWitness:false});
  const tests=[
    ["affirmative witness",q,[plus],{},"true"],
    ["sufficient exclusion",q,[minus],{},"false"],
    ["no result does not exclude",q,[],{},"progress:existence"],
    ["failed referential anchor",q,[],{anchor:"failed"},"unanchored"],
    ["anchor lookup incomplete",q,[],{anchor:"pending"},"progress:anchor"],
    ["ambiguous fixed referent",q,[plus],{gate:"ambiguous"},"gate:ambiguous"],
    ["same path both",q,[plus,minus],{},"progress:conflict"],
    ["positive existence+chain",q,[validDerived],{obsAudited:true,chain:"yes"},"suspended"],
    ["positive existence+verified no chain",q,[validDerived],{obsAudited:true,chain:"no"},"not_entered"],
    ["positive existence+chain unreviewed",q,[validDerived],{obsAudited:true},"progress:chain"],
    ["positive existence+observation unreviewed",q,[validDerived],
      {obsAudited:false,chain:"no"},"progress:observation"],
    ["only relevant objects, not relation",q,[
      ev("cat",{key:keys({...q,relation:"exists",roles:["cat1"]})}),
      ev("mat",{key:keys({...q,relation:"exists",roles:["mat1"]})})],{},"progress:existence"],
    ["wrong time",q,[ev("old",{cover:[2023,2023]})],{},"progress:existence"],
    ["old footage historical target",{...q,te:2023},[
      ev("hist",{key:keys({...q,te:2023}),cover:[2023,2023]})],{},"true"],
    ["retrieved after frozen judgment",q,[ev("future",{available:2027})],{},"progress:existence"],
    ["wrong roles",q,[ev("swap",{key:keys({...q,roles:["mat1","cat1"]})})],{},"progress:existence"],
    ["wrong domain",q,[ev("story",{key:keys({...q,r:"S",context:"story-v1"})})],{},"progress:existence"],
    ["invalid claim provenance",q,[ev("bad",{valid:false})],{},"progress:existence"],
    ["incomplete exclusion",q,[ev("partial",{polarity:"-",positiveWitness:false,sufficient:false})],
      {},"progress:existence"],
    ["missing positive sufficiency",q,[ev("missing+",{sufficient:undefined})],{},"progress:existence"],
    ["missing negative sufficiency",q,[ev("missing-",{polarity:"-",positiveWitness:false,sufficient:undefined})],{},"progress:existence"],
    ["null sufficiency",q,[ev("null",{sufficient:null})],{},"progress:existence"],
    ["non-boolean sufficiency",q,[ev("string",{sufficient:"true"})],{},"progress:existence"],
    ["invalid validity string positive",q,[ev("bad+",{valid:"false"})],{},"progress:existence"],
    ["invalid validity string negative",q,[ev("bad-",{valid:"false",polarity:"-",positiveWitness:false})],{},"progress:existence"],
    ["invalid witness string",q,[ev("badw",{positiveWitness:"false"})],{obsAudited:false},"progress:observation"],
    ["invalid observation audit string",q,[validDerived],{obsAudited:"false",chain:"yes"},"progress:observation"],
    ["missing observation audit",q,[validDerived],{chain:"yes"},"progress:observation"],
    ["missing validity",q,[ev("missingv",{valid:undefined})],{},"progress:existence"],
    ["missing witness",q,[ev("missingw",{positiveWitness:undefined})],{obsAudited:false},"progress:observation"],
    ["explicit audited incomplete with chain",q,[validDerived],{obsAudited:true,chain:"yes"},"suspended"],
    ["explicit audited incomplete without chain",q,[validDerived],{obsAudited:true,chain:"no"},"not_entered"],
    ["unauthorized O",{...q,r:"O",context:"subject:b"},[],{gate:"unauthorized"},"gate:unauthorized"],
    ["pure circular gate",q,[plus],{gate:"invalid"},"gate:invalid"]
  ];
  const out=tests.map(([name,qq,rr,opts,expected])=>
    ({name,expected,actual:evaluate(qq,rr,opts)}));
  out.push({name:"independent paths + and -",expected:"true|false",
            actual:[evaluate(q,[plus]),evaluate(q,[minus])].join("|")});
  function aggregate(mode,complete,checks) {
    if(mode==="exists") {
      if(checks.some(x=>x==="+")) return "+";
      return complete&&checks.every(x=>x==="-")?"-":"?";
    }
    if(checks.some(x=>x==="-")) return "-";
    return complete&&checks.every(x=>x==="+")?"+":"?";
  }
  const quantTests=[
    ["exists",true,["-","+"],"+"],
    ["exists",false,["-"],"?"],
    ["exists",true,["-","-"],"-"],
    ["forall",false,["+"],"?"],
    ["forall",false,["-"],"-"],
    ["forall",true,["+","+"],"+"],
    ["exists",true,[],"-"],
    ["forall",true,[],"+"]
  ];
  for(const [mode,complete,checks,expected] of quantTests)
    out.push({name:"quant:"+mode+"/"+complete+"/"+checks.join(","),
      expected,actual:aggregate(mode,complete,checks)});
  return {coarse,strict,vectors:{
    total:out.length,passed:out.filter(v=>v.actual===v.expected).length,
    failed:out.filter(v=>v.actual!==v.expected),results:out
  }};
}

// For Node.js, uncomment:
console.log(JSON.stringify(runVEFormalChecks(), null, 2));