// 12-slide deck from charts/deck_data.json. Run: PPTX_SKILL=<pptx skill dir> node build_deck.js
const path=require("path"),fs=require("fs"),pptxgen=require("pptxgenjs");
const {applyTheme}=require(process.env.PPTX_SKILL+"/scripts/apply_theme.js");
const D=JSON.parse(fs.readFileSync(path.join(__dirname,"charts","deck_data.json"),"utf8")),F=D.F;
const OUT=path.join(__dirname,"..","03_deliverables","Amazon_Operations_Executive_Deck.pptx");
const X={dk1:"191919",lt1:"FFFFFF",dk2:"08090B",lt2:"F5F5F4",accent1:"B45309",accent2:"A8A29E",accent3:"FFC900",accent4:"D97706",accent5:"78350F",accent6:"666666",hlink:"92400E",folHlink:"78350F"};
const T="Amazon: Retail Operations and Supply Chain Strategy",A="Arial",W=13.333,M=.6;
const pres=new pptxgen();pres.layout="LAYOUT_WIDE";pres.theme={headFontFace:A,bodyFontFace:A};pres.title=T;pres.author="Dinesh Navaneethan";
pres.defineSlideMaster({title:"DARK",background:{color:X.dk2},objects:[
 {placeholder:{options:{name:"title",type:"title",x:M,y:2,w:11,h:2.1,fontSize:44,bold:true,color:"F5F3EF",fontFace:A,valign:"top",align:"left",margin:0},text:""}},
 {placeholder:{options:{name:"body",type:"body",x:M,y:4.25,w:10.5,h:.9,fontSize:20,color:"C9C6BF",fontFace:A,align:"left",margin:0},text:""}}]});
pres.defineSlideMaster({title:"CONTENT",background:{color:X.lt1},objects:[
 {placeholder:{options:{name:"title",type:"title",x:M,y:.45,w:W-2*M,h:1.05,fontSize:28,bold:true,color:X.dk2,fontFace:A,valign:"top",align:"left",margin:0},text:""}},
 {text:{text:T,options:{x:M,y:7.06,w:8,h:.28,fontSize:10,fontFace:A,color:"757575",margin:0}}}],
 slideNumber:{x:W-M-.5,y:7.06,w:.5,h:.28,fontSize:10,fontFace:A,color:"757575",align:"right"}});
function slide(t,src,notes){const s=pres.addSlide({masterName:"CONTENT"});s.addText(t,{placeholder:"title"});
 s.addText(src,{x:M,y:6.68,w:W-2*M,h:.32,fontSize:11,fontFace:A,color:"757575",margin:0,isTextBox:true});s.addNotes(notes);return s;}
