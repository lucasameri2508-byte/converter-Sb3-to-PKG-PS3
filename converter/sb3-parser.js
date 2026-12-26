// Lector SB3 sin dependencias. SB3 es un ZIP que contiene project.json y recursos.
async function unzipEntries(file){
 const bytes=new Uint8Array(await file.arrayBuffer()),view=new DataView(bytes.buffer);
 const decoder=new TextDecoder();
 let eocd=-1;
 for(let i=bytes.length-22;i>=Math.max(0,bytes.length-65557);i--){if(view.getUint32(i,true)===0x06054b50){eocd=i;break}}
 if(eocd<0)throw new Error('El archivo no parece ser un ZIP SB3 válido.');
 const count=view.getUint16(eocd+10,true),centralOffset=view.getUint32(eocd+16,true);
 let p=centralOffset;const entries=[];
 for(let n=0;n<count;n++){
  if(view.getUint32(p,true)!==0x02014b50)throw new Error('Directorio ZIP inválido.');
  const method=view.getUint16(p+10,true),compressed=view.getUint32(p+20,true),nameLen=view.getUint16(p+28,true),extraLen=view.getUint16(p+30,true),commentLen=view.getUint16(p+32,true),localOffset=view.getUint32(p+42,true);
  const name=decoder.decode(bytes.slice(p+46,p+46+nameLen));
  if(view.getUint32(localOffset,true)!==0x04034b50)throw new Error('Entrada ZIP dañada: '+name);
  const localName=view.getUint16(localOffset+26,true),localExtra=view.getUint16(localOffset+28,true),start=localOffset+30+localName+localExtra;
  const compressedData=bytes.slice(start,start+compressed);let content;
  if(method===0)content=compressedData;
  else if(method===8){
   if(!('DecompressionStream'in globalThis))throw new Error('Tu navegador no permite descomprimir este SB3. Probá con Chrome o Edge actualizado.');
   const stream=new Blob([compressedData]).stream().pipeThrough(new DecompressionStream('deflate-raw'));
   content=new Uint8Array(await new Response(stream).arrayBuffer());
  }else throw new Error('Método ZIP no compatible: '+method);
  entries.push({name,content});p+=46+nameLen+extraLen+commentLen;
 }
 return entries;
}
export async function inspectSb3(file){
 const entries=await unzipEntries(file),projectEntry=entries.find(x=>x.name==='project.json');
 if(!projectEntry)throw new Error('No se encontró project.json dentro del SB3.');
 let project;try{project=JSON.parse(new TextDecoder().decode(projectEntry.content))}catch{throw new Error('project.json está dañado o no es JSON válido.')}
 if(!Array.isArray(project.targets))throw new Error('El proyecto no contiene una lista de objetos válida.');
 let blockCount=0;const types=new Set(),counts={};
 for(const target of project.targets){
  for(const block of Object.values(target.blocks||{})){
   if(!block||typeof block!=='object'||!block.opcode)continue;
   blockCount++;types.add(block.opcode);counts[block.opcode]=(counts[block.opcode]||0)+1;
  }
 }
 const assets=entries.filter(x=>x.name!=='project.json').map(x=>({name:x.name,size:x.content.length}));
 const sorted=Object.entries(counts).sort((a,b)=>b[1]-a[1]).map(([opcode,count])=>({opcode,count}));
 return {projectName:project.meta?.projectName||'Proyecto Scratch',scratchVersion:project.meta?.semver||'desconocida',targets:project.targets.length,blockCount,uniqueBlockTypes:types.size,blockTypes:sorted,assets,warnings:['Este informe cuenta opcodes; no certifica que los bloques funcionen en PS3.','Extensiones, sensores, audio y comportamiento gráfico necesitan soporte específico en el runtime.']};
}