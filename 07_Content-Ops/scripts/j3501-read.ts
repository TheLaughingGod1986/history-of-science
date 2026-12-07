import fs from 'fs';
import {youtubeAccessToken} from '../src/lib/publishing/youtube-token';
import {prisma} from '../src/lib/storage/prisma';
async function main(){const t=await youtubeAccessToken();async function get(p:string){const r=await fetch('https://www.googleapis.com/youtube/v3/'+p,{headers:{Authorization:'Bearer '+t}});const d=await r.json();if(!r.ok)throw Error('API '+r.status+' '+JSON.stringify(d).slice(0,300));return d;}
const c=await get('channels?part=id,snippet&mine=true');if(c.items[0].id!=='UCXp7HkBIl1LgaznXuZHJyRg')throw Error('Wrong channel');console.log('channel verified HOS');const p=await get('playlists?part=id,snippet&mine=true&maxResults=50');console.log(JSON.stringify(p.items.map((x:any)=>({id:x.id,title:x.snippet.title}))));await prisma.$disconnect();}main().catch(e=>{console.error(e.message);process.exit(1)});
