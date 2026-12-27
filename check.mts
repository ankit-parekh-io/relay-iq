import {readFileSync} from 'node:fs'
const {readPage}=await import(process.argv[2]==='baseline'?'./baseline.mts':'./client.mts')
const pages=JSON.parse(readFileSync(0,'utf8'))
console.log(JSON.stringify(pages.map((p:unknown)=>readPage(p))))
