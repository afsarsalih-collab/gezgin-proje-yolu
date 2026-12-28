import {bundle} from '@remotion/bundler';import {selectComposition,renderStill,renderMedia,openBrowser} from '@remotion/renderer';import fs from 'fs';import path from 'path';
const [,,mode,...a]=process.argv;const X='/opt/pw-browsers/chromium';const ex=fs.statSync(X).isFile()?X:X;
const chromiumOptions={gl:'swangle',disableWebSecurity:true};
const t0=Date.now();
const url=mode=='bundle'||!fs.existsSync('b2/index.html')?await bundle({entryPoint:path.resolve('src/index.tsx'),outDir:path.resolve('b2'),symlinkPublicDir:true}):path.resolve('b2');
if(mode=='bundle'){console.log('bundled',Date.now()-t0);process.exit(0)}
const o={serveUrl:url,browserExecutable:ex,chromiumOptions,logLevel:'error',chromeMode:'chrome-for-testing'};
const comp=await selectComposition({...o,id:'Ep'});
if(mode=='still'){const fr=a[0].split(',').map(Number);const br=await openBrowser('chrome',{browserExecutable:ex,chromiumOptions,chromeMode:'chrome-for-testing'});let i=0;await Promise.all([0,1,2].map(async()=>{while(i<fr.length){const k=i++;await renderStill({...o,composition:comp,puppeteerInstance:br,frame:Math.round(fr[k]*24),output:`${a[1]}/${String(k).padStart(3,'0')}.jpg`,imageFormat:'jpeg',jpegQuality:80,scale:+(a[2]||.25)})}}));console.log('ok',(Date.now()-t0)/1000);process.exit(0)}
const N=comp.durationInFrames,k=+a[0],n=+a[1];const r=a[3]?[+a[3],+a[4]]:[Math.floor(N*k/n),Math.floor(N*(k+1)/n)-1];
await renderMedia({...o,composition:comp,codec:'h264',crf:17,x264Preset:'veryfast',muted:true,imageFormat:'jpeg',jpegQuality:92,concurrency:+(process.env.CC||4),frameRange:r,outputLocation:a[2],offthreadVideoCacheSizeInBytes:1.5e9,timeoutInMilliseconds:90000});
console.log('done',k,r,(Date.now()-t0)/1000);process.exit(0)