const tx=(s,t,x,y,w,h,o={})=>s.addText(t,Object.assign({x,y,w,h,fontSize:16,fontFace:A,color:X.dk1,margin:0,valign:"top",isTextBox:true},o));
const bl=(s,a,x,y,w,h,o={})=>tx(s,a.map((t,i)=>({text:t,options:{bullet:{indent:14},breakLine:i<a.length-1}})),x,y,w,h,Object.assign({paraSpaceAfter:12,fontSize:18},o));
const card=(s,x,y,w,h,c=X.lt2)=>s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w,h,fill:{color:c},line:{type:"none"},rectRadius:.08});
const stat=(s,big,lab,x,y,w,c=X.accent1)=>{tx(s,big,x,y,w,.65,{fontSize:36,bold:true,color:c});tx(s,lab,x,y+.7,w,.7,{fontSize:16});};
const AX=()=>({catAxisLabelFontSize:13,catAxisLabelFontFace:A,catAxisLabelColor:"444444",valAxisLabelFontSize:13,valAxisLabelFontFace:A,legendFontSize:13,legendFontFace:A});
const bar=o=>Object.assign(AX(),{barDir:"bar",valAxisHidden:true,valGridLine:{style:"none"},catAxisLineShow:false,showValue:true,dataLabelPosition:"outEnd",dataLabelFontSize:13,dataLabelFontFace:A,dataLabelColor:X.dk1,showLegend:false,barGapWidthPct:40,catAxisOrientation:"maxMin",valAxisMinVal:0},o);
const cell=(t,o={})=>({text:String(t),options:Object.assign({fontSize:14,fontFace:A,color:X.dk1,valign:"middle",border:[{type:"none"},{type:"none"},{type:"solid",pt:.75,color:"E0E0E0"},{type:"none"}],margin:[3,5,3,5]},o)});
const hd=t=>cell(t,{bold:true,border:[{type:"none"},{type:"none"},{type:"solid",pt:1.25,color:X.dk2},{type:"none"}]});
const tbl=(s,rows,x,y,w,colW,rowH,fs=14)=>s.addTable([rows[0].map(hd),...rows.slice(1).map(r=>r.map((c,j)=>cell(c,{bold:j===0,fontSize:fs})))],{x,y,w,colW,rowH});
const usd=v=>Math.abs(v)<5e4?"about zero":(v<0?"-":"+")+"$"+(Math.abs(v)/1e6).toFixed(1)+"m",mn=v=>"$"+(v/1e6).toFixed(1)+"m",pc=(v,k=0)=>(v*100).toFixed(k)+"%",loss=v=>v>.99?"over 99%":pc(v);
const SIMTAG="SIMULATED figures for one hypothetical metro same-day catchment. Not Amazon data, results or savings.";
let s;
// 1
s=pres.addSlide({masterName:"DARK"});s.addText(T,{placeholder:"title"});s.addText("Improving efficiency, resilience and customer experience",{placeholder:"body"});
tx(s,"Prepared by Dinesh Navaneethan",M,6.5,9,.35,{fontSize:14,color:"A8A29E"});
s.addNotes("Independent portfolio project from public information. Not commissioned by or affiliated with Amazon; nothing implies Amazon has adopted any recommendation. Not investment advice. Labels: F company fact, X independent, A analysis, R recommendation, S simulated.");
// 2
s=slide("Place stock better before adding more places to put it","Independent analysis of public information. Nothing here implies Amazon has adopted any recommendation.","Answer first. The case is modest and uncertain: say so. Ask for a pilot, not a rollout.");
[["Situation",["Shipping costs grew slower than paid units in 5 of the last 6 quarters [F]","Regionalised into 8 US regions [F]"]],["Problem",["Speed is moving to micro-sites, rural routes and low-value items [F, A]","Each makes parcels harder to fill and routes harder to make dense [A]"]],["Answer [R]",["Pilot demand-based placement, with a stop rule","Test consolidation cheaply","Fund ergonomics for safety","Add sites only where density pays"]]].forEach(([h,b],i)=>{const x=M+i*4.1;card(s,x,1.75,3.9,4.6,i===2?"FDF3E1":X.lt2);tx(s,h,x+.3,2.0,3.3,.45,{fontSize:20,bold:true,color:i===2?X.accent1:X.dk2});bl(s,b,x+.3,2.65,3.35,3.5);});
// 3
s=slide("No cost crisis today, but the margin has been thin","Source: Amazon Q3 2026 results release and earnings call. Growth rates are published rounded [F].","Q2 2026 is the one quarter where cost outran units; it included Prime Day and fuel inflation. Q3 excluding fuel: 8% against 12%.");
const q=["Q2 25","Q3 25","Q4 25","Q1 26","Q2 26","Q3 26"],ser=a=>a.map(i=>F["F"+i]);
s.addChart(pres.charts.BAR,[{name:"Shipping cost growth",labels:q,values:ser([22,23,24,25,26,27])},{name:"Paid unit growth",labels:q,values:ser([28,29,30,31,32,33])}],bar({x:M,y:1.55,w:8.2,h:4.95,barDir:"col",catAxisOrientation:"minMax",chartColors:[X.accent1,X.accent2],dataLabelFormatCode:"0%",showLegend:true,legendPos:"b"}));
stat(s,"$"+(F.F08/1000).toFixed(1)+"bn","shipping cost in 2025 [F]",9.2,1.8,3.5);stat(s,"$"+(F.F06/1000).toFixed(1)+"bn","fulfilment cost in 2025 [F]",9.2,3.3,3.5);stat(s,"-3.6%","underlying shipping cost per unit, Q3 2026, excluding fuel inflation [A]",9.2,4.8,3.5);
// 4
s=slide("The delivery promise is moving into harder territory","Sources: Amazon letters and filings [F]; Retail Dive for Amazon Now [X]; consequences are analysis [A].","Same Day sites are not the problem: Amazon calls them its lowest cost to serve. The strain is at the edges: micro-sites, rural, low-value items.");
tbl(s,[["Tier","What it offers","What is known","Where the strain is [A]"],["Large fulfilment centres","Widest range","Next-generation sites claim up to 25% faster processing","Distance and split orders"],["Same Day sites","Top 90,000+ items","Over 85 sites; lowest cost to serve","Item not held locally; peak sortation"],["Amazon Now micro-sites","About 30 minutes; thousands of items","Over 300 US cities and towns","Small baskets, low density, stock-outs"],["Rural delivery","Reach beyond cities","Over $4bn committed","Few drops per route"]],M,1.7,W-2*M,[2.8,2.6,3.6,3.13],.75,15);
tx(s,[{text:"More than 1.5bn items ",options:{bold:true,color:X.accent1}},{text:"reached Prime members the same day or overnight in Q3 2026 [F]. No on-time rate is published."}],M,5.75,W-2*M,.6,{fontSize:18});
// 5
s=slide("Parcel count and distance are set before anything is picked","Amazon descriptions of its process [F]; dashed steps are my reconstruction [A].","Steps 2 and 4 are planning decisions Amazon does not describe. They drive how far and in how many parcels an order travels.");
const lanes=["Customer","Planning systems","Fulfilment site","Transport"];
lanes.forEach((l,i)=>{card(s,M,1.6+i*1.2,W-2*M,1.1);tx(s,l,M+.15,1.6+i*1.2,1.55,1.1,{bold:true,valign:"middle",fontSize:14});});
D.steps.forEach((st,i)=>{const x=2.35+i*1.3,y=1.7+lanes.indexOf(st[2])*1.2;s.addShape(pres.shapes.ROUNDED_RECTANGLE,{x,y,w:1.22,h:.9,fill:{color:X.lt1},line:{color:i===1||i===3?X.accent1:X.dk2,width:1.25,dashType:st[3]==="Assumed"?"dash":"solid"},rectRadius:.06});tx(s,st[0]+". "+st[1],x+.06,y,1.1,.9,{fontSize:12,bold:true,align:"center",valign:"middle"});});
tx(s,"Resellable returns go back to stock. Orange outline: where placement and parcel count are decided.",M,6.35,11,.3,{fontSize:13,color:"666666"});
// 6
s=slide("Stock in the wrong place is the most consistent risk","Scores are my judgement [A]: severity x likelihood x difficulty of detection. Right-hand figures: share of 20,000 perturbed trials in the top five.","Only the top two are secure. Injury ranks second on severity; the Senate majority staff finding is disputed by Amazon and I have not read the report.");
const top=D.fail.slice(0,8);s.addChart(pres.charts.BAR,[{name:"Priority number",labels:top.map(f=>f[1]),values:top.map(f=>f[2])}],bar({x:M,y:1.55,w:8.4,h:5,chartColors:[X.accent1],valAxisMaxVal:55}));
stat(s,pc(top[0][3]),"of trials keep wrong placement in the top five",9.3,1.8,3.4);stat(s,pc(top[1][3]),"for injury from high-pace work",9.3,3.3,3.4);tx(s,"Below these two, the order is not secure.",9.3,4.9,3.4,.9,{fontSize:18,bold:true});
// 7
s=slide("Supply-chain strategy: eight positions","Position: company facts and filings [F, X]. Recommendations are mine [R].","Keep this slide for questions on resilience, suppliers, robotics and emissions.");
tbl(s,[["Area","Recommendation [R]"],...D.strategy.map(r=>[r[0],r[2]])],M,1.55,W-2*M,[3.2,8.93],.54,15);
// 8
s=slide("Of eight options, placement and consolidation lead, narrowly","Scores 1 to 5 and weights are mine [A]. Right-hand figures: share of random-weight trials in the top two.","Weights: cost 25, customer 20, resilience 20, ease 15, sustainability 10, safety 10. Placement is third when resilience is weighted most.");
s.addChart(pres.charts.BAR,[{name:"Weighted score",labels:D.options.map(o=>o[1]),values:D.options.map(o=>o[2])}],bar({x:M,y:1.55,w:8.4,h:5,chartColors:[X.accent1],dataLabelFormatCode:"0.00",valAxisMaxVal:4}));
stat(s,pc(D.options[0][3]),"of trials put placement in the top two",9.3,1.8,3.4);stat(s,pc(D.options[1][3]),"for order consolidation",9.3,3.3,3.4);tx(s,"The other six are too close to rank.",9.3,4.9,3.4,.9,{fontSize:18,bold:true});
// 9
s=slide("Density, not coverage, should set the number of sites","SIMULATED cost per order [S], cheapest item range at each site count. All parameters are assumed; routing and site capacity are ignored.","Direction matters more than the values. The result held across a sixteen-fold range of space cost in the sense that denser demand supports at least as many sites.");
s.addChart(pres.charts.LINE,["10000","30000","90000"].map(n=>({name:(+n).toLocaleString("en-US")+" orders a day",labels:D.sim[n].map(p=>p[0]+(p[0]>1?" sites":" site")),values:D.sim[n].map(p=>+p[1].toFixed(2))})),Object.assign(AX(),{x:M,y:1.55,w:8.4,h:4.95,chartColors:[X.accent2,X.accent1,"57534E"],lineSize:3,valAxisMinVal:4,valAxisMaxVal:11,valGridLine:{color:"E6E6E6",size:.75},showLegend:true,legendPos:"b",showValAxisTitle:true,valAxisTitle:"USD per order",valAxisTitleFontSize:13}));
bl(s,["10,000 orders a day: one site is cheapest","30,000: four sites","90,000: eight sites","Cutting range pays only where space is dear and demand is not dense"],9.3,1.9,3.4,4.4);
// 10
s=slide("The business case is positive only for placement, and uncertain",SIMTAG,"Ramp 10%, 70%, then 100%. Five years. Loss probability from 20,000 trials drawing each input across its range. Say plainly that the placement case loses money in many trials.");
const N={O1:"Demand-based placement",O2:"Order consolidation",O7:"Ergonomics and peak labour"};
tbl(s,[["Simulated, base case","Full-year benefit","Running cost a year","One-off cost","Five-year value","Chance of loss"],...["O1","O2","O7"].map(o=>[N[o],mn(D.bc[o].benefit),mn(D.bc[o].running),mn(D.bc[o].oneoff),usd(D.bc[o].npv),loss(D.bc[o].loss)])],M,1.7,W-2*M,[3.6,1.75,2,1.45,1.75,1.58],.62,16);
[[pc(D.be_split),"of extra parcels must be removed for placement to break even; base assumption 20%"],[usd(D.o2_after),"change in value from adding consolidation after placement: they overlap"],["$"+D.limit.toFixed(2),"highest incentive per order at which consolidation still adds value"]].forEach(([a,b],i)=>{const x=M+i*4.1;card(s,x,4.5,3.9,1.95,i===0?"FDF3E1":X.lt2);stat(s,a,b,x+.25,4.65,3.45);});
// 11
s=slide("Three years, three gates: stop early if the pilot fails","Roadmap, gates and targets are recommendations [R]. No process changes during the November and December peak.","Gate 1 is the one that matters: the pilot must remove at least the break-even share of extra parcels with no fall in availability.");
const gx=4.2,gw=8.5,X_=m=>gx+m*gw/36;
D.roadmap.forEach(r=>{s.addShape(pres.shapes.RECTANGLE,{x:X_(r[1])+.02,y:1.5,w:(r[2]-r[1])*gw/36-.04,h:.34,fill:{color:X.dk2},line:{type:"none"}});tx(s,r[2]-r[1]>3?r[0].split(". ")[1]:r[0].split(".")[0],X_(r[1]),1.5,(r[2]-r[1])*gw/36,.34,{fontSize:13,bold:true,color:"FFFFFF",align:"center",valign:"middle"});});
D.workstreams.forEach((w,i)=>{const y=1.98+i*.34;tx(s,w[0],M,y,3.4,.3,{fontSize:14,valign:"middle"});s.addShape(pres.shapes.RECTANGLE,{x:X_(w[1]),y:y+.04,w:(w[2]-w[1])*gw/36,h:.22,fill:{color:i===1?X.accent1:X.accent2},line:{type:"none"}});});
tbl(s,[["Gate","To pass"],...D.roadmap.slice(0,3).map((r,i)=>["Gate "+(i+1)+", month "+r[2],r[4]])],M,4.3,W-2*M,[2.6,9.53],.5,15);
// 12
s=slide("Decision needed: fund a baseline and pilot, not a rollout","KPI targets are set against a measured baseline or holdout area; none is measured yet [R].","Close on the decision. If internal data shows few split orders today, stop after the baseline.");
card(s,M,1.7,5.9,4.7,"FDF3E1");tx(s,"Approve now [R]",M+.3,1.95,5.3,.45,{fontSize:20,bold:true,color:X.accent1});
bl(s,["Three months of baseline: parcels per order, local fill, forecast error, injury and turnover","One placement pilot with a holdout area","One consolidation test, incentive capped","Named owners for four disruption playbooks"],M+.3,2.65,5.35,3.6);
tbl(s,[["Watch","Target or trigger"],["Parcels per order","Remove 20% of extra; stop below "+pc(D.be_split)],["In-stock at local site","No fall during pilot"],["Promise hit rate","No worse than baseline"],["Recordable injury rate","Falling; never traded for throughput"],["Checkout conversion","Unchanged"]],6.8,1.7,5.93,[2.3,3.63],.62,14);
tx(s,[{text:"Biggest risk: ",options:{bold:true,color:X.accent1}},{text:"throughput pressure raising injuries. It is a gate condition."}],6.8,5.6,5.9,.8,{fontSize:16});
pres.writeFile({fileName:OUT}).then(()=>applyTheme(OUT,{name:"Strategy",headFontFace:A,bodyFontFace:A,colors:X})).then(async()=>{const JSZip=require("jszip"),zip=await JSZip.loadAsync(fs.readFileSync(OUT));
 for(const n of Object.keys(zip.files).filter(f=>/^ppt\/theme\/.*\.xml$/.test(f)))zip.file(n,(await zip.file(n).async("string")).replace(/typeface="Times New Roman"/g,'typeface="Arial"'));
 for(const n of Object.keys(zip.files))if(zip.files[n].dir)delete zip.files[n];
 fs.writeFileSync(OUT,await zip.generateAsync({type:"nodebuffer",compression:"DEFLATE"}));console.log("deck done");});
