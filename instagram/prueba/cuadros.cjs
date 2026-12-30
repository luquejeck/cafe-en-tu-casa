// node instagram/prueba/cuadros.cjs <carpeta> <trabajos: cual-1a,caps-2b…> [ver t1,t2,…]   → video mudo, o fotos sueltas con "ver"
const {chromium}=require('playwright'),path=require('path'),fs=require('fs'),{spawn}=require('child_process');
(async()=>{const[dir,js,ver,ts]=process.argv.slice(2);fs.mkdirSync(dir,{recursive:true});const b=await chromium.launch(),p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const j of js.split(',')){const[,i,h,l]=j.match(/^(?:dedica-|krups-)?(\w+)-(\d)(\w)$/),m=(j.match(/^(dedica|krups)-/)||[,''])[1];await p.goto('file://'+path.join(__dirname,'reels.html')+`?i=${i}&h=${h}&l=${l}&m=${m}`);await p.evaluate(()=>window.listo);
  const D=await p.evaluate(()=>DUR),foto=async t=>{await p.evaluate(async t=>{seek(t);await Promise.all([...document.images].map(i=>i.decode()))},t);return p.screenshot({type:'jpeg',quality:94})};
  if(ver){for(const t of ts.split(','))fs.writeFileSync(path.join(dir,`${j}_${t}.jpg`),await foto(+t));continue}
  const ff=spawn('ffmpeg',['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-preset','medium','-crf','20','-maxrate','4M','-bufsize','8M','-pix_fmt','yuv420p',path.join(dir,j+'.mp4')],{stdio:['pipe','inherit','inherit']});
  const fin=new Promise((a,z)=>ff.on('close',c=>c?z(Error('ffmpeg '+c)):a()));
  for(let k=0;k<Math.round(D*30);k++){const s=await foto(k/30);if(!ff.stdin.write(s))await new Promise(r=>ff.stdin.once('drain',r))}
  ff.stdin.end();await fin;console.log(j)}
 await b.close()})().catch(e=>{console.error(e);process.exit(1)});
