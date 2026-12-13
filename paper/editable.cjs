// Word source for QGF3, research edition 2.0. Use Node.js and docx 9.16.2.
const fs=require('node:fs'),path=require('node:path');
const {Document,Paragraph,TextRun,ImageRun,Table,TableRow,TableCell,WidthType,HeadingLevel,PageNumber,Header,Footer,Packer,ExternalHyperlink,AlignmentType,BorderStyle,TabStopType,TableLayoutType,ShadingType}=require('docx');
const dir=__dirname, root=path.dirname(dir);
const text=f=>fs.readFileSync(path.join(dir,f),'utf8').replace(/\r/g,'');
const [name,field,title,keywords,ab,...src]=text('QGF3.paper').trim().split('\n');
const disclosure=text('render.py').match(/discl='([^'\n]+)'/)[1];
const author='Francisco Angulo de Lafuente',orc='0009-0001-1634-7063';
const blue='153550',teal='006A65',ink='182C39',gray='455F70';
const run=(text,opts={})=>new TextRun({text,font:'Calibri',size:21,color:ink,...opts});
const link=(text,link,size=19)=>new ExternalHyperlink({link,children:[run(text,{size,color:teal})]});
const pp=(children,opt={},line=256,after=92,before=0)=>new Paragraph({children,spacing:{before,after,line},widowControl:true,...opt});
const border={style:BorderStyle.SINGLE,size:7,color:'B5CFD3',space:5};
const band=(list,loc)=>pp(list,{tabStops:[{type:TabStopType.RIGHT,position:9610}],border:{[loc]:border}},235,0);
const bo=[];
const add=(...args)=>bo.push(pp(...args));
add([run(title,{font:'Georgia',size:38,color:blue,bold:true})],{heading:HeadingLevel.TITLE},457,154);
add([run(author+'    ·    Independent Researcher, Madrid, Spain',{size:23,bold:true})],{},265,40);
add([link('ORCID  '+orc,'https://orcid.org/'+orc),run('     /     13 December 2026     /     Version 2.0',{color:teal,size:19})],{},232,163);
add([run('ABSTRACT',{bold:true,color:teal,size:20})],{keepNext:true},240,52);
add([run(ab,{font:'Georgia',size:19})],{},247,90);
add([run('Keywords    ',{bold:true,size:19,color:teal}),run(keywords,{size:19,color:gray})],{},230,140);
const pages=src.join('\n').split('@@');
for(const [idx,page] of pages.entries()){
 let first=true;
 for(let s of page.trim().split('\n')){
  s=s.trim();if(!s)continue;
  const start=idx>0&&first;first=false;
  if(s.startsWith('# ') || s.startsWith('~ ')){
   const top=s[0]==='#';
   add([run(s.slice(2),{size:top?30:24,bold:true,color:top?blue:teal})],{heading:top?HeadingLevel.HEADING_1:HeadingLevel.HEADING_2,pageBreakBefore:start,keepNext:true},top?360:274,top?101:55,top?38:81);
  } else if(s.startsWith('= ')){
   let bits=s.slice(2).split(/(_[PQA])/);
   add(bits.filter(Boolean).map(t=>run(t.startsWith('_')?t.slice(1):t,{font:'Cambria Math',size:20,color:blue,subScript:t.startsWith('_')})),{alignment:AlignmentType.CENTER},256,106);
  } else if(s.startsWith('! ')){
   const [file,cap]=s.slice(2).split('|'),data=fs.readFileSync(path.join(root,file+'.png'));
   const width=614,height=Math.round(width*data.readUInt32BE(20)/data.readUInt32BE(16));
   add([new ImageRun({data,type:'png',transformation:{width,height},altText:{title:cap.split('.')[0],description:cap,name:file}})],{keepNext:true,alignment:AlignmentType.CENTER},240,72);
   add([run(cap,{size:19,color:gray})],{keepLines:true},226,115);
  } else if(s.startsWith('|')){
   const rows=s.slice(1).split('/ /').map(l=>l.split('|'));
   const widths=({3:[3120,4090,2400],6:[1610,920,1490,1490,1700,2400],5:[1630,1390,1390,2530,2670]})[rows[0].length];
   const edge={style:BorderStyle.NONE,size:0,color:'FFFFFF'};
   bo.push(new Table({layout:TableLayoutType.FIXED,width:{size:9610,type:WidthType.DXA},columnWidths:widths,
    borders:{top:edge,bottom:border,left:edge,right:edge,insideHorizontal:edge,insideVertical:edge},margins:{top:38,bottom:38,left:74,right:74},
    rows:rows.map((row,i)=>new TableRow({tableHeader:i===0,cantSplit:true,children:row.map((v,k)=>new TableCell({
     width:{size:widths[k],type:WidthType.DXA},shading:{fill:i===0?'DFEEEE':i%2===0?'F1F6F7':'FFFFFF',type:ShadingType.CLEAR},
     children:[pp([run(v,{size:18,bold:!i,color:!i?blue:ink})],{alignment:k&&widths.length!==3?AlignmentType.RIGHT:AlignmentType.LEFT},215,0)]
    }))}))}));
  } else if(s.startsWith('% ')||s==='DISC'){
   add([run(s==='DISC'?disclosure:s.slice(2),{size:19,color:gray})],{keepLines:true},232,104,52);
  } else if(s.startsWith('@ ')){
   const [a,b]=s.slice(2).split('|');
   add([run(a+'  ',{size:20}),link(b,'https://'+b)],{indent:{left:360,hanging:360},keepLines:true},245,116);
  } else add([run(s,{size:20,font:'Georgia'})],{},260,104);
 }
}
const doc=new Document({creator:author,title,subject:ab,keywords,description:'Research preprint, version 2.0. ORCID '+orc,
 styles:{default:{document:{run:{size:20,font:'Georgia',color:ink}}}},
 sections:[{properties:{page:{size:{width:11906,height:16838},margin:{top:1280,bottom:1180,left:1148,right:1148,header:630,footer:608}}},
 headers:{default:new Header({children:[band([run(field.toUpperCase(),{size:18,bold:true,color:teal}),run('\tRESEARCH PREPRINT    /    DEC 2026',{size:18,color:gray})],'bottom')]})},
 footers:{default:new Footer({children:[band([run(author+'    /    QGF3',{size:18,color:gray}),new TextRun({children:['\t',PageNumber.CURRENT,'   /   ',PageNumber.TOTAL_PAGES],size:18,font:'Calibri',color:teal,bold:true})],'top')]})},
 children:bo}]});
Packer.toBuffer(doc).then(b=>fs.writeFileSync(path.join(dir,'QGF3.docx'),b));
